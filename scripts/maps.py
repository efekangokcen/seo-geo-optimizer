"""Measure local top-three coverage and matched changes from exported map grids."""
import argparse
from collections import defaultdict

from reports import day, natural, percent, rows, run


def profiles(path):
    metrics = "reviews call_clicks directions web_clicks calls forms qualified".split()
    history = defaultdict(dict)
    for r in rows(path, "date branch business category reviews"):
        key = (r["branch"], r["business"])
        date = day(r["date"])
        if date in history[key]:
            raise ValueError("Duplicate profile snapshot")
        history[key][date] = dict(category=r["category"], **{
            field: natural(r[field]) if r.get(field) else None for field in metrics})
    result = []
    for (branch, business), dates in sorted(history.items()):
        last = None
        for date, item in sorted(dates.items()):
            change = item["reviews"] - last[1] if last else None
            result.append(dict(branch=branch, business=business, date=date, **item,
                               net_reviews=change, since=last[0] if last else None))
            last = date, item["reviews"]
    return result


def report(args):
    groups = defaultdict(lambda: defaultdict(dict))
    for r in rows(args.grid, "date branch query point depth status rank", "rank"):
        group = (r["branch"], r["query"], natural(r["depth"], 3))
        points = groups[group][day(r["date"])]
        state = r["status"]
        if state not in ("found", "absent", "error") or bool(r["rank"]) != (state == "found"):
            raise ValueError("Use found with a rank, absent or error without one")
        rank = natural(r["rank"], 1) if r["rank"] else None
        if rank and rank > group[2]:
            raise ValueError("Rank exceeds grid depth")
        if r["point"] in points:
            raise ValueError("Duplicate grid point")
        points[r["point"]] = None if state == "error" else bool(rank and rank <= 3)
    result = []
    for (branch, query, depth), dates in sorted(groups.items()):
        previous = None
        for date, points in sorted(dates.items()):
            valid = {k for k, v in points.items() if v is not None}
            top = {k for k in valid if points[k]}
            item = dict(date=date, branch=branch, query=query, depth=depth,
                        valid=len(valid), failed=len(points)-len(valid), top3=len(top),
                        top3_pct=percent(len(top), len(valid)), matched=None)
            if previous:
                last, old_valid, old_top = previous
                common = old_valid & valid
                item["matched"] = dict(since=last, points=len(common),
                                       before_pct=percent(len(old_top & common), len(common)),
                                       after_pct=percent(len(top & common), len(common)),
                                       gained=sorted((top-old_top) & common),
                                       lost=sorted((old_top-top) & common))
            previous = date, valid, top
            result.append(item)
    return dict(grids=result, profiles=profiles(args.profiles) if args.profiles else None)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("grid")
    parser.add_argument("--profiles")
    run(parser, report)
