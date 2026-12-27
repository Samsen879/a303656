"""Replay the original R1 exact class weights through 200,000."""
import argparse
import csv
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
R1 = HERE.parent / "X05"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    stage = runpy.run_path(str(R1 / "stage_x05.py"))
    with stage["PERIODS"].open() as source, args.output.open("w") as output:
        output.write("p\th3\th5\tn00\tn01\tn10\tn11\n")
        for row in csv.DictReader(source, delimiter="\t"):
            p, h3, h5 = (int(row[k]) for k in ("p", "h3", "h5"))
            if p > 200_000:
                break
            maxima = [w * (h3 * h5) for w in stage["weights"](p, h3, h5)]
            if any(w.denominator != 1 for w in maxima):
                raise ValueError(f"noninteger fibre maximum for {p}")
            output.write("\t".join(map(str, (p, h3, h5, *maxima))) + "\n")


if __name__ == "__main__":
    main()
