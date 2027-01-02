#!/usr/bin/env python3
"""Replay from wd3-20261227: python3 -I -B -S code/check_wd3.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "wave4/tools"))
import fibrekit as fk


def signs_and_lifts():
    primes = fk.inert_primes(7, 50000)
    orders = [(p, *fk.periods(p)) for p in primes]
    count = Counter()
    for p, h, g in orders:
        assert h % 2 and g % 2 and (p - 1) % (2 * g) == 0
        assert pow(5, g, p) == pow(5, (p - 1) // 2, p)
        assert (pow(5, g, p) == p - 1) == (p % 5 in (2, 3))
    for D in range(3, 202, 2):
        units = [s for s in range(1, D) if gcd(D, s) == 1]
        G = {s: gcd(5**D + 1, 25**s - 9) for s in units}
        for p, h, g in orders:
            count['D,p'] += 1
            found = [s for s in units if G[s] % p == 0]
            expected = h == g and D % h == 0 and pow(5, h, p) == p - 1
            assert bool(found) == expected
            if not expected:
                continue
            slopes = [t for t in range(1, h) if pow(25, t, p) == 9 % p]
            assert len(slopes) == 1 and gcd(slopes[0], h) == 1
            assert found == [s for s in units if s % h == slopes[0]]
            assert len(found) * sum(gcd(i, h) == 1 for i in range(h)) == len(units)
            count['proper' if h < D else 'full'] += len(found)
            count['sign+' if pow(3, h, p) == 1 else 'sign-'] += len(found)
    print(len(primes), 'inert', sorted(count.items()))


def exponents():
    # All differences in units of v, except the last strict inequality.
    t = F(71, 30)
    assert F(5, 2) - F(1, 5) + F(8, 120) == t
    loss = (F(23, 10), F(3, 2)**2, F(3, 2)*F(3, 4) + 1)
    gaps = tuple(t - a for a in loss)
    assert gaps == (F(1, 15), F(7, 60), F(29, 120))
    assert F(1, 20) - F(69, 10) / 1000 > 0
    for v in (F(1, 1000), F(1, 1234), F(1, 10**6), F(1, 10**8)):
        assert (F(1, 2) + loss[0]*v)*(1-3*v) > F(1, 2) + F(3, 4)*v
        assert F(1, 2) + 24*v < 1
    def deleted(n):
        return sum(c*F(1, 2**int(n*g)) for c, g in zip([1, 44, 44], gaps))
    assert deleted(120) < F(1, 100)
    for n in (120, 240, 360):
        # t0=X^v=2^n.  r>=t0^(5/2), D_min>=t0^500.  Point mass <=1.
        k = 2**(n//5-1)
        assert 2*k == 2**(n//5)
        assert 2*(1-F(1, 2**(5*n//2))-F(1, 2**(500*n+1))) - deleted(n) > 1
    print('gaps/v', *gaps, 'loss at 2^120', deleted(120))


if __name__ == "__main__":
    signs_and_lifts()
    exponents()
    print("PASS")
