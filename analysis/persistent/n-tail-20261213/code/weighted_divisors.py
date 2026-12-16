#!/usr/bin/env python3
"""Here: python3 -I -B -S code/weighted_divisors.py"""
from fractions import Fraction as F
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors

def upper_exp(x,n):
    t=s=F(1)
    for j in range(1,n+1):
        t*=F(x,j);s+=t
    return s+t*x/(n+1-x)

def sizes():
    assert F(96,1000)-F(1,1000)==2*F(19,400)
    assert 15*F(19,400)-F(7,10)==F(1,80)
    assert 2<sum(F(7,10)**i/F(prod(range(1,i+1))) for i in range(6))
    assert 4+4*upper_exp(15,100)+1001<2**24
    for p in fk.primes_upto(10000):
        assert (1+F(2*p,(p-1)**2))*F((p-1)**2,p*p)==1+F(1,p*p)
    # 1 + log x majorants have independent coefficient checks.
    print('constants OK')

def trial(plist,j):
    # Check all cutoffs with integer powers, including the
    # scale where the entire radical first exceeds X^.096.
    assert prod(plist)<=(1<<j)
    y=1<<(96*j//1000)
    if 96*j%1000:
        # test S^125 <= 2^(12j) in the last one-bit interval
        def ok(S):
            if S<=y:return True
            if S>=y*2:return False
            return S**125<=1<<(12*j)
    else:
        def ok(S):return S<=y
    R=1;r=0
    for p in plist:
        if ok(R*p):R*=p;r+=1
        else:break
    if r==len(plist) or plist[r]**1000>1<<j:
        assert len(plist)-r<=1000
        return 'small',r,0
    p=plist[r]
    lo=1000;hi=j+1
    while hi-lo>1:
        k=(lo+hi)//2
        if p**k<=1<<j:lo=k
        else:hi=k
    assert p**lo<=1<<j<p**(lo+1)
    assert len(plist)-r<=lo+1
    assert ok(R) and not ok(R*p) and R**200>1<<(19*j)
    # A subset and its complement give a product >= X^.0475 in at least one arm.
    v=1
    for i,x in enumerate(plist[:r]):
        if (i*17+9)%23<11:v*=x
    assert max(v,R//v)**400>1<<(19*j)
    return 'large',r,lo

def enumerate_small():
    s=t=0
    for n in range(1,12001):
        f=fac(n)
        assert trial(sorted(f),max(1,(n-1).bit_length()))[0]=='small'
        s+=1
        for d in divisors(n):
            t+=1
            assert len(f)<=len(fac(d))+len(fac(n//d))
    print('small inputs, divisor splits',s,t)
    primes=fk.primes_upto(170000)
    for a,b in ((0,2000),(500,5000),(0,10000),(6000,14000)):
        ls=primes[a:b];j=prod(ls).bit_length()
        branch,r,m=trial(ls,j)
        assert branch=='large'
        print('large branch',len(ls),j,r,m)

if __name__=='__main__':
    assert __debug__
    sizes();enumerate_small()
