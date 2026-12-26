#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/endpoints.py"""
from fractions import Fraction as F
from math import lcm, prod
from pathlib import Path
import sys

src=Path(__file__).resolve().parent
sys.path.insert(0,str(src))
from cover import fk
from shared import divs
from targets import iroot
from thresholds import thresholds
import majority


def constants():
    assert 2**15*512*30*8 + 278 < 2**32
    assert F(2**30,1)/F(1,5)**2 + 1 < 2**35
    assert F(86,1000)*210>18 and 1000*2**35*10**4<10**18
    assert F(44,1000)*16<1
    assert F(208*4,3)+F(8,100*9)<278
    for b in [F(453,1000),F(304,1000),F(399,1000)]:
        for a in thresholds(b):
            assert F(3,20)<a<F(17,20)
        for j in [2,3,4,7,8,20,70,10000]:
            a=1-b+b/j
            assert F(3,20)<3*a/4<(a+F(1,2))/2<a<F(17,20)
    print("endpoint constants PASS")


def primes():
    # Use p, rather than X, as the base for both narrow boundaries.
    # No large-X theorem is used in these small tests.
    cells={}
    for x in (1000,10000,100000,1000000):
        y=iroot(x**453,1000)
        ps=[p for p in fk.inert_primes(x+1,2*x) if
            max(t**a for t,a in fk.factorize(p-1).items())<=y]
        for name in ("H","D3"):
            a=F(1547,2000)
            delta=F(1,500)
            counts=[0]*6
            for p in ps:
                if name=="D3" and p%3!=1:
                    continue
                h,g=fk.periods(p)
                J=max(h,g) if name=="H" else lcm(h,g)
                assert (p-1)%J==0
                lower=p**1543
                mid=p**1547
                upper=p**1551
                v=J**2000
                counts[0]+=1
                counts[1]+=v<lower
                counts[2]+=lower<=v<=mid
                counts[3]+=mid<v<=upper
                if p not in cells:
                    # Binary search division powers without floating point.
                    A=sorted(divs(p-1))
                    left,right=0,len(A)
                    while left<right:
                        k=(left+right)//2
                        if A[k]**2000<lower:
                            left=k+1
                        else:
                            right=k
                    cells[p]=left<len(A) and A[left]**2000<=upper
                counts[4]+=cells[p]
                counts[5]+=v<=upper
                assert v>upper or v<lower or cells[p]
                assert a-delta==F(1543,2000) and a+delta==F(1551,2000)
            assert sum(counts[1:4])==counts[5]<=counts[1]+counts[4]
            print(x,name,*counts,flush=True)


def wide_marks():
    majority.small_primes=fk.primes_upto(600)
    tests=direct=comp=0
    for k in range(9,14):
        p,root,ps,trials=majority.make_prime(1,1,k)
        w=max(ps)
        T=prod(ps)//w
        ds=[1]
        for q in [2]+[t for t in ps if t!=w]:
            ds.extend([v*q for v in ds])
        # kappa=3/20, Delta=1/240, X=2^600, U=d=1.
        assert 600*F(1,240)>=2 and F(1,240)<F(3,20)/32
        for a in (90,240,300,400,464,509,510):
            for t in ds:
                for R in (t,t*w):
                    tests+=1
                    R2=R*R
                    if not 1<<(2*a-5)<=R2<=1<<(2*a+10):
                        continue
                    if R%w==0:
                        direct0=(p-1)//R
                        c=600-a
                        comp+=1
                    else:
                        direct0=R
                        c=a
                        direct+=1
                    m=direct0//(2 if direct0%2==0 else 1)
                    assert T%m==0 and 1<<(2*c-15)<=m*m<=1<<(2*c+10)
                    assert m>1<<45
    print("extended marks",tests,direct,comp)


if __name__=="__main__":
    constants()
    wide_marks()
    primes()
