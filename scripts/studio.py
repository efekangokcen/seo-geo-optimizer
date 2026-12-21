"""Build a portable, pre-rendered Turkish editorial site. Python 3.9+."""
import argparse
import hashlib
import io
import json
import re
import shutil
import tarfile
import urllib.request
from html import escape as e
from pathlib import Path
from urllib.parse import urlsplit

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
DIGEST = 'd462f9bb4a53d0a75f5ebba49ec1c69847f166cd1bd6cbfdd98ce0b5b7988609'


def write(path, text):
    path.write_text(text, encoding='utf-8')


def vendor(out, archive):
    if archive:
        data = Path(archive).read_bytes()
    else:
        with urllib.request.urlopen('https://registry.npmjs.org/three/-/three-0.160.1.tgz', timeout=45) as res:
            data = res.read(18000000)
    if hashlib.sha256(data).hexdigest() != DIGEST:
        raise ValueError('Unexpected Three.js package')
    with tarfile.open(fileobj=io.BytesIO(data), mode='r:gz') as tg:
        for name, target in [('build/three.min.js', 'three.min.js'), ('LICENSE', 'THREE-LICENSE.txt')]:
            (out / target).write_bytes(tg.extractfile('package/' + name).read())


def art(i):
    bg, fg = [('#d9d7d0','#171719'),('#ff5c21','#242427'),('#3c4f62','#e4ecf9')][i % 3]
    shapes = []
    for j in range(46):
        if i % 3 == 0:
            shapes.append(f'<ellipse cx="{220+j*5}" cy="{330-j*2}" rx="{105+j*5}" ry="{158+j*3}" transform="rotate(34 400 300)" />')
        elif i % 3 == 1:
            shapes.append(f'<rect x="{j*10-72}" y="90" width="500" height="420" rx="202" transform="rotate({j*2-30} 400 300)"/>')
        else:
            shapes.append(f'<path d="M-20 {j*11+75} Q160 {j*16-370} 400 {j*3+220} T840 {j*18-84}"/>')
    return f'<svg viewBox="0 0 800 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="800" height="600" fill="{bg}"/><g fill="none" stroke="{fg}" stroke-width="3">{"".join(shapes)}</g></svg>'


def fallback(out):
    write(out/'poster.svg', '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 600">
    <defs><linearGradient id="a" x2=".85" y2="1"><stop stop-color="#101112"/><stop offset=".4" stop-color="#56595c"/><stop offset="1" stop-color="#121213"/></linearGradient></defs>
    <g transform="rotate(14 300 300)" fill="url(#a)">
    <path fill="none" stroke="url(#a)" stroke-width="42" d="M115 363V246a185 185 0 0 1 370 0v117"/>
    <rect x="61" y="298" width="144" height="219" rx="70"/><rect x="359" y="286" width="166" height="238" rx="82"/>
    <ellipse cx="470" cy="404" rx="88" ry="121" stroke="#777" stroke-width="4"/>
    <circle cx="409" cy="466" r="12" fill="#ff5620"/>
    <path d="M450 400v12m10-20v28m10-38v48m10-38v28m10-20v12" fill="none" stroke="white" stroke-width="5" stroke-linecap="round"/></g></svg>''')


def build(project, out, archive=None):
    d = json.loads(project.read_text(encoding='utf-8-sig'))
    origin = d['origin'].rstrip('/')
    if not re.fullmatch(r'https://[A-Za-z0-9.-]+', origin):
        raise ValueError('Use an HTTPS origin without a path')
    if not re.fullmatch('#[0-9a-fA-F]{6}', d['accent']):
        raise ValueError('Use a six digit accent color')
    posts = d['posts']
    rich = any(isinstance(block, dict) for post in posts for block in post['sections'])
    if rich:
        if __package__:
            from . import sections
        else:
            import sections
        # Validate rich content before creating the output directory.
        bodies = {post['slug']: ''.join(sections.render(b) for b in post['sections']) for post in posts}
    slugs = {post['slug'] for post in posts}
    scene = d.get("media") == "scene"
    if scene and not all(d.get(k) for k in ("brand","name","category","alt","title","description","lead","specs","explore","chapters","navigation")):
        raise ValueError("Complete the brief and create a sector-specific scene, theme and poster first")
    if len(slugs) != len(posts) or any(not re.fullmatch('[a-z0-9]+(-[a-z0-9]+)*', s) or s=='index' for s in slugs):
        raise ValueError('Use unique lowercase ASCII post slugs')
    if not scene and len(d['chapters'])!=2:
        raise ValueError('Legacy media needs two chapters')
    if any(p.get('related') and (p['related'] not in slugs or p['related']==p['slug']) for p in posts):
        raise ValueError('Invalid related post')
    ids = ['top']+['design' if i==0 else 'control' if i==1 else f'part-{i+1}' for i in range(len(d['chapters']))]
    labels=d.get('navigation',['Genel bakış','Tasarım','Detaylar'])
    if len(labels)!=len(ids) or not all(labels):
        raise ValueError('Provide a navigation label per panel including the hero')
    journal=e(d.get('journal','Günlük'))
    if scene:
        for file in ('theme.css','scene.js','poster.svg'):
            asset=project.parent/file
            if not asset.is_file() or not asset.read_text(encoding='utf-8').strip():
                raise ValueError('Missing sector asset '+file)
        if 'window.createScene=' not in re.sub(r'\s','',(project.parent/'scene.js').read_text(encoding='utf8')):
            raise ValueError('Author the sector-specific window.createScene function')
    if out.exists() and any(out.iterdir()):
        raise ValueError('Choose an empty build directory')
    out.mkdir(parents=True, exist_ok=True)
    brand, name = e(d['brand']), e(d['name'])
    demo = urlsplit(origin).hostname.endswith('.example')
    model = d['media'] == 'headphones'
    media = ''
    scripts = ''
    styles=''
    if scene:
        vendor(out,archive)
        for file in ('theme.css','scene.js','poster.svg'):
            shutil.copyfile(project.parent/file,out/file)
        shutil.copyfile(ASSETS/'stage.js',out/'stage.js')
        source='poster.svg'
        media='<canvas tabindex="0" aria-label="3B sahneyi sürükle veya yön tuşlarıyla döndür. Home ile sıfırla."></canvas>'
        scripts='<script defer src="three.min.js"></script><script defer src="scene.js"></script>'
        styles='<link rel="stylesheet" href="theme.css">'
    elif model:
        if len(d['finishes']) != 3:
            raise ValueError('Supply three finish labels for the headphone model')
        vendor(out, archive)
        fallback(out)
        source = 'poster.svg'
        media = '<canvas tabindex="0" aria-label="3B modeli sürükle veya yön tuşlarıyla döndür. Home ile sıfırla."></canvas>'
        scripts = '<script defer src="three.min.js"></script>'
    else:
        src = project.parent / d['media']
        if src.suffix.lower() not in ('.jpg','.webp','.png','.avif') or src.resolve().parent != project.parent.resolve():
            raise ValueError('Use a sibling image filename')
        source = 'product' + src.suffix.lower()
        shutil.copyfile(src, out/source)
    for asset in (['skin.css'] if scene else ['skin.css','motion.js']):
        local = project.parent / asset
        shutil.copyfile(local if local.is_file() else ASSETS/asset, out/asset)

    if rich:
        with (out/'skin.css').open('a', encoding='utf-8') as css:
            css.write(sections.CSS)

    def link(target):
        if target in slugs:
            return e(target)+'.html'
        if target in ['#details']+['#'+a for a in ids]+(['#journal'] if posts else []) or re.match(r'^https://[^\s]+$',target):
            return e(target)
        raise ValueError('Invalid link ' + target)

    def page(path, title, desc, content, extra='', post=None):
        canonical = origin+'/' + (path if path!='index.html' else '')
        home = 'index.html' if post else ''
        logo = f'<a href="{home}#top" class="logo"><span class="wave" aria-hidden="true">{"<i></i>"*5}</span>{brand}</a>'
        if scene:
            logo=f'<a href="{home}#top" class="logo">{brand}</a>'
        menu=''.join(f'<a data-step href="{home}#{dest}">{e(label)}</a>' for label,dest in zip(labels,ids))
        if posts:
            menu+=f'<a href="{home}#journal">{journal}</a>'
        action=link(d['cta'][1])
        if home and action.startswith('#') and action!='#details':
            action=home+action
        data = {'@context':'https://schema.org','@type':'BlogPosting' if post else 'WebPage','url':canonical,
                'headline':post['title'] if post else title,'description':desc,'inLanguage':'tr-TR',
                'publisher':{'@type':'Organization','name':d['brand'],'url':origin+'/'}}
        if post and post.get('author'):
            data['author'] = {'@type':'Person','name':post['author']}
        ld = json.dumps(data, ensure_ascii=False).replace('<',r'\u003c')
        meta = '<meta name="robots" content="noindex">' if demo else ''
        share = '' if model or scene else f'<meta property="og:image" content="{origin}/{source}">'
        details = ''.join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k,v in d['specs'])
        write(out/path, f'''<!doctype html>
<html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">{meta}
<link rel="canonical" href="{canonical}"><meta property="og:url" content="{canonical}">
<meta property="og:type" content="{'article' if post else 'website'}"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">{share}
<link rel="stylesheet" href="skin.css">{styles}<script type="application/ld+json">{ld}</script>
{extra}</head><body id="top" style="--accent:{d['accent']}">
<header>{logo}<nav aria-label="Ana menü">{menu}</nav>
<a class="pill" href="{action}">{e(d['cta'][0])}<span aria-hidden="true">↗</span></a></header>
<main>{content}</main><footer>{logo}<a href="#top">Başa dön ↑</a></footer>
<dialog id="details" aria-labelledby="spec-title"><form method="dialog"><button aria-label="Kapat">×</button></form><p class="eyebrow">{brand}</p><h2 id="spec-title">{name}</h2><dl>{details}</dl></dialog>
<script>document.querySelectorAll('a[href="#details"]').forEach(a=>a.onclick=ev=>{{ev.preventDefault();document.querySelector('#details').showModal()}})</script></body></html>''')

    cards = []
    for i, post in enumerate(posts):
        title, intro, tag = [e(post[k]) for k in ('title','intro','tag')]
        path = post['slug']+'.html'
        related = next((p for p in posts if p['slug']==post.get('related')),None)
        read_more = f'<a class="textlink" href="{link(related["slug"])}">{e(related["title"])} ↗</a>' if related else ''
        cover=art(i)
        if scene:
            cover=re.sub('fill="#[a-fA-F0-9]{6}"','fill="var(--paper)"',cover)
            cover=re.sub('stroke="#[a-fA-F0-9]{6}"','stroke="var(--accent)"',cover)
        cards.append(f'<a class="card" href="{path}"><figure>{cover}</figure><p class="kicker">{tag}</p><h3>{title} ↗</h3></a>')
        if rich:
            body = bodies[post['slug']]
        else:
            body = ''.join(f'<h2>{e(sub)}</h2><p>{e(text)}</p>' for sub,text in post['sections'])
        byline = ' · '+e(post['author']) if post.get('author') else ''
        page(path, post['title']+' | '+d['brand'], post['intro'], f'''<article class="article">
<p class="kicker"><a href="index.html#journal">{journal}</a> / {tag}{byline}</p>
<h1>{title}</h1><p class="intro">{intro}</p>{cover}{body}
<aside>{read_more}
<a class="pill" href="index.html#design">{e(d.get('explore','Tasarımı incele'))} →</a></aside></article>''',post=post)
    reverse=bool(d.get('reverse',False))
    chapters = ''
    for i,(label,heading,para,action,dest) in enumerate(d['chapters']):
        chapters += f'''<section class="panel chapter {'right' if (i%2==0)!=reverse else ''}" id="{ids[i+1]}">
<div class="copy"><p class="eyebrow">{e(label)}</p><h2>{e(heading)}</h2><p class="lead">{e(para)}</p>
<a class="textlink" href="{link(dest)}">{e(action)} <b>↗</b></a></div></section>'''
    colors = audio = hint = ''
    if model:
        swatches = ''.join(f'<button data-finish title="{e(label)}" aria-label="{e(label)}"></button>' for label in d['finishes'])
        colors = f'<div class="choices" role="group" aria-label="Renk">{swatches}<span id="finish" aria-live="polite"></span></div>'
        audio = '<button class="listen" aria-pressed="false"><span class="play">▶</span><span>Ses demosu</span></button>'
    if model or scene:
        hint = '<span class="hint"><svg viewBox="0 0 32 18" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M12 14C-5 12 0 3 16 3S37 12 20 14m4-4-4 4 5 3"/></svg>Sürükleyerek döndür</span>'
    journal_html = f'<section id="journal"><p class="kicker">{brand}</p><h2>{journal}</h2><div class="cards">{"".join(cards)}</div></section>' if posts else ''
    motion = 'stage.js' if scene else 'motion.js'
    page('index.html',d['title'],d['description'],f'''<div class="stage">
<div class="frame"><div class="visual"><img src="{source}" alt="{e(d['alt'])}" fetchpriority="high">{media}</div></div>
<section class="panel hero {'right' if reverse else ''}"><div class="copy"><p class="eyebrow">{e(d['category'])}</p>
<h1 class="{'long' if len(d['name'])>9 else ''}">{name}</h1><p class="lead">{e(d['lead'])}</p>
<div class="actions"><a class="pill" href="#design">{e(d.get('explore','Yakından incele'))} <span>↓</span></a>{audio}</div>{colors}</div>
<div class="line"><a class="down" href="#design"><b>↓</b> Kaydır</a>{hint}<span class="steps">01 <i></i> {len(ids):02d}</span></div></section>
{chapters}</div>{journal_html}''',
        scripts+f'<script defer src="{motion}"></script>')
    urls=[origin+'/']+[origin+'/'+slug+'.html' for slug in sorted(slugs)]
    write(out/'sitemap.xml','<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+
          ''.join(f'<url><loc>{url}</loc></url>\n' for url in urls)+'</urlset>\n')
    write(out/'robots.txt',f'User-agent: *\nAllow: /\nSitemap: {origin}/sitemap.xml\n')
    print(out, len(urls), 'pages', 'PREVIEW noindex' if demo else origin)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest='cmd',required=True)
    start=commands.add_parser('init')
    start.add_argument('folder',type=Path)
    start.add_argument('--sector',default='',help='Any brief, or architecture, fragrance, cloud, wind, audio')
    start.add_argument('--brand')
    b=commands.add_parser('build')
    b.add_argument('project',type=Path)
    b.add_argument('output',type=Path)
    b.add_argument('--archive',help='Local three-0.160.1.tgz for an offline build')
    args=parser.parse_args()
    if args.cmd=='init':
        from briefs import init
        init(args.folder,args.sector,args.brand)
    else:
        build(args.project,args.output,args.archive)
