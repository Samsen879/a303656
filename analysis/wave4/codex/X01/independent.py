#!/usr/bin/env python3
"""Verify the census against fibrekit fibres and check the frozen controls."""
from collections import Counter, defaultdict
import csv
from fractions import Fraction
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "tools"))
import fibrekit as fk


def exact(value, expected, context):
    if value != expected:
        raise RuntimeError(f"ESCALATION fibrekit/reference mismatch {context}: "
                           f"observed {value}, expected {expected}")


def ell_power(period, ell):
    return ell ** fk.factorize(period).get(ell, 0)


def controls():
    for p, c, z, ell, a, b, expected in [
        (7, (0, 1), 0, 3, 0, 0, (3, 1, 1)),
        (11, (0, 0), 2, 5, 0, 0, (3, 1, 1)),
        (19, (0, 0), 2, 3, 0, 0, (5, 2, 2)),
        (31, (0, 0), 5, 3, 0, 0, (0, 1, 1)),
    ]:
        exact(fk.slice_count(p, c, z, ell, a, b), expected, (p, c, z, ell))

    # Wave 3 L1 adverse controls. Select the actual ordered field points
    # from the fibrekit fibre, keeping only the specified two cosets.
    for M, p, u, z, expected in [
        (5, 11, 1, 2, [(1, 1), (4, 9), (9, 4)]),
        (7, 43, 22, 1, [(2, 42), (22, 22), (42, 2)]),
        (3, 19, 1, 8, [(1, 7), (7, 1)]),
    ]:
        H = {x for x in range(1, p) if pow(x, M, p) == 1}
        coset = {u*x % p for x in H}
        direct = sorted((x, y) for x in coset for y in coset if (x+y) % p == z)
        reference = set()
        for c in fk.CLASSES:
            for a, b in fk.fibre(p, c, z):
                x, y = pow(3, c[0]+2*a, p), pow(5, c[1]+2*b, p)
                if x in coset and y in coset:
                    reference.add((x, y))
        exact(direct, expected, (M, p, u, z))
        exact(sorted(reference), expected, ("fibrekit", M, p, u, z))
        n = len(direct)
        if p == 11:
            exact(5*n > 2*M+4, True, "Wronskian index-two adverse control")
        if p == 43:
            exact((z in coset, z in H), (False, True), "coset-indicator adverse control")
            exact(5*n > 2*M+4-4*(z in H), True, "unscaled indicator must fail")
        if p == 19:
            exact(5*n, 2*M+4, "Wronskian index-six equality")

    for M, expected in [(3, (2, 1)), (5, (3, 2)), (7, (3, 3))]:
        maxima = [0, 0]
        for p in fk.primes_upto(2999):
            if (p-1) % M:
                continue
            # The value x**M identifies its order-M coset. Normalize z to 1
            # and count independently of the primitive-root implementations.
            counts = Counter((pow(x, M, p), pow(1-x, M, p)) for x in range(2, p))
            for (a, b), count in counts.items():
                kind = int(a != b)
                maxima[kind] = max(maxima[kind], count)
        exact(tuple(maxima), expected, ("fibrekit L4 golden maxima", M))
    print("PASS L1 ordered examples, adverse hypotheses, fibrekit native slices and L4 golden maxima")


def replay(output):
    grouped = defaultdict(Counter)
    with (output / "census_full.csv").open() as stream:
        for row in csv.reader(stream):
            if row[0] == "p":
                continue
            p, c, ell, A, B, nonzero, same, n, count = map(int, row)
            if p <= 2000:
                grouped[p, c, ell][A, B, nonzero, same, n] += count
    ratios = {}
    with (output / "equidist.csv").open() as stream:
        for row in csv.reader(stream):
            if row[0] == "p":
                continue
            p, c, q, r, numerator, denominator, z = map(int, row)
            if p <= 113:
                ratios[p, c, q, r] = (Fraction(numerator, denominator), z)

    checked = 0
    for p in fk.inert_primes(7, 2000):
        h3, h5 = fk.periods(p)
        support = fk.support(p)
        for c_id, c in enumerate(fk.CLASSES):
            fibres = [fk.fibre(p, c, z) for z in range(p)]
            for q in support:
                A, B = ell_power(h3, q), ell_power(h5, q)
                sa, sb = h3//A, h5//B
                M = max(A, B)
                left = [pow(pow(3, c[0]+2*a, p), M, p) for a in range(sa)]
                right = [pow(pow(5, c[1]+2*b, p), M, p) for b in range(sb)]
                L, R = Counter(left), Counter(right)
                same = sum(count*R[key] for key, count in L.items())
                other = sa*sb-same
                got = Counter({(A, B, 0, 1, 0): same, (A, B, 0, 0, 0): other,
                               (A, B, 1, 1, 0): same*(p-1),
                               (A, B, 1, 0, 0): other*(p-1)})
                for z, points in enumerate(fibres):
                    counts = Counter((a % sa, b % sb) for a, b in points)
                    for (a, b), count in counts.items():
                        equal = int(left[a] == right[b])
                        got[A, B, int(z != 0), equal, count] += 1
                        got[A, B, int(z != 0), equal, 0] -= 1
                expected = grouped.pop((p, c_id, q))
                exact(dict(+got), dict(expected), ("histogram/maxima", p, c, q))
                if min(got.values()) < 0:
                    raise RuntimeError("negative brute-force histogram")
                checked += 1
                if p <= 113:
                    for r in [0, *(r for r in support if r > q)]:
                        u = A * (ell_power(h3, r) if r else 1)
                        v = B * (ell_power(h5, r) if r else 1)
                        values = {}
                        for z, points in enumerate(fibres):
                            if points:
                                counts = Counter((a % u, b % v) for a, b in points)
                                values[z] = Fraction(u*v*max(counts.values()), len(points))
                        ratio, z = ratios.pop((p, c_id, q, r))
                        exact(max(values.values()), ratio, ("equidist", p, c, q, r))
                        exact(values[z], ratio, ("equidist witness", p, c, q, r))
    exact((grouped, ratios), ({}, {}), "unexpected rows")
    print(f"PASS {checked} complete histograms and exact maxima through p=2000, "
          "plus one- and two-prime equidistribution and witnesses through p=113")


if __name__ == "__main__":
    controls()
    replay(Path(sys.argv[1]))
