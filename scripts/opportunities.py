"""Turn comparable Search Console query/page rows into Turkish editorial candidates."""
import argparse
import math
import re
from collections import defaultdict

from reports import host, natural, percent, rows, run


def normalize(text):
    return " ".join(re.findall(r"\w+", text.casefold().replace("i\u0307", "i").replace("ı", "i")))


def contains(text, phrase):
    return " " + normalize(phrase) + " " in " " + text + " "


PATTERNS = {
    "comparison": r"\b(fark\w*|hangisi\w*|karşilaştir\w*|vs|alternatif\w*)\b",
    "scope": r"\b(dahil\w*|hariç\w*|uygun\w*|garanti\w*|kapsam\w*)\b",
    "price": r"\b(kaç|ne kadar|fiyat\w*|ücret\w*|maliyet\w*)\b",
    "question": r"\b(nasil|neden|niçin|ne|nerede\w*|kim\w*|hangi|mi|mu|mü|when|how|why|what)\b",
}
ACTIONS = {
    "comparison": "Seçenekleri aynı ölçütlerle karşılaştır, uygun olmadığı koşulu belirt.",
    "scope": "Kapsamı, istisnayı ve dayanağını hizmet bölümünde kontrol et.",
    "price": "Maliyeti belirleyen kalemleri ve teklif kapsamını doğrula.",
    "question": "Sorunun doğrudan yanıtını ve kanıtını mevcut sayfada kontrol et.",
    "other": "Sonuç başlığını ve sayfanın karşıladığı ihtiyacı karşılaştır.",
}


def report(args):
    if not 1 <= args.min_position <= args.max_position or min(args.min_peers, args.min_words) < 1:
        raise ValueError("Invalid position range or minimum")
    if not all(normalize(term) for term in args.brand + args.term):
        raise ValueError("Expected non-empty brand or term")
    groups = defaultdict(lambda: [0, 0, 0.0])
    for r in rows(args.csv, "query page clicks impressions position"):
        host(r["page"])
        c, n, pos = natural(r["clicks"]), natural(r["impressions"], 1), float(r["position"])
        if c > n or not math.isfinite(pos) or pos < 1:
            raise ValueError("Invalid Search Console metrics")
        dims = tuple(r.get(f, "") for f in ("country", "device", "period", "appearance"))
        g = groups[(dims, r["query"], r["page"])]
        g[0] += c
        g[1] += n
        g[2] += n * pos

    buckets = defaultdict(list)
    pages = defaultdict(set)
    for (dims, query, page), (clicks, views, weighted) in groups.items():
        q = normalize(query)
        branded = any(contains(q, b) for b in args.brand) if args.brand else None
        position = weighted / views
        intent = next((k for k, pattern in PATTERNS.items() if re.search(pattern, q)), "other")
        if intent == "other" and any(contains(q, term) for term in args.term):
            intent = "question"
        pages[dims, q].add(page)
        # Match by rounded position before applying display filters.
        buckets[dims, branded, int(position + 0.5)].append(dict(
            query=query, page=page, clicks=clicks, impressions=views, position=position,
            intent=intent, words=len(q.split()), branded=branded, action=ACTIONS[intent],
            **dict(zip(("country", "device", "period", "appearance"), dims))))

    result = {"branded": [], "nonbranded": [], "unclassified": []}
    for (dims, branded, _), bucket in buckets.items():
        totals = [sum(r[field] for r in bucket) for field in ("clicks", "impressions")]
        for r in bucket:
            n, c, pos = r["impressions"], r["clicks"], r["position"]
            if not args.min_position <= pos <= args.max_position or r["words"] < args.min_words:
                continue
            peers = len(bucket)-1
            baseline = None
            if peers >= args.min_peers and branded is not None:
                baseline = percent(totals[0]-c, totals[1]-n)
            ctr = percent(c, n)
            r.update(position=round(pos, 2), ctr_pct=ctr, peers=peers, peer_ctr_pct=baseline,
                     below_peers=ctr < baseline if baseline is not None else None,
                     review_pages=sorted(pages[dims, normalize(r["query"])]))
            result[{True: "branded", False: "nonbranded", None: "unclassified"}[branded]].append(r)
    for items in result.values():
        items.sort(key=lambda r: (r["below_peers"] is not True, r["intent"] == "other", -r["impressions"]))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("--brand", action="append", default=[])
    parser.add_argument("--term", action="append", default=[])
    parser.add_argument("--min-position", type=float, default=1)
    parser.add_argument("--max-position", type=float, default=20)
    parser.add_argument("--min-words", type=int, default=1)
    parser.add_argument("--min-peers", type=int, default=3)
    run(parser, report)
