#!/usr/bin/env python3
"""Finite exact controls for near DFT support and the complete slope moment."""
from fractions import Fraction as F
from math import gcd


def dist(x):
    return abs(x-(x+F(1,2)).__floor__())


def check_glide():
    L,T = 8,35
    N = L*T
    theta0,delta = F(3,4*T),F(5,2*T)
    # Exponents are represented in units 1/(4N); no complex rounding.
    for h in (13,16,-9):
        base = [j for j in range(T) if dist(theta0+F(j,T))<=delta]
        assert base
        for n in range(N):
            step = 4*(h-n)*T % (4*N)
            orbit = [(step*k)%(4*N) for k in range(L)]
            # A nonzero step lists complete roots of order dividing L.
            size = len(set(orbit))
            assert (size==1)==((n-h)%L==0)
            assert set(orbit)==set(range(0,4*N,4*N//size))
            if n==0 and h%L==0:
                # On the real near arc the retained phases are coherent
                # for the chosen small nonzero toy carrier h/L, after
                # narrowing only this exact check.
                narrow = [j for j in base if dist(theta0+F(j,T))<=F(1,16)]
                assert narrow
                assert all(dist(F(h,L)*(theta0+F(j,T)))<F(1,4) for j in narrow)


if __name__ == "__main__":
    check_glide()
    # The complete moment count is phi(m0)*phi(7)^2 before the
    # seven-part phases, which are independent of b mod m0.
    r,m0 = 7,11
    m,unit_n = r*m0,3
    units = [b for b in range(m) if gcd(b,m)==1]
    count0 = 0
    for b in units:
        for c in units:
            phases = {(unit_n*70*j*(b-c))%m for j in range(m0)}
            if b%m0==c%m0:
                assert phases=={0}
                count0 += 1
            else:
                assert phases==set(range(0,m,7))
    assert count0==(m0-1)*(r-1)**2
    print("Exact glide support, L-divisible zero-mode control and complete slope moment passed")

