"""Compare recorded AI sources per prompt, independently of Google Insights."""
import argparse
from collections import Counter, defaultdict

from measure import observations
from reports import day, host, natural, percent, rows, run


def key(row):
    return (row["market"], row["mode"], row["prompt"], day(row["date"]), natural(row["run"], 1))


def insights(path):
    result = []
    seen = set()
    for r in rows(path, "start end property group impressions share", "share"):
        band = r["share"].replace("–", "-").replace("%", "").strip()
        if band and band not in ("0-20", "20-40", "40-60", "60-80", "80-100"):
            raise ValueError("Expected a Google share range such as 20-40")
        k = (day(r["start"]), day(r["end"]), r["property"], r["group"])
        if k[0] > k[1] or k in seen:
            raise ValueError("Invalid or duplicate Insights period/group")
        seen.add(k)
        result.append(dict(start=k[0], end=k[1], property=k[2], group=k[3],
                           impressions=natural(r["impressions"]), share_pct=band or None))
    return result


def report(args):
    answers = {}
    groups = defaultdict(lambda: defaultdict(list))
    with open(args.csv, encoding="utf-8-sig", newline="") as stream:
        for row in observations(stream):
            k = key(row)
            answers[k] = row
            groups[(*k[:3], int(row["branded"]))][k[3]].append(k)
    if not answers:
        raise ValueError("No completed observations")

    links = defaultdict(dict)
    if args.sources:
        for r in rows(args.sources, "date market mode prompt run url kind"):
            k = key(r)
            if k not in answers:
                raise ValueError("Source has no matching observation")
            kind, url = r["kind"], r["url"]
            if kind not in ("own", "competitor", "independent", "unknown"):
                raise ValueError("Invalid source kind")
            if kind == "own" and answers[k]["cited"] != "1":
                raise ValueError("Own source contradicts cited flag")
            if r.get("checked"):
                day(r["checked"])
            link = dict(url=url, domain=host(url), kind=kind, claim=r.get("claim"),
                        checked=r.get("checked"), gap=r.get("gap"), target=r.get("target"))
            if url in links[k] and link != links[k][url]:
                raise ValueError("Conflicting duplicate source")
            links[k][url] = link
    for k, r in answers.items():
        if r["source"]:
            url = r["source"]
            links[k].setdefault(url, dict(url=url, domain=host(url), kind="unknown"))

    results = []
    for (market, mode, prompt, branded), dates in sorted(groups.items()):
        previous = None
        for date, keys in sorted(dates.items()):
            domains = Counter()
            urls = Counter()
            sources = []
            for k in sorted(keys):
                domains.update({x["domain"] for x in links[k].values()})
                urls.update(links[k].keys())
                sources.extend(dict(x, run=k[-1]) for x in links[k].values())
            runs = {k[-1] for k in keys}
            item = dict(date=date, market=market, mode=mode, prompt=prompt, branded=branded,
                        answers=len(keys), recorded_sources_in=sum(bool(links[k]) for k in keys),
                        domain_answers=dict(sorted(domains.items(), key=lambda x: (-x[1], x[0]))),
                        url_answers=dict(urls.most_common()), sources=sources, change=None)
            for flag in ("mentioned", "cited", "recommended"):
                item[flag + "_pct"] = percent(sum(int(answers[k][flag]) for k in keys), len(keys))
            missing = any(answers[k]["cited"] == "1" and not links[k] for k in keys)
            if missing:
                item["warning"] = "missing_cited_url"
            if previous:
                last, old_runs, old_domains, old_urls, old_missing = previous
                if missing or old_missing:
                    item["warning"] = "missing_cited_url"
                elif old_runs == runs:
                    item["change"] = dict(since=last, added=sorted(domains.keys() - old_domains.keys()),
                                          lost=sorted(old_domains.keys() - domains.keys()),
                                          new_urls=sorted(urls.keys() - old_urls.keys()),
                                          lost_urls=sorted(old_urls.keys() - urls.keys()))
                else:
                    item["warning"] = "different_runs"
            previous = date, runs, domains, urls, missing
            results.append(item)
    return dict(prompts=results, google_insights=insights(args.insights) if args.insights else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", help="measure.py observations for one brand and language")
    parser.add_argument("--sources")
    parser.add_argument("--insights")
    run(parser, report)
