#!/usr/bin/env python3
"""Here: python3 -I -B -S code/sparse.py"""
from collections import Counter
from math import gcd,lcm,prod
from pathlib import Path
import sys
from fractions import Fraction as F
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors


def test(M,A,B,X,stats):
    assert 2*M>=X and M<=X and A<=B and M%lcm(A,B)==0
    assert A**10>X
    C=gcd(A,B);D=M//C
    if D==1:return
    if any(X<z**10 and z**5<=X**2 for z in divisors(A*B)):
        stats['mid']+=1;return
    t=prod(p**e for p,e in fac(A*B).items() if p**10<=X)
    assert t**10<=X
    if C**5>X**2:
        assert D**5<X**3;stats['short']+=1;return
    r=max(fac(A));s=max(fac(B))
    assert r!=s and min(r,s)**5>X**2 and t*r*s==A*B
    q=max(fac(D));assert q==max(r,s)
    assert (A*B*C)**16*X**3<=q**48
    stats['cross']+=1


def formal():
    stats=Counter()
    for M in range(3,5000,2):
        X=1<<(M.bit_length())
        for A in divisors(M):
            if A**10>X:
                for B in divisors(M):
                    if A<=B:test(M,A,B,X,stats)
    print('odd M',sorted(stats.items()))


def relations():
    stats=Counter();n=0
    for j in range(4,19):
        X=2**j
        N=1
        while (N+1)**10<=X**3:N+=1
        for p in fk.inert_primes(X+1,2*X):
            h,g=fk.periods(p);M=(p-1)//2
            A,B=sorted((M//h,M//g))
            if A**10>X:test(M,A,B,X,stats)
            if lcm(h,g)**5>X**3:continue
            dic={}
            for i in range(N+1):
                for j2 in range(N+1):
                    z=pow(9,i,p)*pow(25,j2,p)%p
                    if z in dic:
                        a,b=dic[z];r=i-a;s=j2-b
                        u=9**max(0,r)*25**max(0,s)
                        v=9**max(0,-r)*25**max(0,-s)
                        assert 0<abs(u-v)<225**N and (u-v)%p==0
                        n+=1;break
                    dic[z]=(i,j2)
                else:continue
                break
            else:raise ValueError('missing relation')
    print('actual structural disjunction',sorted(stats.items()),'short certificates',n)


def budget():
    assert F('0.209762')**2>F(44,1000)
    assert F(1,10**18)+F('0.005181480011749123')+F('0.038818519988250876')==F(11,250)
    assert F('0.005181480011749123')+F('0.038818519988250877')==F(11,250)
    assert F('0.798137')+(F('0.209762')+F(2,10**10))**2/F('0.219')+F(2,10**10)<F('0.9991')
    assert 10**7>54+8+2*10**6
    print('joint cutoff check passed')


if __name__=='__main__':formal();relations();budget()
