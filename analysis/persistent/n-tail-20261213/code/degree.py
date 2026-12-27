#!/usr/bin/env python3
"""Here: python3 -I -B code/degree.py"""
from fractions import Fraction as F
from math import comb,gcd,ceil,isqrt,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import divisors
from torus_barrier import phi


def price(points,D,limit):
    # Each tuple is a representative (a,b,t), units of weight t on
    # the whole orbit; the two exponents use a common primitive Dth root.
    G=set()
    for a,b,t in points:
        assert gcd(a,b,D)==1
        orb={(a*u%D,b*u%D) for u in range(1,D+1) if gcd(u,D)==1}
        assert len(orb)==phi(D) and not G&orb
        G.update(orb)
    z=sum(F(t*t,phi(D)) for a,b,t in points)
    best=F(0)
    for a in range(-limit,limit+1):
        for b in range(0,limit+1):
            if gcd(a,b)!=1:continue
            w=max(max(0,a)+max(0,b),max(0,-a)+max(0,-b))
            if w>limit:continue
            byord={}
            for i,j,t in points:
                e=D//gcd(D,a*i+b*j)
                byord[e]=byord.get(e,0)+t
            best=max(best,max(F(v,phi(e)*w) for e,v in byord.items()))
    return z,best


def triangle():
    for m in [1,3,9,27,81]:
        D=3*m
        pts=[(1,u,1) for u in range(2,D,3)]
        assert len(pts)==m and phi(D)==2*m
        # A larger w has (sum of weights) / w < 1/2.
        z,b=price(pts,D,2*m)
        assert z==b==F(1,2)
        for a in range(D):
            for c in range(D):
                assert ((a%3,c%3) in [(1,2),(2,1)])==(gcd(a,D)==gcd(c,D)==1 and c%3==(-a)%3)
        print("sharp",m,z,b)
    for D in [3,5,9,15,21]:
        z,b=price([(1,1,1)],D,1)
        assert b==1 and z==F(1,phi(D))
    print("lower sharp PASS")


def approx():
    # Integer verification using a lower and upper rational bracket for A.
    for sizes in [[1,2,6],[8,12,40],[2]*11,[10,16,22,72]]:
        weights=[F((i+1)**2,3+i) for i in range(len(sizes))]
        z=sum(v*v/s for s,v in zip(sizes,weights))
        U=10**14
        a=F(isqrt(int(z*U*U))+1,U)
        assert (a-F(1,U))**2<=z<a*a
        for d in (10,100,1000,10000,1000000):
            m=[max(0,int(d*v/(s*a))-1) for v,s in zip(weights,sizes)]
            rows=sum(s*j*(j+1)//2 for s,j in zip(sizes,m))
            assert rows<comb(d+2,2)
            score=sum(v*j for v,j in zip(weights,m))/d
            assert score<=a and score>=a-2*sum(weights)/d-F(3,U)
    print("dimension and limits PASS")


if __name__=="__main__":
    assert __debug__
    triangle();approx()
