#!/usr/bin/env python3
"""From wd3-20261227: python3 -I -B -S code/window.py"""
from fractions import Fraction as F
from itertools import combinations
from math import ceil, gcd, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / 'wave4/tools'))
import fibrekit as fk


def check_windows():
    for v in [F(1,1000),F(1,1001),F(1,1234),F(1,10**6),F(1,10**8)]:
        u = v/12
        b = F(1,2) + F(3,4)*v
        m = ceil(b/v)
        w = b/m
        V = 480*m/v
        assert F(99,100)*v < w <= v
        assert w-v/(10*m)>u and w+v/10 < F(43,20)*v
        assert v*V/(20*m)>=24 and (m-1)*v*V/(20*m)>24
        assert (b-F(1,3)-F(3,2)*v)*V>24
        assert (F(43,20)*v*V+6)/(u*V)<27
        assert u*V == 40*m and (40*m)**3 // 6 > 80*m*m
        assert F(1,2)+F(71,30)*v-b==F(97,60)*v
        assert 2*b-(F(1,2)+F(23,10)*v)==F(1,2)-F(4,5)*v
        assert F(71,30)+F(4,5)==F(19,6)
        assert F(23,10)-F(3,4)==F(31,20)
        assert b < (1-v)*(F(1,2)+F(23,10)*v)
    # Test the product and "last prime" counts in an accessible proxy window.
    A = [p for p in fk.primes_upto(41) if p>17]
    B = [p for p in fk.primes_upto(131) if p>47]
    N = 4000000
    pairs = [(prod(c),q) for c in combinations(A,3) for q in B if N//4<prod(c)*q<=N]
    ds = {r*q for r,q in pairs}
    assert ds and len(ds)==len(pairs)
    assert all(gcd(r,q)==1 and max(fk.factorize(r*q))==q for r,q in pairs)
    assert sum(d for d in ds) > N*len(ds)//4
    print('5 parameter checks, proxy products',len(ds))


if __name__=='__main__':
    check_windows()
    print('PASS')
