#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/shifted.py"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "wave4" / "tools"))
import fibrekit as fk

xi = F(1, 10**6)
alpha = F(1, 2)-xi
a, b, t, lam, d = F(7, 100), F(399, 1000), F(565, 1000), F(1, 10), F(1, 25)
m0 = t-lam*a
stop = F(61, 100)
C = F(2002, 1000)


def m(u):
    return m0-u


def h(u):
    return m(u)-lam*(1-u)


def c(u):
    return max(0, min(a, alpha-u)-xi)


def env(u):
    return max(0, (1-u)*m(u)+min(h(u), 0)**2/(4*(d+lam)))


def expectations():
    mean = ((t+alpha-1-xi)*(b-a) - (alpha-b-a)**2/2
            - lam*xi*(b-a) - d*((a*a-xi*xi)/2+(a-xi)**2))
    assert 2*a < b and a+b <= alpha and 0 < h(alpha) < h(b)
    assert m(stop)+lam*(1-stop) < 0
    assert F(206, 10000) < mean
    n = 1 << 14
    den = 10**16
    def upper(lo, hi, low):
        step = (hi-lo)/n
        out = 0
        for i in range(n):
            x = lo+i*step
            y = x+step
            main = (1-x)*m(x)
            if low:
                # max of decreasing main, minus min of two decreasing positive factors
                B = (main-h(y)*c(y))/x
            else:
                B = C*max(0, main+min(h(y), 0)**2/(4*(d+lam)))
                B /= min(x*(1-x), y*(1-y))
            assert B >= 0
            out += -((-den*B.numerator)//B.denominator)
        return step*F(out, den)
    U, V = upper(b, alpha, True), upper(alpha, stop, False)
    print("E", mean, "low <=", U, "high <=", V, "margin >=", mean-U-V)
    print("diagnostic decimals", *(f"{float(v):.12f}" for v in (mean,U,V,mean-U-V)))
    assert U < F(1324, 100000) and V < F(714, 100000)
    assert mean - U - V > F(22, 100000)
    assert 2*(1-b) == F(1202,1000)
    assert F(32, 5)/b+1 < 18
    print("rational bounds PASS", flush=True)


def scores(us, extra):
    # Test the pointwise inequality. Values of u are rational for this check.
    assert sum(us) <= 1+extra
    small = [u for u in us if xi < u <= a]
    mid = [u for u in us if a < u <= b]
    S, U = sum(small, F(0)), sum(mid, F(0))
    P = sum(u*(t-1+u+sum(v for j, v in enumerate(us)
                          if i != j and xi < v <= b and v+u <= alpha))
            for i, u in enumerate(us) if a < u <= b)
    Z = P + lam*U*(S-a)-d*S*S
    assert Z <= (1+extra)*(t+extra+lam*(1+extra))
    low = high = F(0)
    checks = 0
    for w in us:
        if w <= b:
            continue
        checks += 1
        assert U + S <= 1-w+extra
        assert Z <= U*(m(w)+lam*S+extra)-d*S*S
        if w <= alpha:
            s0 = sum(v for v in small if v+w <= alpha)
            B = (1-w)*m(w)-h(w)*s0
            assert B >= 0 and Z <= B+4*extra
            low += B
        elif w <= stop:
            assert Z <= env(w)+4*extra
            high += env(w)
        else:
            assert Z <= 4*extra
    assert Z <= low+high+4*extra+(checks == 0)
    return checks


@lru_cache(None)
def bits(q):
    # Exact downward logarithmic grid; no libm.
    return (q**4096).bit_length()-1


def real():
    for j in (10, 12, 14, 16, 18, 20):
        x = 1 << j
        total = smooth = num = 0
        for p in fk.inert_primes(x+1, 2*x):
            dec = fk.factorize(p-1)
            vec = [F(bits(q), 4096*j) for q in dec]
            num += scores(vec, F(1, j))
            total += 1
            smooth += all((q**k)**1000 <= 1 << (399*j) for q, k in dec.items())
        print("X,p,actual beta-smooth,grid checks", x, total, smooth, num, flush=True)


def finite_sieve():
    # The primitive two-factor term is the product of two centred indicators.
    for x in (1000, 10000):
        pp = fk.inert_primes(x+1, 2*x)
        count = 0
        for ell, q in combinations([p for p in fk.primes_upto(101) if p > 2], 2):
            den = (ell-1)*(q-1)
            for p in pp:
                X1 = (p-1) % ell == 0
                X2 = (p-1) % q == 0
                a1 = (ell-1)*X1-1
                a2 = (q-1)*X2-1
                assert ((p-1) % (ell*q) == 0) == (X1 and X2)
                assert den*(X1 and X2)-1 == a1+a2+a1*a2
                count += 1
        print("CRT decomposition", x, count)
    # Endpoint and turning-point cases of the dual inequality.
    opts = [xi, a, b, alpha-b, alpha, stop, m0, F(1,2), F(57,100),
            F(3,5), F(9,10), b+xi, a+xi, stop+xi, alpha+xi]
    checks = 0
    for i in range(1, 6):
        for case in combinations(opts, i):
            if sum(case) <= 1:
                scores(case, F(0))
                checks += 1
    print("critical patterns", checks, "PASS", flush=True)


if __name__ == "__main__":
    expectations()
    finite_sieve()
    real()
    print("PASS")
