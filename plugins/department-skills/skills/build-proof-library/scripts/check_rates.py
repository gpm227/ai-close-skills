"""Check a two-period count roll-up. Source scope and publication rights need review."""

import argparse
import csv
import re
import sys
from fractions import Fraction
from pathlib import Path

FIELDS = ["group", "before_completed", "before_eligible", "after_completed", "after_eligible"]


def read_groups(path):
    groups = {}
    with path.open(encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle, strict=True)
        if next(reader, None) != FIELDS:
            raise ValueError("expected header: " + ",".join(FIELDS))
        for row in reader:
            line = reader.line_num
            if len(row) != len(FIELDS):
                raise ValueError(f"line {line}: expected five fields")
            name = row[0].strip()
            if not name or name in groups or not name.isprintable():
                raise ValueError(f"line {line}: group must be unique, printable and nonempty")
            if not all(re.fullmatch(r"[0-9]+", value) for value in row[1:]):
                raise ValueError(f"line {line}: counts must be nonnegative whole numbers")
            a, n, b, m = map(int, row[1:])
            if a > n or b > m:
                raise ValueError(f"line {line}: completed cannot exceed eligible")
            groups[name] = (a, n, b, m)
    if not groups:
        raise ValueError("no groups supplied")
    return groups


def rate(completed, eligible):
    return Fraction(100 * completed, eligible) if eligible else None


def percent_text(value, signed=False):
    if value is None:
        return "n/a"
    # The direction check uses exact fractions. Formatting alone rounds to hundredths.
    return format(float(value), "+.2f" if signed else ".2f")


def describe(counts):
    a, n, b, m = counts
    before = rate(a, n)
    after = rate(b, m)
    delta = after - before if before is not None and after is not None else None
    result = (f"before {a}/{n} ({percent_text(before)}%); "
              f"after {b}/{m} ({percent_text(after)}%); "
              f"change {percent_text(delta, signed=True)} pp")
    return result, delta


def report(groups):
    directions = []
    for name, counts in groups.items():
        detail, change = describe(counts)
        print(f"Group {name}: {detail}")
        directions.append(change)
    pooled, change = describe(tuple(map(sum, zip(*groups.values()))))
    print(f"Pooled: {pooled}")
    if change is None or any(delta is None for delta in directions):
        print("Zero eligible count: affected rates or changes are undefined; check population coverage.")
    elif ((change < 0 and all(delta > 0 for delta in directions))
          or (change > 0 and all(delta < 0 for delta in directions))):
        print("Reversal: pooled direction opposes every group. Inspect the period mix.")
    print("Arithmetic only. Confirm disjoint groups, consistent definitions, periods and rights.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("counts", type=Path)
    args = parser.parse_args()
    try:
        groups = read_groups(args.counts)
    except (OSError, ValueError, csv.Error) as error:
        print(f"Cannot compute: {error}", file=sys.stderr)
        return 2
    report(groups)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
