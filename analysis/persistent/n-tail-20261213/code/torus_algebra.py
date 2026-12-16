#!/usr/bin/env python3
"""Here: python3 -I -B code/torus_algebra.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations,product
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from torus_barrier import phi,divisors


def sylvester():
    # Two blocks of shifts of lengths 2d and d, respectively.
    # Test the determinant degree and local exponent arguments on
    # every permutation, with no appeal to noncancellation.
    c=0
    for d in range(1,4):
        rows=[(d,t) for t in range(2*d)]+[(2*d,t) for t in range(d)]
        for order in permutations(range(3*d)):
            t=[j-i for j,(_,i) in zip(order,rows)]
            if any(v<0 or v>m for v,(m,_) in zip(t,rows)):continue
            assert sum(t)==d*2*d
            assert sum(m-v for v,(m,_) in zip(t,rows))==2*d*d
            for a in range(1,d+1):
                assert sum(max(0,a-v) for v in t)>=a*a
            c+=1
    print("Sylvester terms",c)


def roots():
    count=0
    for D in [3,5,9,15,25,27,45,75]:
        units=[x for x in range(D) if gcd(D,x)==1]
        assert phi(D)==len(units)
        for s in units:
            for a,b in product(range(-4,5),repeat=2):
                if gcd(a,b)!=1:continue
                ell=gcd(D,a+b*s)
                assert gcd(ell,b)==1
                e=D//ell
                hits=Counter((a+b*s)*j%D for j in units)
                assert len(hits)==phi(e) and all(z*phi(e)==phi(D) for z in hits.values())
                assert all(D//gcd(D,v)==e for v in hits)
                count+=1
    print("primitive binomial fibres",count)


def translations():
    # Compare orbit size to determinant constraint.
    for u,v,s,t in [(1,2,4,1),(-1,2,4,2),(2,4,6,8),(3,0,0,1)]:
        delta=u*t-v*s
        for N in (2,4,8,16,32):
            a={(u*i+v*j)%N for i in range(N) for j in range(N)}
            H=[(i,j) for i in range(N) for j in range(N)
               if (u*i+v*j)%N==(s*i+t*j)%N==0]
            assert a
            assert all(i*delta%N==j*delta%N==0 for i,j in H)
            assert len(H)<=delta**2
    print("torsion translations PASS")


def totals():
    A=5*3**17
    B=3*5**12
    z=2*37**2*(F(60000,phi(A))+F(50000,phi(B)))
    assert z<F(91,100)**2
    assert F(60000**2,5*A)>1 and F(50000**2,3*B)>1
    assert F(16*60000**2,45*A)>F(1982,1000)
    assert 2*B*260000000+1<3**37
    print("round and height constants PASS")


if __name__=="__main__":
    assert __debug__
    sylvester();roots();translations();totals()
