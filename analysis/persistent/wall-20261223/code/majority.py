#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/majority.py"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import factorial, prod, lcm
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk
from shared import divs


def log_bounds(x):
    assert 1<=x<=2
    t=(x-1)/(x+1)
    s=sum(2*t**j/j for j in range(1,49,2))
    return s,s+2*t**49/(49*(1-t*t))


def constants():
    l,h=log_bounds(F(2))
    slo=log_bounds(1/h)[0]/h
    shi=log_bounds(1/l)[1]/l
    alo=1+slo-1/l
    ahi=1+shi-1/h
    assert F(1,2)<slo<shi<F(11,20)
    assert F(7,5)<1/h<1/l<F(3,2)
    assert 96**11<16**20 and 5**11<3**20
    assert F(860713320,10**10)<alo<ahi<F(860713321,10**10)
    print("floor(1e10*s), floor(1e10*gamma)",
          int(slo*10**10),int(alo*10**10))
    assert alo>F(86,1000) and 12*alo>1
    assert 2**33*1000*10**4<10**17
    E=F(11,4)
    assert sum(F(1,factorial(i)) for i in range(9))+F(2,factorial(9))<E
    assert E**3<21
    assert F(12,200)+(E-1)*F(212,200)<2
    assert E*(10+F(24,200))<32
    assert 8*F(3,2)*F(206,200)<F(129,10)
    assert F(1,3)-F(3+4,100)>F(1,4)
    assert F(27,8)*F(206,200)<4
    # exp(1/2+3/2*206/200) < e^(2+.05).
    assert F(201,200)*E**2*F(20,19)<10
    assert 2**15*512*30*8 + 700 < 2**32
    assert 2**15*512*30*8*2 + 800 < 2**33
    print("uniform constants PASS")


def finite_mark():
    # Finite atomic measure. Verify both the all-subsets marking step
    # and the k!-normalised ordered upper bound after dropping repeats.
    ps = (3,5,7,11,13,17,19,23,29,31)
    t = {p:(p**32).bit_length()-1 for p in ps}
    v = {p:F(2*256+t[p],2*256*p) for p in ps}
    M=sum(v.values())
    cases=checks=0
    for intervals in [((a,a+18),(500-a,524-a)) for a in (128,144,192,215,236)]:
        def good(x):
            return any(l<=x<=h for l,h in intervals)
        marked=max(sum(t[p]*v[p] for p in ps if good(t[p]+i)) for i in range(531))
        for k in range(1,len(ps)+1):
            raw=weighted=F(0)
            for row in combinations(ps,k):
                sub=[0]
                for p in row:
                    sub.extend([y+t[p] for y in sub])
                hits=[x for x in sub if good(x)]
                weight=prod(v[p] for p in row)
                raw+=weight*bool(hits)
                weighted+=weight*sum(hits)/128
                assert bool(hits)<=F(sum(hits),128)
                cases+=1
            assert raw<=weighted<=F(k*2**(k-1),128*factorial(k))*marked*M**(k-1)
            assert raw<=M**k/factorial(k)
            checks+=1
    print("marked subset tables, fixed counts",cases,checks)


@cache
def certify_factor(n):
    # For the 601-bit examples even the factors in the p-1
    # certificate have their own certificates, descending to 2.
    if n==2:
        return 1
    assert n>2
    parts=fk.factorize(n-1)
    assert prod(q**e for q,e in parts.items())==n-1
    for q,e in parts.items():
        assert 1<q<n and e>0
        certify_factor(q)
    for w in range(2,min(n,1001)):
        if pow(w,n-1,n)==1 and all(pow(w,(n-1)//q,n)!=1 for q in parts):
            return w
    raise ValueError(("no order n-1 witness",n))


def nextprime(n):
    n+=int(n%2==0)
    while not fk.is_prime(n):
        n+=2
    assert n<10**23
    return n


def make_prime(d,U,k):
    X=1<<600
    b=(600-(2*d*U).bit_length())//k
    fixed=[nextprime((1<<b)+10007*i) for i in range(1,k)]
    B=2*d*U*prod(fixed)
    parts=fk.factorize(2*d*U)
    assert prod(q**e for q,e in parts.items())==2*d*U
    factors=set(parts)|set(fixed)
    tests=0
    y=X//B+1
    while y*B<2*X:
        r=nextprime(y)
        y=r+2
        tests+=1
        assert r>max(fixed)
        p=1+B*r
        if any(p%q==0 for q in small_primes) or not fk.is_prime(p):
            continue
        # For a 601-bit candidate Miller-Rabin is only a filter.
        # A unit of certified order p-1 proves primality.
        for root in range(2,100):
            if pow(root,p-1,p)==1 and all(pow(root,(p-1)//q,p)!=1 for q in factors|{r}):
                assert X<p<=2*X and p-1==2*d*U*prod(fixed)*r
                for q in factors|{r}:
                    certify_factor(q)
                return p,root,fixed+[r],tests
    raise ValueError("candidate interval empty")


def orders(p,factors):
    def order(x):
        n=p-1
        for q in sorted(factors):
            while n%q==0 and pow(x,n//q,p)==1:
                n//=q
        assert pow(x,n,p)==1 and all(n%q or pow(x,n//q,p)!=1 for q in factors)
        return n
    h,g=order(9),order(25)
    D=lcm(h,g)
    assert (p-1)%(2*D)==0
    return min(h,g)**100>p**51 and D**300>p**203


def real_panels():
    X=1<<600
    for d,U in [(1,1),(3,15),(5,847),(15,3465)]:
        W=2*d*U
        assert 4*d<=64 and prod(fk.factorize(U))<=2**12 and U<=2**24
        counts=Counter()
        for k in (10,11,12,13):
            p,root,ps,trials=make_prime(d,U,k)
            w=ps[-1]
            assert len(set(ps))==k and all(64<q<2**73 for q in ps)
            assert all(fk.is_prime(q) for q in ps) and p==1+W*prod(ps) and p%4==3
            assert max(max(q**j for q,j in fk.factorize(W).items()),w)<2**180
            counts["orders"]+=orders(p,set(fk.factorize(W))|set(ps))
            counts["trials"]+=trials
            if k==10:
                print("sample p, root",p,root)
            T=prod(ps[:-1])
            divisors=[1]
            for q in ps[:-1]:
                divisors.extend([y*q for y in divisors])
            assert len(divisors)==2**(k-1)==len(set(divisors))
            for y in divisors:
                for m in divs(W):
                    for e in (1,w):
                        a=y*m*e
                        counts["divisors"]+=1
                        for t in (300,400):
                            if 1<<(t-6)<=a<=1<<(t+12):
                                # t=300 represents 1/2, t=400 represents 2/3.
                                u=a if e==1 else (p-1)//a
                                z=y if e==1 else T//y
                                c=t if e==1 else 600-t
                                assert u%z==0 and W%(u//z)==0
                                assert z*U>=1<<(c-18) and z<=1<<(c+12)
                                assert z>=1<<150 and T%z==0
                                counts[("direct" if e==1 else "complement")+str(t)]+=1
        print("d, U, totals",d,U,dict(counts),flush=True)


if __name__=="__main__":
    constants()
    finite_mark()
    small_primes=fk.primes_upto(600)
    real_panels()
