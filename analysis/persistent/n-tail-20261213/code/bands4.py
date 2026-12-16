#!/usr/bin/env python3
"""Here after SMOOTH 5.4: timeout 300 python3 -I -B -S code/bands4.py .work/full4.bin"""
from collections import Counter
from math import gcd
from struct import iter_unpack
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import divisors

def heads():
    B=[]
    for j in range(32):
        X=1<<j
        lo=hi=1
        while (lo+1)**200<=X**23:lo+=1
        while (hi+1)**100<=X**19:hi+=1
        assert lo<1024 and hi<1024
        B.append((lo,hi))
    return B

def classify(p,q,a,b,X):
    c=gcd(a,b)
    if q>=2*a or q**300>=a**300*X:return 'top'
    if c**300>=X:return 'common'
    if b**300*X<=(a*X)**150:return 'intersection'
    if b**300>=(a*X)**150*X:return 'short'
    assert any((u*v)**300>=a**300*X and (a*u*v)**300<=X**149
               for u in divisors(a) for v in divisors(b))
    return 'band'

def total(file):
    ct=Counter();ends=heads();firsts={};n=0
    with open(file,'rb') as f:
        while data:=f.read(1<<22):
            assert len(data)%16==0
            n+=len(data)//16
            for p,q,h,g in iter_unpack('<4I',data):
                j=p.bit_length()-1;M=(p-1)//2
                lo,hi=ends[j]
                a=M//max(h,g)
                if lo<a<=hi:
                    b=M//min(h,g)
                    z=classify(p,q,a,b,1<<j)
                    ct[z]+=1
                    if z not in firsts or p<firsts[z][0]:firsts[z]=(p,q,h,g,a,b)
    assert n==94650316
    print('prefix',n,'test interval',sum(ct.values()),sorted(ct.items()))
    for k,row in sorted(firsts.items()):print(k,*row)

if __name__=='__main__':total(sys.argv[1])
