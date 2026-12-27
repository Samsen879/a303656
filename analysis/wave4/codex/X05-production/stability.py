"""Report directed enclosures of the three cutoff measurements and changes."""
import json
from pathlib import Path
import sys

DISPLAY = 10**12


def show(interval, scale):
    lo, hi = interval
    lo = lo * DISPLAY // scale
    hi = -(-hi * DISPLAY // scale)
    def decimal(value):
        whole, fraction = divmod(abs(value), DISPLAY)
        return f"{'-' if value < 0 else ''}{whole}.{fraction:012d}"
    return f"[{decimal(lo)}, {decimal(hi)}]"


def main(directories):
    data = [json.loads((directory / "masses.json").read_text()) for directory in directories]
    if [d["X"] for d in data] != [10**7, 10**8, 10**9]:
        raise ValueError("stability inputs must be 10^7, 10^8 and 10^9 in that order")
    a, _, _ = data
    scale = a["scale"]
    print("# Cutoff stability\n")
    print("All entries are outward-rounded enclosures at 12 decimal places of the finite")
    print("hybrid measurements. The last column encloses the change from 10⁸ to 10⁹.")
    print("The cutoffs use the same exact class weights through 200,000 and the same")
    print("crude weight rule thereafter.\n")
    for order in ("top", "top_pp"):
        print(f"## {order}\n")
        print("| Class | Metric | 10⁷ | 10⁸ | 10⁹ | 10⁹ minus 10⁸ |")
        print("| --- | --- | --- | --- | --- | --- |")
        for c, name in enumerate(a["classes"]):
            for m, metric in enumerate(a["metrics"]):
                intervals = [d["orders"][order][c][m] for d in data]
                _, (b_lo, b_hi), (c_lo, c_hi) = intervals
                change = (c_lo - b_hi, c_hi - b_lo)
                print("| " + " | ".join((name, metric, *(show(v, scale) for v in intervals),
                                         show(change, scale))) + " |")
        if order == "top":
            print()


if __name__ == "__main__":
    main(list(map(Path, sys.argv[1:])))
