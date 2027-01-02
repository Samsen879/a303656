#!/usr/bin/env python3
"""From wd3-20261227: python3 -I -B -S code/budgets.py"""
from math import isqrt,log,ceil
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit import mask_phi


def exponents():
    for a in map(F,('1/1000','1/2000','1/100000','1/1000000')):
        for v,beta in ((a,24*a),(a*a,4*a)):
            b=F(1,2)+F(3,4)*v
            t=F(1,2)+F(71,30)*v
            j=F(3,2)*b-t
            assert j==F(1,4)-F(149,120)*v and j>F(24,100)
            assert 2*b-t>F(49,100)
            assert (t+b)*F(2,3)<2*b
            assert F(11,4)*v+b==F(1,2)+F(7,2)*v<F(1,2)+beta
            assert F(11,4)*v>F(5,2)*v
            assert 2*F(11,4)*v<F(1,2)+v/15
            assert 2*b>t and F(3,2)*b>t
            assert t-b==F(97,60)*v
    print('boundary powers PASS')


def prefix():
    # Purely numerical inequalities, no prime assignments and no covering data.
    for Y in (250,1000,5000):
        top=[d for d in range(Y//2+1,Y+1) if d%2 and mask_phi(d)[0]&4]
        h=isqrt((Y//2)**3)//len(top)
        v=ceil(log(Y))
        assert h>0
        lo=min(top)
        assert len(top)*h<=lo**1.5
        for scale in (1,v,v*v):
            if h<2*scale:
                continue
            assert h//scale>=h/(2*scale)
            curr=0
            for d in top:
                curr+=h//scale
                assert (curr*scale)**2<=d**3
        for e in range(1,Y+1):
            ct=sum(d%e==0 for d in top)
            assert e*ct<=Y
            assert sum(e*h for d in top if d%e==0)<=Y*h
        # Distinct rough divisors of each n are bounded by the powerset size.
        for n in range(lo,3*Y+1):
            divs=sum(n%d==0 for d in top)
            assert divs<=2**(log(n)/log(7))
        print('prefix Y, size, per-term upper, min',Y,len(top),h,lo)


def error_costs():
    t=0
    for Y in (15,73,120,997):
        for P in (8*Y,9*Y,20*Y,75*Y,Y**2):
            for d in range(Y//2+1,Y+1):
                # Count odd indices consistent with P < 2 e d + 1 <= 2 P.
                left=(P-1)//(2*d)
                right=(2*P-1)//(2*d)
                count=(right+1)//2-(left+1)//2
                assert count*8*Y>=P
                assert count==sum(P<2*e*d+1<=2*P for e in range(1,right+1,2))
                t+=1
    print('dyadic price checks',t)


if __name__=='__main__':
    exponents()
    prefix()
    error_costs()
    print('PASS')
