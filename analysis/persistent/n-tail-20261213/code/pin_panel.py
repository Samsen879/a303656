#!/usr/bin/env python3
"""Rebuild: python3 -I -B code/pin_panel.py > .work/pin_panel.csv"""
from math import isqrt, lcm
import sys


def panel(limit=10**7):
    prime=bytearray(b'\1')*(limit+1)
    prime[:2]=b'\0\0'
    for d in range(2,isqrt(limit)+1):
        if prime[d]:
            prime[d*d::d]=bytes((limit-d*d)//d+1)
    divs=[i for i in range(3,isqrt(limit)+1,2) if prime[i]]
    for p in range(7,limit+1,4):
        if not prime[p]: continue
        n=(p-1)//2
        rest=n
        primes=[]
        for q in divs:
            if q*q>rest:break
            if rest%q:continue
            primes.append(q)
            while rest%q==0:rest//=q
        if rest>1:primes.append(rest)
        def multiplicative_order(b):
            a=n
            assert pow(b,a,p)==1
            for q in primes:
                while a%q==0 and pow(b,a//q,p)==1:
                    a//=q
            return a
        h=multiplicative_order(9)
        g=multiplicative_order(25)
        D=lcm(h,g)
        top=max(q for q in primes if D%q==0)
        assert h>1 and g>1 and n%D==0
        yield p,h,g,top


if __name__=="__main__":
    limit=int(sys.argv[1]) if len(sys.argv)>1 else 10**7
    print('p,h3,h5,top')
    total=0
    for t in panel(limit):
        print(*t,sep=',')
        total+=1
    if limit==10**7:
        assert total==332397
