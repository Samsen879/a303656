#!/usr/bin/env python3
"""Here: python3 -I -B -S code/native_guard.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod, gcd, lcm, isqrt, log
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
from shared_power import primepart

def vectors(H):
    return [(a,b) for a,b in product(range(-H,H+1),repeat=2) if a>0 or (a==0 and b>0)]

def first(p,x,D):
    r=D
    for l in fac(D):
        while r%l==0 and pow(x,r//l,p)==1:r//=l
    return r

def real():
    stats=Counter()
    for p in fk.inert_primes(7,10000):
        h,g=fk.periods(p);D=lcm(h,g);s=D//gcd(h,g)
        q=max(fac(D));L=primepart(D,q);r=D//L
        pts=[]
        for c in product((0,1),repeat=2):
            sol=list(fk.fibre(p,c,0))
            if not sol:continue
            assert len(sol)==gcd(h,g)
            for i,j in sol[:3]:
                A,B=2*i+c[0],2*j+c[1]
                assert s==D//gcd(h,g) and A%(h//gcd(h,g))==0 and B%(g//gcd(h,g))==0
                pts.append((A,B))
        for a,b in vectors(4):
            base=pow(9,a,p)*pow(25,-b,p)%p
            f=first(p,base,D);d=D//f
            u=gcd(a,b);v=d//gcd(d,u)
            assert pow(base,f,p)==1
            assert (r<=d and d%r==0)==(pow(9,L*a,p)==pow(25,L*b,p))
            for A,B in pts:
                assert (A*b-B*a)%d==0 and (A*(b//u)-B*(a//u))%v==0
                stats['incidences']+=1
            stats['relations']+=int(d%r==0)
            stats['nonprimitive']+=int(u>1)
            stats['pairs']+=1
    print(stats)

def angles():
    tests=guards=0
    for l in (3,5,7,11,13):
        for k in range(1,5):
            d=l**k
            for B in (1,2,4,7,12,20):
                V=[(a,b) for a,b in vectors(B) if gcd(a,b)==1]
                for A0,B0 in ((0,1),(1,0),(2,3),(5,2),(3,4),(7,29),(13,17)):
                    assert gcd(A0,B0)==1
                    c=sum((A0*b-B0*a)%d==0 for a,b in V)
                    assert (c-1)*d<=8*B*B
                    tests+=1
            if d>170: continue
            for G in (1,2,5,10,24):
                U=isqrt((d-1)//(k*k*G))
                V=[(a,b) for a,b in vectors(U) if gcd(a,b)==1]
                raw=sum(any((A*b-B*a)%d==0 for a,b in V) for A,B in product(range(d),repeat=2))
                assert raw<=d*len(V) and raw*G*k*k<=4*d*d
                guards+=1
    print('lattice, forced-union checks',tests,guards)

def costs():
    seen=0
    for q in (3,5,7,17,127):
        for R in (1,2,3,10,100,1000):
            N=1024*R**2
            for j in range(5):
                B=N*(5**j)//4**j
                assert B>=1024 and B//4>=B/5
                assert q**80>1200*512**2 and B-2*(B//4)>=80
                seen+=1
    assert F(18,2**20)+F(1,2**240)+F(1,2**20)+F(1,10000)<F(1,4000)
    assert F('.798137')+F('.044')/F('.219')+F(1,2**720)<F('.9991')
    print('block checks',seen)

if __name__=='__main__':real();angles();costs()
