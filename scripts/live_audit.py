"""Read-only, same-origin HTTPS checks. Agent simulations never verify real crawler access."""
import argparse
import http.client
import ipaddress
import re
import socket
from html.parser import HTMLParser
from urllib.parse import quote, urljoin, urlsplit

from reports import host, run

BOTS = ("Googlebot", "OAI-SearchBot", "PerplexityBot", "Claude-SearchBot")
DEFAULT = "SEO-GEO-Optimizer/2.0"
LIMIT = 2 * 1024 * 1024


def normalized(value):
    def decode(m):
        c = chr(int(m[1], 16))
        return c if re.fullmatch(r"[a-zA-Z0-9_.~-]", c) else m[0].upper()
    return re.sub(r"%([a-fA-F0-9]{2})", decode, quote(value, safe="/%?&=:@!*'()+,;$[]"))


def matches(pattern, target):
    """Match wildcard-separated literal chunks without regex backtracking."""
    end = pattern.endswith("$")
    parts = normalized(pattern.removesuffix("$")).split("*")
    if not target.startswith(parts[0]):
        return False
    if len(parts) == 1:
        return not end or target == parts[0]
    pos = len(parts[0])
    for chunk in parts[1:-1]:
        i = target.find(chunk, pos)
        if i < 0:
            return False
        pos = i + len(chunk)
    return target[pos:].endswith(parts[-1]) if end else parts[-1] in target[pos:]


def allowed(text, bot, path):
    """Estimate common robots rules. Combine repeated groups, prefer specific agents."""
    agents = set()
    started = False
    bot = bot.lower()
    target = normalized(path)
    winners = {}
    for line in text.lstrip("\ufeff").splitlines():
        key, _, value = line.partition("#")[0].partition(":")
        key, value = key.strip().lower(), value.strip()
        if key == "user-agent":
            if started:
                agents.clear()
                started = False
            if value.lower() in ("*", bot):
                agents.add(value.lower())
        elif key in ("allow", "disallow"):
            started = True
            for agent in agents:
                winners.setdefault(agent, (0, True))
                if value.startswith("/") and matches(value, target):
                    rule = (len(normalized(value.removesuffix("$"))), key == "allow")
                    winners[agent] = max(winners[agent], rule)
    return winners.get(bot, winners.get("*", (0, True)))[1]


class InitialHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.skip = 0
        self.text, self.canonical, self.meta = [], [], []
        self.ignored = {"head", "script", "style", "template", "noscript", "title"}

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if tag in self.ignored:
            self.skip += 1
        if tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonical.append(a.get("href", ""))
        if tag == "meta" and a.get("name", "").lower() in ("robots", "googlebot"):
            self.meta.append([a["name"], a.get("content", "")])

    def handle_endtag(self, tag):
        if tag in self.ignored:
            self.skip = max(0, self.skip - 1)

    def handle_data(self, data):
        if not self.skip:
            self.text.append(data)


def fetch(url, agent):
    p = urlsplit(url)
    for address in socket.getaddrinfo(p.hostname, 443, type=socket.SOCK_STREAM):
        ip = ipaddress.ip_address(address[4][0])
        if not ip.is_global or ip.is_multicast:
            raise ValueError("Only public hosts are supported")
    conn = http.client.HTTPSConnection(p.hostname, timeout=10)
    try:
        conn.connect()
        ip = ipaddress.ip_address(conn.sock.getpeername()[0])
        if not ip.is_global or ip.is_multicast:
            raise ValueError("Only public hosts are supported")
        path = normalized((p.path or "/") + ("?" + p.query if p.query else ""))
        conn.request("GET", path, headers={"User-Agent": agent, "Accept-Encoding": "identity"})
        with conn.getresponse() as res:
            data = res.read(LIMIT + 1)
            charset = res.headers.get_content_charset() or "utf-8-sig"
            try:
                text = data[:LIMIT].decode(charset, "replace")
            except LookupError:
                text = data[:LIMIT].decode("utf-8", "replace")
            return res.status, dict(location=res.getheader("Location"), robots=res.getheader("X-Robots-Tag"),
                                    mime=res.headers.get_content_type(), truncated=len(data) > LIMIT), text
    except http.client.HTTPException as exc:
        raise ValueError(f"HTTP error: {exc}") from exc
    finally:
        conn.close()


def request(url, agent, permits=None):
    origin = urlsplit(url).netloc
    chain = []
    for _ in range(6):
        p = urlsplit(url)
        if p.scheme != "https" or p.netloc != origin:
            return dict(chain=chain, stopped="different_origin", destination=url), ""
        if permits and not permits(url):
            return dict(chain=chain, stopped="robots_or_unknown", destination=url), ""
        status, headers, body = fetch(url, agent)
        chain.append(dict(url=url, status=status))
        if status not in (301, 302, 303, 307, 308) or not headers["location"]:
            return dict(chain=chain, status=status, url=url, **headers), body
        url = urljoin(url, headers["location"])
    return dict(chain=chain, stopped="redirect_limit"), ""


def inspect(url, agent, keyword, permits=None):
    info, text = request(url, agent, permits)
    if info.get("status") == 200 and info["mime"] in ("text/html", "application/xhtml+xml"):
        doc = InitialHTML()
        doc.feed(text)
        doc.close()
        content = " ".join(" ".join(doc.text).split())
        info.update(canonicals=[urljoin(info["url"], c) for c in doc.canonical],
                    meta=doc.meta, text_chars=len(content), empty_html=not content,
                    answer_found=keyword.casefold() in content.casefold() if keyword else None)
    return info


def report(args):
    host(args.url)
    p = urlsplit(args.url)
    if p.scheme != "https" or p.port not in (None, 443):
        raise ValueError("Use public HTTPS on port 443")
    try:
        info, rules = request(f"https://{p.netloc}/robots.txt", DEFAULT)
    except (OSError, ValueError) as error:
        info, rules = {"error": str(error)}, ""
    status = info.get("status")
    known = status in (404, 410) or (status == 200 and not info["truncated"]
                                      and info["mime"] != "text/html")
    if status != 200:
        rules = ""

    def policy(bot, url):
        u = urlsplit(url)
        path = (u.path or "/") + ("?" + u.query if u.query else "")
        return allowed(rules, bot, path) if known else None

    page = inspect(args.url, DEFAULT, args.expect)
    for step in page["chain"]:
        step["allowed"] = {b: policy(b, step["url"]) for b in BOTS}
    simulated = {}
    for bot in dict.fromkeys(args.simulate):
        try:
            simulated[bot] = inspect(args.url, bot, args.expect, lambda url: policy(bot, url))
        except (OSError, ValueError) as error:
            simulated[bot] = {"error": str(error)}
    return dict(robots_file=info, baseline=page, simulated=simulated, verified_crawler_access=None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("--expect", help="Phrase expected in the initial HTML")
    parser.add_argument("--simulate", choices=BOTS, action="append", default=[])
    run(parser, report)
