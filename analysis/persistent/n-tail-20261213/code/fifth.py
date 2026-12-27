#!/usr/bin/env python3
"""Here: python3 -I -B -S code/fifth.py"""
from fractions import Fraction as F
from itertools import combinations_with_replacement as multi
from math import gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors

def widths():
    # Endpoints in the exponent scale; all the comparisons are affine.
    for w in range(1,1001):
        t=F(w,10**7)
        h=F(1,10)
        low=h-3*t
        high=h+13*t
        amin=2*h-3*t
        amax=2*h+t
        assert 2*high<3*h-2*t
        assert 2*t<low and 5*high+t<6*h-5*t/2
        assert 7*low>6*h+3*t/2
        assert amax+t-2*low<=8*t
        assert F(1,2)-amax-t-2*high>=h-28*t
        assert h-28*t>16*t and h-28*t>F(9,100)
        assert 3*(h-28*t)>amax and high+8*t<amin
        assert F(1,2)+2*amax+F(96,1000)<=F(997,1000)
    print('widths',w)

def examples():
    # Ordinary prime coindices, independent of primality of 2M+1 or the bases.
    N=1<<20;X=N**10
    Q=F(1002,1000)
    assert Q**10000<=X
    ps=[p for p in fk.primes_upto(N) if 10000*p>9998*N][-10:]
    assert len(ps)>=8
    n=3**19*5**4
    assert N*N//2<n<N*N and n%2 and max(fac(n))<min(ps)
    count=0
    for i,j in multi(ps[-2:],2):
        A=i*j
        for p in multi(ps[:6],6):
            B=prod(p)
            M=n*A*B
            assert X//2<M<X and gcd(A,B)==1
            assert N*N<Q**3*A and A<=Q*N*N
            assert A*X<Q**2*B**2 and B**2<Q**2*A*X
            assert max(i,j,*p)**2<A*Q**24
            # Every pair is too small, and every triple is too large.
            lst=sorted([i,j,*p])
            assert prod(lst[-2:])<A*Q
            assert Q*A*prod(lst[:3])>N**5
            if count%41==0:
                assert all(not(A*Q<=u*w and Q*A*u*w<=N**5)
                           for u in divisors(A) for w in divisors(B))
            count+=1
    print('integer patterns',count,'first primes',ps,'n',n)

def harmonics():
    primes=fk.primes_upto(1<<20)
    for a in range(1,19):
        v=1<<a
        ps=[p for p in primes if v<p<=2*v]
        assert len(ps)*a<=2*v
        assert sum(F(1,p-1) for p in ps[:200])<=F(2,a)
    for k in (100,101,200,1000,10000):
        w=F(1,4)-F(1,k)
        assert F(24,100)<=w<F(1,4) and 4*w-2==-1-F(4,k)
        assert 2**26*k*k>96*k+417
    print('harmonics and terminal powers passed')

if __name__=='__main__':
    assert __debug__
    widths();examples();harmonics()
