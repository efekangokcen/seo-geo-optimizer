"""Prioritize reviewed sources for a market. No registration or outreach."""
import argparse

from reports import host, natural, rows, run


def report(args):
    result = {"review": [], "verify": [], "exclude": []}
    seen = set()
    for r in rows(args.csv, "url market sector audience risk"):
        url = r["url"]
        domain = host(url)
        key = (r["market"], r["sector"], url)
        if key in seen:
            raise ValueError("Duplicate candidate")
        seen.add(key)
        if r["audience"] not in ("yes", "no", "unknown") or r["risk"] not in ("clear", "spam", "unknown"):
            raise ValueError("Invalid audience or risk")
        if r["market"] != args.market or r["sector"] != args.sector:
            continue
        if r["risk"] == "spam" or r["audience"] == "no":
            bucket = "exclude"
        elif r["risk"] != "clear" or r["audience"] != "yes" or not r.get("evidence"):
            bucket = "verify"
        else:
            bucket = "review"
        item = {k: r.get(k) for k in ("url", "evidence", "audience", "risk")}
        for metric in ("referrals", "qualified", "competitor_citations"):
            item[metric] = natural(r[metric]) if r.get(metric) else None
        result[bucket].append(dict(item, domain=domain))
    for items in result.values():
        items.sort(key=lambda x: (-(x["qualified"] or 0), -(x["competitor_citations"] or 0),
                                  -(x["referrals"] or 0), x["url"]))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    parser.add_argument("--market", required=True)
    parser.add_argument("--sector", required=True)
    run(parser, report)
