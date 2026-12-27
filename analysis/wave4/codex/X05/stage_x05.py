"""Build the bounded HEAD-DATA artifacts from the pinned R1 inputs."""
import argparse
from collections import Counter, defaultdict
import csv
from fractions import Fraction
import hashlib
import json
from math import gcd, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
WAVE = HERE.parents[1]
ACP = ROOT / "analysis/acp_wave2_2026_11_16/source/acp_packet"
sys.path[:0] = [str(WAVE / "tools"), str(ACP / "src")]
import fibrekit as fk
from acp import PrimeData

N = 45045
X = 10_000_000
CUTOFF = 200_000
SCALE = 10 ** 24
CLASSES = tuple("".join(map(str, c)) for c in fk.CLASSES)
ORDERS = ("top", "top_pp")
TAILS = (13, 31, 100, 1000)
CATALOGUE = ACP / "certs/catalogue_B32768.json"
PERIODS = WAVE / "codex/X00/periods_10000000.tsv"
BASELINE = WAVE / "codex/X00/round_masses_10000000.tsv"


def dump(path, data):
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="ascii")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def weights(p, h3, h5):
    d = PrimeData(p)
    if (d.h1, d.h2) != (h3, h5):
        raise ValueError(f"ACP and X00 disagree on orders for {p}")
    if h3 == h5 == (p - 1) // 2:
        # Both cosets are full quadratic-character classes. Opposite signs
        # attain h3 at zero. For equal signs, the character sum at z != 0 is
        # (p - 1 - 2*sign*chi(z))/4, maximized at the opposite sign.
        return tuple(
            Fraction(h3 if pow(3, i * h3, p) != pow(5, j * h5, p)
                     else (p + 1) // 4, h3 * h5)
            for i, j in fk.CLASSES
        )
    return tuple(Fraction(d.max_count(c)[0], h3 * h5) for c in fk.CLASSES)


def head(out):
    g = gcd(9 ** N - 1, 25 ** N - 1)
    remaining = g
    factors = Counter()
    for p in fk.primes_upto(300_000):
        while remaining % p == 0:
            remaining //= p
            factors[p] += 1
        if remaining == 1:
            break
    if remaining != 1 or prod(p ** e for p, e in factors.items()) != g:
        raise ValueError(f"head trial division left cofactor {remaining}")
    rows = []
    for p in sorted(filter(fk.is_inert, factors)):
        h3, h5 = fk.periods(p)
        if N % h3 or N % h5:
            raise ValueError(f"unexpected order for {p}")
        rows.append(dict(p=p, h3=h3, h5=h5, supp=fk.support(p),
                         weights=dict(zip(CLASSES, map(str, weights(p, h3, h5))))))
    dump(out / "head_45045.json", dict(N=N, gcd=str(g), factors=sorted(factors.items()),
                                      unfactored_cofactor=1, rows=rows))

    catalog = json.loads(CATALOGUE.read_text())
    lists = out / "small_order_lists"
    lists.mkdir(exist_ok=True)
    for y in (512, 2048, 16384, 32768):
        with (lists / f"H_lt_{y}.csv").open("w", newline="") as stream:
            writer = csv.writer(stream, lineterminator="\n")
            writer.writerow(("p", "h3", "h5", "supp"))
            for row in catalog["rows"]:
                if row["p"] > 3 and row["mod4"] == 3 and row["H"] < y:
                    p = row["p"]
                    if (row["h3"], row["h5"]) != fk.periods(p):
                        raise ValueError(f"ACP and fibrekit disagree on orders for {p}")
                    writer.writerow((p, row["h3"], row["h5"], " ".join(map(str, fk.support(p)))))


def add_bound(bounds, value):
    integer, remainder = divmod(value.numerator * SCALE, value.denominator)
    bounds[0] += integer
    bounds[1] += integer + bool(remainder)


def masses(out):
    sys.set_int_max_str_digits(100_000)
    grouped = {order: defaultdict(lambda: [Fraction() for _ in CLASSES]) for order in ORDERS}
    joint = Counter()
    crude = defaultdict(lambda: (0, Fraction(), Fraction()))
    with PERIODS.open() as stream:
        for row in csv.DictReader(stream, delimiter="\t"):
            p, h3, h5, top, top_pp, h = (int(row[k]) for k in ("p", "h3", "h5", *ORDERS, "H"))
            w = Fraction(1, h)
            count, mw, mm = crude[top]
            crude[top] = count + 1, mw + w, mm + Fraction(1, p)
            values = weights(p, h3, h5) if p <= CUTOFF else (w,) * len(CLASSES)
            joint[top, h.bit_length() - 1] += 1
            for order, k in zip(ORDERS, (top, top_pp)):
                acc = grouped[order][k]
                for i, value in enumerate(values):
                    acc[i] += value
    with BASELINE.open() as stream:
        baseline = {
            int(row["top"]): (int(row["n"]), Fraction(row["M_w"]), Fraction(row["M_m"]))
            for row in csv.DictReader(stream, delimiter="\t")
        }
    if crude != baseline:
        raise ValueError("crude projection disagrees with X00 Part 1")

    summary = {}
    with (out / "profile.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("order", "k", "class", "M_c", "k_M_c"))
        for order, rounds in grouped.items():
            stats = {c: {key: [0, 0] for key in
                         ("sum", "sum_sq", *(f"tail_sq_gt_{k}" for k in TAILS))} for c in CLASSES}
            for k, values in sorted(rounds.items()):
                for c, value in zip(CLASSES, values):
                    product = value * value
                    writer.writerow((order, k, c, value, k * value))
                    add_bound(stats[c]["sum"], value)
                    add_bound(stats[c]["sum_sq"], product)
                    for tail in TAILS:
                        if k > tail:
                            add_bound(stats[c][f"tail_sq_gt_{tail}"], product)
            summary[order] = stats
    with (out / "joint_counts.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(("top", "j", "count"))
        writer.writerows((top, j, n) for (top, j), n in sorted(joint.items()))
    dump(out / f"masses_{X}.json", dict(X=X, inert_count=sum(joint.values()),
         exact_through=CUTOFF, tail_weight="1/H_p crude upper bound",
         integer_interval_denominator=SCALE, aggregates=summary,
         periods_sha256=digest(PERIODS), crude_baseline_sha256=digest(BASELINE)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    head(args.out)
    masses(args.out)


if __name__ == "__main__":
    main()
