"""Compare observed conversion rates within one-variable experiments, without declaring a winner."""
import argparse
from collections import defaultdict

from reports import day, natural, percent, rows, run


def report(args):
    groups = defaultdict(dict)
    fields = "experiment start end segment metric variable variant label visitors converted"
    for r in rows(args.csv, fields):
        start, end = day(r["start"]), day(r["end"])
        n, c = natural(r["visitors"], 1), natural(r["converted"])
        if start > end or c > n:
            raise ValueError("Invalid dates or conversions")
        group = groups[(r["experiment"], r["segment"])]
        if r["variant"] in group:
            raise ValueError("Duplicate variant")
        group[r["variant"]] = dict(start=start, end=end, metric=r["metric"], variable=r["variable"],
                                   label=r["label"], visitors=n, converted=c)
    result = []
    for (experiment, segment), group in sorted(groups.items()):
        if "control" not in group or len(group) < 2:
            raise ValueError("Each segment needs control and at least one variant")
        control = group["control"]
        for variant, item in sorted(group.items()):
            if any(item[k] != control[k] for k in ("start", "end", "metric", "variable")):
                raise ValueError("Period, metric and variable must match the control")
            delta = item["converted"]/item["visitors"] - control["converted"]/control["visitors"]
            result.append(dict(experiment=experiment, segment=segment, variant=variant, **item,
                               conversion_pct=percent(item["converted"], item["visitors"]),
                               delta_pp=round(delta*100, 3)))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv")
    run(parser, report)
