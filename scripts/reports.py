"""Shared input validation and JSON output for the v2 command line tools."""
import csv
import json
from datetime import date
from urllib.parse import urlsplit


def rows(path, required, optional=""):
    fields = required.split()
    with open(path, encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream, strict=True)
        names = reader.fieldnames or []
        if len(names) != len(set(names)) or not set(fields) <= set(names):
            raise ValueError(f"{path}: expected unique columns including {required}")
        count = 0
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path}:{reader.line_num}: wrong column count")
            item = {k: v.strip() for k, v in row.items()}
            if any(not item[k] for k in fields if k not in optional.split()):
                raise ValueError(f"{path}:{reader.line_num}: missing required value")
            count += 1
            yield item
        if not count:
            raise ValueError(f"{path}: empty dataset")


def day(value):
    if date.fromisoformat(value).isoformat() != value:
        raise ValueError("Expected YYYY-MM-DD")
    return value


def natural(value, minimum=0):
    n = int(value)
    if n < minimum:
        raise ValueError(f"Expected integer >= {minimum}")
    return n


def host(url):
    parts = urlsplit(url)
    if (parts.scheme not in ("https", "http") or not parts.hostname
            or parts.username is not None or "\\" in url
            or any(c.isspace() or ord(c) < 32 for c in url)):
        raise ValueError("Expected a public HTTP(S) URL without credentials")
    if parts.port == 0:
        raise ValueError("Invalid port")
    return parts.hostname.rstrip(".").lower().removeprefix("www.")


def percent(count, total):
    return round(count * 100 / total, 2) if total else None


def run(parser, report):
    args = parser.parse_args()
    try:
        print(json.dumps(report(args), indent=2, ensure_ascii=False, allow_nan=False))
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
