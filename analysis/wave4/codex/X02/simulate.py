"""Exact finite BBMST simulation. Run from the repository root."""
import argparse
from collections import defaultdict
import csv
from functools import cache
from fractions import Fraction as Q
from itertools import combinations, product
import json
from math import gcd, isqrt, lcm, prod
from pathlib import Path
import random
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tools"))
import fibrekit as fk
import numpy as np


def pool(n, m, ceiling=None):
    if ceiling is not None:
        primes = fk.inert_primes(7, ceiling)
        return tuple(p for p in primes if pow(9, n, p) == pow(25, m, p) == 1), {}
    g = gcd(9**n - 1, 25**m - 1)
    factors = fk.factorize(g)
    assert prod(p**e for p, e in factors.items()) == g
    assert all(all(p % d for d in range(2, isqrt(p) + 1)) for p in factors)
    return tuple(sorted(p for p in factors if fk.is_inert(p))), factors


def filtration(primes, order):
    levels = defaultdict(lambda: [1, 1])
    for p in primes:
        for axis, period in enumerate(fk.periods(p)):
            for ell, exponent in fk.factorize(period).items():
                if order == "prime":
                    levels[ell, -1, ell][axis] = max(
                        levels[ell, -1, ell][axis], ell**exponent)
                else:
                    for i in range(1, exponent + 1):
                        levels[ell**i, axis, ell][axis] = ell
    n = m = 1
    for (power, axis, ell), (a, b) in sorted(levels.items()):
        n, m = n * a, m * b
        yield ell, power, axis, n, m


@cache
def fibres(p, c):
    a, b = fk.periods(p)
    x = [pow(3, c[0] + 2*i, p) for i in range(a)]
    y = [pow(5, c[1] + 2*j, p) for j in range(b)]
    cells = [[] for _ in range(p)]
    for i, u in enumerate(x):
        for j, v in enumerate(y):
            cells[(u + v) % p].append((i, j))
    assert all(cells[z] == fk.fibre(p, c, z) for z in (0, p//2, p-1))
    return cells, x, y


def blocks(matrix, n, m):
    a, b = matrix.shape
    return matrix.reshape(a//n, n, b//m, m)


def child_counts(mask, n, m):
    return blocks(mask, n, m).sum(axis=(0, 2))


def target(p, c, density, union, strategy, rng):
    if strategy == "rand":
        return rng.randrange(p)
    n, m = density.shape
    a, b = fk.periods(p)
    g, h = gcd(a, n), gcd(b, m)
    _, xs, ys = fibres(p, c)
    labels = (np.array(xs)[:, None] + ys) % p
    projected = child_counts(density, g, h)
    scores = np.zeros(p, dtype=object)
    np.add.at(scores, labels, np.tile(projected, (a//g, b//h)))
    if strategy == "greedy":
        width, height = union.shape
        # Each compatible period cell has this many lifts above a parent.
        scores *= (width//lcm(a, n)) * (height//lcm(b, m))
        i, j = union.nonzero()
        np.add.at(scores, labels[i % a, j % b], -density[i % n, j % m])
    return int(scores.argmax())


def cap(schedule, ell):
    return min(Q(1, 2), Q(int(schedule[-1]), ell)) if schedule.startswith("c") else Q(schedule)


def simulate(primes, c, order, schedule, strategy, seed, fixed=None, observe=None):
    rng = random.Random(seed)
    parent = (1, 1)
    density = np.ones((1, 1), dtype=object)
    scale = 1
    seen = np.zeros((1, 1), dtype=bool)
    targets = {}
    rows = []
    total_cost = Q(0)
    uniform_left = final_left = Q(1)
    levels = list(filtration(primes, order))
    for k, (ell, power, axis, n, m) in enumerate(levels, 1):
        u, v = parent
        children = n*m // (u*v)
        denom = u*v*scale
        delta = cap(schedule, ell)
        group = [p for p in primes if p not in targets
                 and n % fk.periods(p)[0] == m % fk.periods(p)[1] == 0]
        union = np.zeros((n, m), dtype=bool)
        traces = {}
        mass = realized = Q(0)
        for p in group:
            a, b = fk.periods(p)
            cells, _, _ = fibres(p, c)
            z = fixed[p] if fixed is not None else target(
                p, c, density, union, strategy, rng)
            targets[p] = z
            mask = np.zeros((n, m), dtype=bool)
            for i, j in cells[z]:
                mask[i::a, j::b] = True
            traces[p] = child_counts(mask, u, v)
            union |= mask
            mass += Q(max(map(len, cells)), a*b)
            realized += Q(len(cells[z]), a*b)
        counts = child_counts(union, u, v)

        # The sum of integer weights is denom. This bounds every integer
        # product and reduction below by denom * children**2.
        weights = density.astype(np.int64) if denom*children**2 <= 2**63-1 else density

        def moment(values, power):
            return Q(int(np.sum(weights * values**power)), denom*children**power)

        first = moment(counts, 1)
        second = moment(counts, 2)
        diag = sum((moment(trace, 2) for trace in traces.values()), Q(0))
        means = {p: moment(trace, 1) for p, trace in traces.items()}
        cov = {False: [], True: []}
        for p, q in combinations(group, 2):
            a, b = traces[p], traces[q]
            mixed = moment(a*b, 1) / children
            shared = bool({3, 5} & set(fk.support(p)) & set(fk.support(q)))
            cov[shared].append(mixed - means[p]*means[q])

        # Relative densities at a child, as multiples of its parent's density.
        factors = {}
        occupancies, inverse = np.unique(counts, return_inverse=True)
        for t in map(int, occupancies):
            alpha = Q(t, children)
            gap = max(1 - alpha, 1 - delta)
            hit = 0 if alpha == 0 else max(Q(0), (alpha - delta)/(alpha*(1-delta)))
            factors[t] = hit, 1/gap
        multiplier = lcm(*(f.denominator for pair in factors.values() for f in pair))
        hit_factors, miss_factors = (
            np.array([int(pair[i]*multiplier) for pair in factors.values()], dtype=object)
            for i in range(2)
        )
        rank = inverse.reshape(u, v)
        hit_weights = density * hit_factors[rank]
        miss_weights = density * miss_factors[rank]

        seen = np.tile(seen, (n//u, m//v))
        new_hits = union & ~seen
        uniform_left -= Q(int(new_hits.sum()), n*m)
        scale *= multiplier
        final_left -= Q(int(np.sum(hit_weights * child_counts(new_hits, u, v))), n*m*scale)
        seen |= union
        if k < len(levels) or observe is not None:
            density = np.where(union, np.tile(hit_weights, (n//u, m//v)),
                               np.tile(miss_weights, (n//u, m//v)))
        if observe is not None:
            observe(n, m, lambda i, j: int(density[i, j]), scale)
        parent = n, m
        cost = second / (4*delta*(1-delta))
        total_cost += cost
        rows.append(dict(k=k, ell=ell, power=power, axis=axis, prefix_n=n, prefix_m=m,
                         primes=len(group), delta=delta, M=mass, realized=realized,
                         E_alpha=first, E_alpha2=second, diag=diag,
                         inflation=(second-diag)/mass**2 if mass else "",
                         cost=cost, running_cost=total_cost,
                         shared_pairs=len(cov[True]), shared_positive=sum(x > 0 for x in cov[True]),
                         shared_cov=sum(cov[True], Q(0)),
                         other_pairs=len(cov[False]), other_positive=sum(x > 0 for x in cov[False]),
                         other_cov=sum(cov[False], Q(0)),
                         uniform_left=uniform_left, distorted_left=final_left,
                         targets=json.dumps({p: targets[p] for p in group}, sort_keys=True)))
    assert 0 <= uniform_left <= 1 and 0 <= final_left <= 1
    assert final_left >= 1-total_cost
    return rows, dict(uniform_left=uniform_left, distorted_left=final_left,
                      cover=int(uniform_left == 0), margin=1-total_cost,
                      sum_M2=sum((r["M"]**2 for r in rows), Q(0)),
                      sum_E_alpha2=sum((r["E_alpha2"] for r in rows), Q(0)),
                      targets=json.dumps(targets, sort_keys=True))


PANELS = {
    "F1-315": (315, 315, None),
    "F1-945": (945, 945, None),
    "F1-3465": (3465, 3465, None),
    "F2-105x35": (105, 35, None),
    "F2-1155x165": (1155, 165, None),
    "F3-2431": (2431, 2431, 200000),
    "F4-2205": (2205, 2205, None),
}
SCHEDULES = ("0.05", "0.1", "0.25", "0.5", "c1", "c2")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("panel", choices=PANELS)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--seeds", type=int, default=20)
    parser.add_argument("--smoke", action="store_true")
    parser.add_argument("--class", dest="one_class", choices=("00", "01", "10", "11"))
    args = parser.parse_args()
    n, m, ceiling = PANELS[args.panel]
    primes, factors = pool(n, m, ceiling)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "pool.json").write_text(json.dumps(dict(
        panel=args.panel, n=n, m=m, ceiling=ceiling, gcd_factors=factors,
        periods={p: fk.periods(p) for p in primes}), indent=2) + "\n")
    classes = [tuple(map(int, args.one_class))] if args.one_class else fk.CLASSES
    choices = [("greedy", 0)] if args.smoke else [
        ("greedy", 0), ("max", 0), *(("rand", s) for s in range(args.seeds))]
    with (args.out / "rounds.csv").open("w", newline="") as round_stream, (
            args.out / "final.csv").open("w", newline="") as final_stream:
        round_writer = final_writer = None
        for c, order, schedule, (strategy, seed) in product(
                classes, ("prime", "pp"), SCHEDULES if not args.smoke else ("0.25",), choices):
            key = dict(c="".join(map(str, c)), order=order, schedule=schedule,
                       strategy=strategy, seed=seed)
            rows, final = simulate(primes, c, order, schedule, strategy, seed)
            if round_writer is None:
                round_writer = csv.DictWriter(round_stream, [*key, *rows[0]], lineterminator="\n")
                final_writer = csv.DictWriter(final_stream, [*key, *final], lineterminator="\n")
                round_writer.writeheader()
                final_writer.writeheader()
            round_writer.writerows(key | row for row in rows)
            final_writer.writerow(key | final)
            round_stream.flush()
            final_stream.flush()


if __name__ == "__main__":
    main()
