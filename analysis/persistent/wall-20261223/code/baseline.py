#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/baseline.py"""
from math import lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "wave4" / "tools"))
import fibrekit as fk


def smooth(x, y):
    assert y**1000 <= x**453 < (y + 1)**1000
    for p in fk.inert_primes(x + 1, x * 2):
        if all(q**j <= y for q, j in fk.factorize(p - 1).items()):
            yield p


def panel(x):
    y = max(i for i in range(1600) if i**1000 <= x**453)
    counts = [[0] * 5 for _ in range(2)]
    for p in smooth(x, y):
        h, g = fk.periods(p)
        m, D = min(h, g), lcm(h, g)
        assert fk.order(3, p) in (h, 2*h) and fk.order(5, p) in (g, 2*g)
        assert (p - 1) % (2 * D) == 0
        assert lcm(fk.order(3, p), fk.order(5, p)) in (D, 2*D)
        if p % 3 == 1:
            assert pow(3, h, p) == p - 1
        for d, arr in zip((1, 3), counts):
            if (p - 1) % d == 0:
                arr[0] += 1
                for j, t in enumerate((0, 1, 3, 6), 1):
                    arr[j] += (m**60 > p**(30+t) and D**60 > p**(40+t))
    for d, arr in zip((1, 3), counts):
        print(x, y, d, *arr, flush=True)


if __name__ == "__main__":
    for x in (10**4, 10**5, 10**6, 10**7):
        panel(x)
    print("PASS")
