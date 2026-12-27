#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/supply.py"""
from fractions import Fraction as F
from itertools import combinations
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from shifted import fk, bits

sigma0 = F(387, 3200)
sigma1 = F(121, 1000)
a, b, t = F(37905, 100000), F(453, 1000), F(547, 1000)


def integral():
    n = 1 << 14
    step, den, total = (t-b)/n, 10**16, 0
    for i in range(n):
        x = b + i*step
        y = x+step
        bound = F(2002, 1000)*(t-x)/(x*(1-sigma1-y))
        total += -((-bound.numerator*den)//bound.denominator)
    value = step*F(total, den)
    gap = t-(1-sigma0-a)-value
    assert value < F(4641, 100000)
    assert gap > F(57, 100000)
    print("integral <=", value, "gap >=", gap, float(value), float(gap))
    assert (F(2, 1)+F(1, 10**6))/(1-F(2, 10**5)/(1-sigma1-t)) < F(2001, 1000)
    r = 2**128
    z = F(1, 1000*r)
    # Bounds V in [50r^16,100r^16], log V <= 17 log_2 r.
    lo, hi, logV = 50*r**16, 100*r**16, 17*128
    assert (6*r**15+32)*(129*r//64) < (sigma0+F(1, 10**6))*hi
    assert a+sigma0+F(1, 10**6) < F(1,2)-z
    assert sigma0 == F(6*129, 64*100)
    assert r*r < z*lo/10**4
    assert 1+3*r*(40+128+logV) < z*lo/10**4
    assert 100+20*logV < (F(1,4)-F(1,11))*z*lo
    assert 2*z < F(1, 10**7)
    assert 100*(18*r+10+2*logV) < lo
    assert F(7735, 10000) < F(98,100)
    assert F(999,1000)-sigma1 == F(878,1000)
    assert 5*sigma1 < F(878,1000)
    print("endpoint comparisons PASS")


def small_crt():
    # For each m, expand the main term plus all primitive conductor subsets.
    pset = fk.inert_primes(1001, 2000)
    primes = [q for q in fk.primes_upto(37) if q >= 7]
    checks = 0
    for k in range(3, 6):
        for group in combinations(primes, k):
            m = prod(group)
            phi = prod(q-1 for q in group)
            for p in pset:
                coeffs = [(q-1)*int((p-1) % q == 0)-1 for q in group]
                assert phi*int((p-1) % m == 0)-1 == sum(
                    prod(c) for j in range(1,k+1) for c in combinations(coeffs, j))
                checks += 1
    print("multifactor CRT comparisons", checks)


def panels():
    # Drop M from the logarithm before subtracting small primes outside M.
    for j in (14, 16, 18, 20):
        x = 1 << j
        count = smooth = large = osmall = 0
        for p in fk.inert_primes(x+1, 2*x):
            dec = fk.factorize(p-1)
            for group in combinations([q for q in dec if 5 <= q <= 23], 2):
                vals = {q: F(bits(q),4096*j) for q in dec}
                sigma = sum(vals[q] for q in group)
                raw = sum(v for q,v in vals.items() if q not in group and v <= a)
                lost = 1+F(1,j)-sigma-raw
                assert lost >= 0
                extra = sum(t-u for q,u in vals.items()
                            if q not in group and b < u <= t)
                bad = any(u > b for q,u in vals.items() if q not in group)
                assert t*bad <= lost+extra
                count += 1
                large += bad
                smooth += all((q**k)**1000 <= 1 << (453*j) for q,k in dec.items())
                osmall += min(fk.periods(p))**100 <= p**49
        print("X, pairs, smooth, large outside M, small native", x,count,smooth,
              large,osmall,flush=True)


if __name__ == "__main__":
    integral()
    small_crt()
    panels()
    print("PASS")
