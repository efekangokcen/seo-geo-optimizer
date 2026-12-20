"""Static HTML audit and optional Search Console query-page analysis. No network."""
import argparse
import csv
import json
import math
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict, deque
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, file):
        super().__init__()
        self.ids, self.links, self.assets, self.schema = set(), [], [], []
        self.fields = defaultdict(list)
        self.capture = None
        self.buf = []
        self.errors = []
        self.feed(file.read_text(encoding='utf-8-sig'))
        self.close()

    def handle_starttag(self, tag, attrs):
        a = {k: v or '' for k, v in attrs}
        if a.get('id'):
            if a['id'] in self.ids:
                self.errors.append('duplicate id #' + a['id'])
            self.ids.add(a['id'])
        if tag in ('title','h1') or (tag=='script' and a.get('type','').lower()=='application/ld+json'):
            self.capture, self.buf = tag, []
        if tag=='link' and 'canonical' in a.get('rel','').lower().split():
            self.fields['canonical'].append(a.get('href',''))
        if tag=='meta':
            key = a.get('name', a.get('property','')).lower()
            self.fields[key].append(a.get('content','').strip())
        if tag=='a' and 'href' in a:
            self.links.append(a['href'])
        if tag=='img' and 'alt' not in a:
            self.errors.append('missing alt: ' + a.get('src',''))
        if tag in ('script','img','video','source') and a.get('src'):
            self.assets.append(a['src'])
        if tag=='link' and a.get('rel')=='stylesheet' and a.get('href'):
            self.assets.append(a['href'])

    def handle_data(self, text):
        if self.capture:
            self.buf.append(text)

    def handle_endtag(self, tag):
        if tag!=self.capture:
            return
        text = ''.join(self.buf).strip()
        self.capture = None
        if tag=='script':
            try:
                data = json.loads(text)
                nodes = data if isinstance(data,list) else [data]
                for node in nodes:
                    if not isinstance(node,dict):
                        raise ValueError
                    self.schema.extend(node.get('@graph',[node]))
            except (ValueError,TypeError):
                self.errors.append('invalid JSON-LD')
        else:
            self.fields[tag].append(' '.join(text.split()))


def audit(root, origin, preview=False):
    origin = origin.rstrip('/')
    host = urlsplit(origin).netloc
    if not host or not origin.startswith('https://') or urlsplit(origin).path:
        raise ValueError('Expected an HTTPS origin')
    files = {p.relative_to(root).as_posix():p for p in root.rglob('*') if p.is_file()}
    pages = {name:Page(p) for name,p in files.items() if name.endswith('.html')}
    def path(name):
        return name[:-10] if name.endswith('/index.html') or name=='index.html' else name
    def url(name):
        return origin+'/'+path(name)
    errors, warnings, edges = [], [], defaultdict(set)
    counts = defaultdict(list)
    if 'index.html' not in pages:
        errors.append('Missing index.html')
    if 'robots.txt' not in files:
        warnings.append('Verify deployed robots.txt')
    elif re.search(r'(?im)^\s*disallow\s*:\s*/\s*(?:#.*)?$', files['robots.txt'].read_text(encoding='utf-8-sig')):
        warnings.append('Root block found. Inspect effective rules per bot and path.')
    if 'sitemap.xml' in files:
        try:
            tree = ET.parse(files['sitemap.xml'])
            if tree.getroot().tag.split('}')[-1]=='urlset':
                listed = {n.text or '' for n in tree.findall('.//{*}loc')}
                wanted = {url(n) for n in pages}
                warnings.extend('Sitemap mismatch: '+s for s in sorted(wanted ^ listed))
            else:
                warnings.append('Check sitemap index children separately')
        except ET.ParseError:
            errors.append('Invalid sitemap XML')
    else:
        warnings.append('Missing sitemap.xml')
    for name,p in sorted(pages.items()):
        def issue(text, target=errors):
            target.append(name+': '+text)
        for err in p.errors:
            issue(err)
        for field in ('title','description','canonical','h1'):
            vals = p.fields[field]
            if len(vals)!=1 or not vals[0]:
                issue('expected one nonempty '+field)
            else:
                counts[(field,vals[0].casefold())].append(name)
        if p.fields['canonical'] and p.fields['canonical'][0]!=url(name):
            issue('verify canonical against '+url(name),warnings)
        if any('noindex' in r.lower() or r.lower()=='none' for bot in ('robots','googlebot') for r in p.fields[bot]):
            issue('noindex',warnings if preview else errors)
        if not p.schema:
            issue('no structured data detected',warnings)
        for node in p.schema:
            if not isinstance(node,dict) or not node.get('@type'):
                issue('check JSON-LD type',warnings)
            elif node.get('@type') in ('BlogPosting','Article','WebPage') and node.get('url',url(name))!=url(name):
                issue('schema URL differs from page URL',warnings)
        for ref in p.links + p.assets:
            dest = urlsplit(urljoin(url(name),ref))
            if dest.netloc!=host or dest.scheme not in ('https','http'):
                continue
            key = unquote(dest.path).lstrip('/')
            if not key or key.endswith('/'):
                key+='index.html'
            if key not in files:
                issue('unresolved local URL '+ref)
            elif key in pages:
                if ref in p.links:
                    edges[name].add(key)
                if dest.fragment and unquote(dest.fragment) not in pages[key].ids:
                    issue('missing anchor '+ref)
    for (field,_),names in counts.items():
        if len(names)>1:
            warnings.append('duplicate '+field+' across '+', '.join(names))
    depth = {'index.html':0} if 'index.html' in pages else {}
    queue = deque(depth)
    while queue:
        src = queue.popleft()
        for dst in sorted(edges[src]):
            if dst not in depth:
                depth[dst] = depth[src]+1
                queue.append(dst)
    for name in sorted(pages.keys()-depth.keys()):
        errors.append('Unreachable from homepage: '+name)
    return {'pages':len(pages),'link_depth':depth,'errors':errors,'warnings':warnings,
            'largest_files_bytes':sorted(((k,v.stat().st_size) for k,v in files.items()),key=lambda t:-t[1])[:5]}


def opportunities(csv_file):
    # One export, one comparable period. Do not combine different markets or devices.
    grouped = defaultdict(lambda:defaultdict(lambda:[0,0,0.0]))
    with csv_file.open(encoding='utf-8-sig',newline='') as stream:
        rows = csv.DictReader(stream)
        if not set('query page clicks impressions position'.split()).issubset(rows.fieldnames or []):
            raise ValueError('Expected query,page,clicks,impressions,position')
        for r in rows:
            try:
                query, page = r['query'].strip(),r['page'].strip()
                c,n,pos = int(r['clicks']),int(r['impressions']),float(r['position'])
                if not query or not page or not 0<=c<=n or n==0 or not math.isfinite(pos) or pos<1:
                    raise ValueError
            except (AttributeError,TypeError,ValueError):
                raise ValueError('Invalid query-page row '+str(rows.line_num)) from None
            totals = grouped[query][page]
            totals[0]+=c
            totals[1]+=n
            totals[2]+=n*pos
    near, overlap = [], []
    for query, pages in grouped.items():
        if len(pages)>1:
            overlap.append({'query':query,'pages':sorted(pages,key=lambda k:-pages[k][1])})
        for page,(c,n,weighted) in pages.items():
            if 4<=weighted/n<=20:
                near.append(dict(query=query,page=page,impressions=n,clicks=c,
                                 ctr_pct=round(100*c/n,2),position=round(weighted/n,2)))
    return {'positions_4_to_20':sorted(near,key=lambda x:-x['impressions']),
            'shared_queries_for_review':overlap}


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('root',type=Path)
    p.add_argument('--origin',required=True)
    p.add_argument('--preview',action='store_true',help='Treat noindex as a warning in test builds')
    p.add_argument('--queries',type=Path)
    args=p.parse_args()
    result=audit(args.root,args.origin,args.preview)
    if args.queries:
        result['search_console']=opportunities(args.queries)
    print(json.dumps(result,indent=2,ensure_ascii=False))
    sys.exit(1 if result['errors'] else 0)
