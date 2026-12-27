#!/usr/bin/env python3
"""Here: python3 -I -B -S code/through.py"""
from fractions import Fraction as F
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors,Cell,inflation
from weighted import phi0

def scales():
    # log V>=2^25 k^2, log P<=2 log V; use ln2 between 1/2 and 7/10.
    for k in [100,101,217,400,4096,10**9]:
        w=F(1,4)-F(1,k)
        J=2**25*k*k
        assert F(6,25)<=w<F(1,4)
        assert J<2**26*k*k*F(2,3)-1
        assert J>10000 and J//5>256
        assert (F(1,5)+F(1,10000))<F(1,4)-F(1,k)
        assert 2**25+10+k < 4*2**25*k-100
    assert F(1,2)+2*F(201,1000)+F(1,50)==F(922,1000)
    assert 2*F(1,5)+2*F(1,10000)+F(96,1000)-F(1,2)==-F(38,10000)
    assert 8+2**203+120<2**212
    assert F(798137,10**6)+(F(209762,10**6)+F(3,10**10))**2/F(219,1000)+F(3,10**10)<F(9991,10000)
    print('scales and reserve passed')

def samples():
    n=pairs=0;witnesses=0
    for j in range(5,19):
        X=1<<j
        for p in fk.inert_primes(X+1,2*X):
            c=Cell(*fk.periods(p))
            M=(p-1)//2;A=M//c.H
            assert inflation(c.r)<=2**len(fac(A))*2**len(fac(M//A))
            if A<=1 or A**1000>X**201:continue
            n+=1
            for d in divisors(M//A):
                assert phi0(A*d)>=phi0(A)*phi0(d)
                assert (p-1)%(2*A*d)==0
                assert pow(9 if c.h==c.H else 25,M//A,p)==1
                pairs+=1
                if d**125<=X**12:witnesses+=1
    print('small labels, moduli, short',n,pairs,witnesses)
    # Compress tau^2 with the same number of bins and same power as in the proof.
    P=fk.primes_upto(4000)
    for j in (200,500,1000,2000,10000):
        for pack in (P,P[::-1],[3]*5000,[5,7,11,13]*1500):
            a=1;large=0;bins=[1];tau=[1]
            from collections import Counter
            ex=Counter();inner=Counter()
            for l in sorted(pack[:min(len(pack),5000)]):
                if a*l>1<<j:break
                a*=l;ex[l]+=1
                if l**50>1<<j:large+=1;continue
                if (bins[-1]*l)**50>1<<j:
                    bins.append(1);tau.append(1);inner.clear()
                bins[-1]*=l
                tau[-1]=tau[-1]//(inner[l]+1)*(inner[l]+2);inner[l]+=1
            assert large<=50 and len(bins)<=101
            assert prod(q+1 for q in ex.values())**2<=2**100*max(tau)**202
    print('tau tests passed')
if __name__=='__main__':
    assert __debug__
    scales();samples()
