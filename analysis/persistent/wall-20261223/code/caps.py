#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/caps.py"""
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "wave4" / "tools"))
import fibrekit as fk


def local():
    cases = 0
    # theta = s/t, ell^z = b^(3t). Every summand below is rational.
    for ell, (s, t), b, I in product(
            (3, 5, 7, 11, 31, 37, 101, 1009),
            ((1, 2), (1, 3), (2, 3), (1, 5), (4, 5)),
            (F(1), F(1001, 1000), F(1003, 1000)),
            (F(1), F(4, 3), F(2))):
        assert b**(12 * (2*t+s)) <= ell
        x = b**(3*t)
        for n in (1, 2, 4, 6):
            # Truncate the maximum exponent. The atom probabilities add to 1.
            G = sum((x/ell)**a for a in range(n+1))
            z2 = z3 = F(0)
            for a, c in product(range(n+1), repeat=2):
                m = max(a, c)
                z2 += (I if m else 1)*b**(3*t*(a+c)+3*s*m)/ell**m
            for a, c, j in product(range(n+1), repeat=3):
                m = max(a, c, j)
                u = max(a, c)+max(c, j)+max(j, a)
                z3 += (I if m else 1)*b**(3*t*(a+c+j)-(t-s)*u)/ell**m
            assert z2**(t-s)*z3**s >= G**(2*t+s)
            # (D1) U0 factor via the first moment and Jensen
            prob = [F(1)] + [I/ell**a for a in range(1,n+1)] + [F(0)]
            mean = sum((prob[i]-prob[i+1])*sum(x**a for a in range(i+1))
                       for i in range(n+1))
            assert mean >= G
            cases += 1
    print("finite local comparisons", cases, flush=True)


def check_scale():
    beta = F(453, 1000)
    T = 3 - 2*beta
    assert T * F(3, 10) == F(6282, 10000)
    assert 1 - 2*beta/3 == F(698, 1000)
    assert 1 - beta == F(547, 1000)
    # e > 2; log y >= 100. Check the loose elementary bounds at the endpoint.
    assert 2**(3*25) >= 100**5
    assert 100**7 <= 2**100
    assert 15**3*4 < 24**3
    tests = 0
    # x=H/p^(1-beta), t=W*p. Bad price: x^2<=2t and t>=1/2.
    # u=p^beta/y in [1/2,1], so the two factors relative to y/p are
    # (u*t/x)^1/2 and (u^2*t/x^2)^1/3.
    for serial in range(1, 201):
        x = F(serial, 16)
        for add in (0, F(1, 100), 1, 10):
            t = max(x*x, 1)/2 + add
            for u in (F(1,2), F(2,3), F(5,6), F(1)):
                assert u*t/x >= F(1,4) and u*u*t/(x*x) >= F(1,8)
                tests += 1
    print("weight endpoint tests", tests, flush=True)


def samples():
    # 4096 consecutive p=3 mod 4 candidates per window, filtered for primality
    # then by all prime powers of p-1. Count the true tail threshold separately.
    y = 2_000_000_000
    for x in (10**4, 10**6, 10**10, 10**12):
        primes = hits = zero = htest = inside = diag = 0
        for p in range(x+3, x+4*4096, 4):
            if p > 2*x or not fk.is_inert(p):
                continue
            primes += 1
            if max(l**a for l, a in fk.factorize(p-1).items())**1000 > p**453:
                continue
            hits += 1
            h, g = fk.periods(p)
            H, D = max(h, g), lcm(h, g)
            q, L = fk.top_prime(p), fk.top_prime_power(p)
            assert L**1000 <= p**453
            assert h*g <= H**2
            # The displayed (D4) is >= H^(-4/3).
            assert (h*g)**2 <= H**4
            if H**4 <= p**3:
                assert p**3 * H**8 >= (h*g)**6
            else:
                assert H**4 >= p**3
            zero += int(p % 3 == 1)
            if p % 3 == 1:
                assert pow(3, h, p) == p-1 and D*gcd(h, g) == h*g
            htest += int(H**5000 <= p**3141)
            if H**5000 <= p**3141:
                assert (H**10)**500 <= p**(3*1047)
            a = fk.factorize(D)[q]
            inside += int(p > y and D > 300001 and
                          p > max(5*q*q,4*(q**a)**2*p.bit_length()))
            diag += int(h == g)
        print("sample", x, primes, hits, zero, diag, htest, inside, flush=True)


if __name__ == "__main__":
    local()
    check_scale()
    samples()
    print("PASS")
