#!/usr/bin/env python3
"""Here: python3 -I -B -S code/coindex.py"""
from math import prod,isqrt,gcd,lcm
from pathlib import Path
from fractions import Fraction as F
from collections import Counter,defaultdict
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,fee,fk,divisors
from reciprocal_check import phi


def large_factor(u,t,n):
    a=1
    for l,e in fac(u).items():
        for _ in range(e):
            a*=l
            if a>t:
                if a<=n:return 'medium',a
                assert l*t>n
                return 'prime',l
    assert u<=t
    return 'small',1


def test():
    c=Counter()
    for n in [8,50,91,125,400,6000]:
        for t in [2,3,7,11,21,40]:
            if n<t:continue
            for u in range(1,1601,2):
                k,l=large_factor(u,t,n)
                assert u%l==0
                if k=='medium':assert t<l<=n
                if k=='prime':assert l*t>n and fk.is_prime(l)
                c[k]+=1
    for t in (1,2,3,15,50,200,1000,1234):
        assert sum(F(1,n*phi(n)) for n in range(t+1,6000))<F(20,t)
    print('threshold tests',c)


def primes():
    count=Counter();seen=0
    for j in range(10,18):
        x=2**j
        y=1
        while (y+1)**1000<=x**453:y+=1
        for p in fk.inert_primes(x+1,2*x):
            u=Cell(*fk.periods(p))
            M=(p-1)//2;A=M//u.h;B=M//u.g;T=min(A,B)
            assert M//u.D==gcd(A,B) and M//lcm(A,B)==gcd(u.h,u.g)
            q=max(fac(M))
            if max(A,B)<=5 and q>5:
                assert q==u.ell and gcd(u.h,u.g)%q==0 and 10*u.H>=x
                count['large']+=1
                if max(l**e for l,e in fac(M).items())<=y:count['smooth']+=1
            for a in divisors(A):
                for b in divisors(B):
                    assert M%lcm(a,b)==0
                    seen+=1
            for v in (A,B):
                if v<=3:continue
                kind,n=large_factor(v,3,isqrt(x)//3)
                if kind=='medium':count['medium']+=1
                else:
                    assert (isqrt(x)//3)<3*n
                    if n>2*isqrt(x):
                        assert min(u.h,u.g)*2<=isqrt(x)+1
                        count['short']+=1
                    else:count['window']+=1
    assert min(count.values())>0
    print('orders',count,seen)


def endpoints():
    for q in (10**8,10**9,10**16,10**48):
        assert 1000*(11*q.bit_length()+10)<F(1,2*10**11)*q**11
        assert 20+50*q.bit_length()<q//100
        for v in (q**8,q**11,q**12):
            assert 9*q*10**6<100*v
            assert 4*q*10**8<100*v
            assert 100*(F(10*q,100)+20)<F(49,100)*25*q
            assert 30*q*10**9<v
            assert F(100,99)*100*(F(v,10**8)+20)<F(2*v,10**6)
    print('endpoints passed')


if __name__=='__main__':
    test();primes();endpoints()
