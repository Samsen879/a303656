#!/usr/bin/env python3
"""Replay: python3 -I -B code/trace_bound.py"""
from fractions import Fraction as F
from pathlib import Path
from csv import DictReader
from math import gcd,lcm,prod
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk

with Path(__file__).with_name("receipts").joinpath("traces.csv").open() as f:
    data={int(r['p']):tuple(int(r[k]) for k in ('h','g','z')) for r in DictReader(f)}
assert len(data)==39
for p,(h,g,z) in data.items():
    assert fk.periods(p)==(h,g)
    assert h*g<240**12 and 1<=z<p

def check(p,A,B):
    h,g,z=data[p]
    assert (pow(9,A*pow(2,-1,h)%h,p)+pow(25,B*pow(2,-1,g)%g,p))%p==z

for tag,p,q,u,d,t in (("H",11,23,34,55,55),("V",31,23,5,33,165),("D",7,67,8,33,33)):
    assert gcd(prod(data[p][:2]),prod(data[q][:2]))==1
    for j in (p,q):
        h,g,z=data[j]
        if tag=="H": assert d%h==0 and t%g==0
        if tag=="V": assert d%g==0 and t%h==0
        if tag=="D": assert d%h==d%g==t%h==t%g==0
    rows=[]
    for i in range(d):
        if gcd(i,d)!=1:continue
        if tag=="D" and i%11!=u%11 or tag!="D" and i!=u: continue
        for j in (p,q):
            check(j,0 if tag=="V" else i,0 if tag=="H" else i)
        rows.append(i)
    phi=sum(gcd(i,d)==1 for i in range(d))
    assert F(len(rows),phi)*F(5,6)**len(fk.factorize(t))>F(1,80)
    print(tag,rows,phi)
tests=0
for n in range(2,55):
    for i in range(n+1):
        a=F(i,n)
        for j in range(1,n//2+1):
            d=F(j,n)
            b=a*a/(4*d*(1-d))
            beta=max(F(0),(a-d)/(1-d))
            loss=b-beta
            assert loss>=0 and beta<=a
            assert max(a/2-beta,0)**2<=loss
            assert 1-beta<=2*(1-a) or a==1
            tests+=1
print("kernel",tests)
for r in (39,40,332398):
    c=25*80**2*(1+r)
    shift=c.bit_length()
    print(r,"exponent",3*r+shift)
    assert c<2**shift
    if r<=40: assert 3*r+shift<=143
for k in range(1,9):
    n=3**(k-1)
    value=3**(2*n)-3**n+1
    assert value%4==3 and value%3!=0
    if k<=4:
        fs=fk.factorize(value)
        assert any(p%4==3 for p in fs)
        assert all(fk.periods(p)[0]==3**k for p in fs if p%4==3)
