"""Summarize matched control and candidate wall times after warmup."""

import argparse
import csv
import math
from statistics import median


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=argparse.FileType("r"), help="CSV with control,candidate header, or - for stdin")
    parser.add_argument("--unit", default="s", help="common time unit, used as a label only")
    args = parser.parse_args()
    rows = csv.reader(args.file, strict=True)
    control, candidate, gains = [], [], []
    try:
        if next(rows, None) != ["control", "candidate"]:
            parser.error("expected header control,candidate")
        for row in rows:
            a, b = map(float, row)
            if not all(math.isfinite(t) and t > 0 for t in (a, b)):
                raise ValueError("times must be positive and finite")
            gain = 100 * ((a - b) / a)
            if not math.isfinite(gain):
                raise ValueError("time ratio out of range")
            control.append(a)
            candidate.append(b)
            gains.append(gain)
    except (ValueError, csv.Error) as error:
        parser.error(f"line {rows.line_num}: {error}")
    if not gains:
        parser.error("no pairs")
    reduction = median(gains)
    mad = median(abs(g - reduction) for g in gains)
    print(f"Candidate faster in {sum(g > 0 for g in gains)}/{len(gains)} pairs")
    print(f"Median times (control → candidate) {median(control):.6g} → {median(candidate):.6g} {args.unit}")
    saved = median(a - b for a, b in zip(control, candidate))
    print(f"Median paired time saved {saved:.6g} {args.unit}")
    print(f"Median paired time reduction {reduction:.2f}%")
    print(f"MAD {mad:.2f} percentage points")
    if len(gains) < 5:
        print("Few pairs. Treat this as preliminary.")
    if abs(reduction) <= mad:
        print("Median change is within the observed spread.")


if __name__ == "__main__":
    main()
