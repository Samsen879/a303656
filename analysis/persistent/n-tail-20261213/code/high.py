#!/usr/bin/env python3
"""Replay: python3 -I -B -S code/high.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import comb,gcd,prod
from pathlib import Path
from resource import RLIMIT_AS,setrlimit
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk

def edges():
    # Errors compared against 3^(-7Q), using exp(x)<3^x.
    for Q in [10000,12345,20000,30000]:
        e=F(1,Q**10);d=F(1,Q**3)
        assert 2**(Q//2)>2**20*Q**63
        assert 8*10**5*Q*d<4*F(100,121)-3
        assert d/10-e>=d/11
        b=3**(7*Q)
        assert b*102*Q*11**(Q+1)*5 < Q**(7*(Q+1))
        assert b*10**5*Q*800**Q*5 < Q**(10*(Q+1))
        assert b*480*4**Q*5<Q**(10*(Q+1))
        assert b*20*(1+Q**9)*5<Q**(Q+1)
        assert 14*Q< Q**3//2 and b*80*Q**10*5<2**(14*Q)
    for k in [1000,1001,10000,20000]:
        Q=k**4
        assert 5+2*k+(1000*k+1)*24*k<Q
        assert 10**5*(1+24*k)**8*Q**27<3**(9*k)
        assert 3**(7*k)<2**(1000*k)
        assert (3**(60*k)*8*(Q+1)*(1+24*k)**8).bit_length()<=Q
        assert F(998,1000)-F(1002,1000)*F(13,15)>F(1,8)
        assert 60*5*(1+24*k)**8*4000 <2**(900*k)
    print("analytic/sieve endpoints",4,4)

def kernels():
    n=0
    for b in [1,3,5,7,17,41]:
        for a in range(-b,b+1):
            x=F(a,b)
            assert 3+4*x+2*x*x-1==2*(1+x)**2>=0
            for c in range(-b,b+1):
                t=F(c,b)
                if x*x+t*t>1:continue
                # Complex point in disk of radius eta/10 with Re <= 1.
                u=1+abs(x)/10
                assert u/(u*u+(t/10)**2)>=F(100,121)
                n+=1
    # At a pole of the local logarithmic derivative, Taylor
    # coefficients reproduce the factors in the high-order filter.
    sums=0
    for d in [2,10,100]:
        ep=F(1,d)
        for beta in [F(1),1-ep,1-2*ep,1-ep/11]:
            b=[1/(1+ep-beta)]
            for j in range(15):
                val=(-1)**j*b[-1]*ep**(j+1)
                assert val==(ep/(1+ep-beta))**(j+1) and 0<=val<=1
                b.append(-b[-1]/(1+ep-beta))
                sums+=1
    print("positivity grid, Taylor coefficients",n,sums)

def real():
    # Orthogonality on the product of cyclic unit groups:
    # exponents at 4,3^a,5^b and a variable prime.
    checks=0
    for a,b,t in product([2,3],[2,3],[1,7,11]):
        sizes=(2,2*3**(a-1),4*5**(b-1),max(t-1,1))
        for r in [1,3,5]:
            i={1:0,3:1,5:2}[r]
            step=sizes[i]//(r-1 if r>1 else 1)
            def equiv(x):
                return tuple(v%step if h==i else v for h,v in enumerate(x))
            m=Counter()
            for vec in product(*(range(n) for n in sizes)):
                if any(equiv(tuple(2*v%n for v,n in zip(vec,sizes)))):continue
                u=equiv(vec)
                assert all(2*v%n==0 for v,n in zip(u,sizes))
                m[u]+=1
            assert all(count==max(r-1,1) for count in m.values())
            assert len(m)==2**(sum(s>1 for s in sizes)-(r!=1))
            checks+=1
    print("real quotient classes",checks)

def inclusion():
    primes=[7,11,13,17,19,23,29,31,37]
    V=prod(1-F(1,p-1) for p in primes)
    d=0
    for ell in range(len(primes)+1):
        for fs in combinations(primes,ell):
            a=prod(fs)
            v=F(0)
            for i in range(len(primes)+1):
                for ss in combinations(primes,i):
                    if prod(ss)%a:continue
                    v+=F((-1)**i,prod(p-1 for p in ss))
            assert v==(-1)**ell*V/prod(p-2 for p in fs)
            assert a<=prod(p-2 for p in fs)**2
            d+=1
    for w in range(101):
        s=0
        for j in range(w+3):
            s+=(-1)**j*comb(w,j)
            assert (-1)**j*(s-int(w==0))>=0
    print("exceptional subproducts and alternating cutoffs",d,101)

def small():
    total=ok=selected=0
    for r,q in ((3,5),(5,3)):
        for k in [1,2,3,4,5]:
            D=q*r**k
            count=Counter()
            pair=1
            for j in range(1,1001):
                m=1+30*j
                p=1+2*D*m
                if not fk.is_prime(p):continue
                total+=1
                assert fk.is_inert(p) and gcd(m,30)==1
                h,g=fk.periods(p)
                good=pow(3,(p-1)//r,p)!=1 and pow(5,(p-1)//r,p)!=1 and pow(3,(p-1)//q,p)!=1
                assert good==(gcd(h,D)==D and gcd(g,D) in (D,D//q))
                if not good:continue
                ok+=1
                assert pow(3,h,p)==p-1 and pow(5,g,p)==1
                assert h//gcd(h,m)==D and g//gcd(g,m)==gcd(g,D)
                count[gcd(g,D)]+=1
                if min(fk.factorize(m))>31 and gcd(pair,m)==1:
                    pair*=m
                    selected+=1
            assert sum(count.values())
    print("real AP primes, allowed projected orders, greedy (cutoff 31)",total,ok,selected)

if __name__=="__main__":
    assert __debug__
    setrlimit(RLIMIT_AS,(96<<20,96<<20))
    edges();kernels();real();inclusion();small()
