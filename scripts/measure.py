"""Summarize recorded AI answers locally. No network calls or third-party packages."""
import argparse
import csv
import json
from collections import defaultdict
from datetime import date

FIELDS = "date market mode prompt run branded mentioned cited recommended source".split()
FLAGS = ("mentioned", "cited", "recommended")


def observations(stream):
    reader = csv.DictReader(stream, strict=True)
    if sorted(reader.fieldnames or []) != sorted(FIELDS):
        raise ValueError("Expected CSV columns: " + ",".join(FIELDS))
    seen = set()
    for row in reader:
        line = reader.line_num
        if None in row or None in row.values():
            raise ValueError(f"Line {line}: wrong number of fields")
        row = {k: v.strip() for k, v in row.items()}
        if any(not row[k] for k in FIELDS if k != "source"):
            raise ValueError(f"Line {line}: only source may be empty")
        try:
            day = date.fromisoformat(row["date"]).isoformat()
            run = int(row["run"])
            if day != row["date"] or run < 1:
                raise ValueError
        except ValueError:
            raise ValueError(f"Line {line}: use YYYY-MM-DD and a positive run number") from None
        if any(row[k] not in ("0", "1") for k in ("branded", *FLAGS)):
            raise ValueError(f"Line {line}: flags must be 0 or 1")
        if row["recommended"] == "1" and row["mentioned"] == "0":
            raise ValueError(f"Line {line}: a recommendation must also count as a mention")
        key = (day, row["market"], row["mode"])
        observation = (*key, row["prompt"], run)
        if observation in seen:
            raise ValueError(f"Line {line}: duplicate observation, check run number")
        seen.add(observation)
        yield row


def summarize(stream):
    groups = defaultdict(list)
    for row in observations(stream):
        key = (row["date"], row["market"], row["mode"], int(row["branded"]))
        groups[key].append(row)

    if not groups:
        raise ValueError("No completed observations")
    result = []
    for (day, market, mode, branded), rows in sorted(groups.items()):
        group = dict(date=day, market=market, mode=mode, branded=branded,
                     answers=len(rows), distinct_prompts=len({r["prompt"] for r in rows}))
        for flag in FLAGS:
            count = sum(int(r[flag]) for r in rows)
            group[flag] = {"count": count, "percent": round(100 * count / len(rows), 2)}
        result.append(group)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="UTF-8 observation file for one business")
    args = parser.parse_args()
    try:
        with open(args.csv_file, encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(summarize(stream), indent=2, ensure_ascii=False))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
