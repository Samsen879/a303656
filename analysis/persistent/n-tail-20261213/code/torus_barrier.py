#!/usr/bin/env python3
"""Here: timeout 600 python3 -I -B code/torus_barrier.py > .work/barrier.txt"""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path
from resource import getrusage,RUSAGE_SELF,RLIMIT_AS,setrlimit
import sys
from time import monotonic
sys.path.insert(0,str(Path(__file__).resolve().parent))
from resolution import prime_interval,full
from energy import fk,fac,divisors,Cell,fee
from functools import cache


@cache
def phi(t):
    return prod((q-1)*q**(a-1) for q,a in fac(t).items())


def slope(N,q,p):
    x,y=pow(9,q,p),pow(25,q,p)
    s=0
    for l,e in fac(N).items():
        d=1
        y1=y
        m=0
        t=pow(x,N//l,p)
        roots={pow(t,j,p):j for j in range(l)}
        assert len(roots)==l
        inv=pow(x,-1,p)
        for _ in range(e):
            c=roots[pow(y1,N//(d*l),p)]
            m+=c*d
            y1=y1*pow(inv,c,p)%p
            inv=pow(inv,l,p)
            d*=l
        s+=(N//d)*pow(N//d,-1,d)*m
    s%=N
    assert gcd(s,N)==1
    assert pow(x,s,p)==y and pow(-3,s*q,p)==pow(5,q,p)
    assert pow(-3,q*N,p)==pow(5,q*N,p)==1
    return s


def long(N,s,T):
    if N<T:return False
    a=0
    for b in range(1,T):
        a+=s
        if a>=N:a-=N
        if a<T or a>N-T:return False
    return True


def verify_long(N,s,T):
    # Independent test by Euclid, including boundary values.
    # Each state gives a vector (a,b) with a = b*s mod N.
    r,t=N,s
    a,b=0,1
    while abs(b)<T:
        if t<T:return False
        k=r//t
        r,t=t,r-k*t
        a,b=b,a-k*b
    return True


def short_sample():
    for N in [15,25,81,105,675,1215]:
        for s in range(1,N):
            if gcd(s,N)!=1:continue
            for T in (2,3,5,8,12):
                ok=not any((a+b*s)%N==0 for a in range(1-T,T) for b in range(T) if a or b)
                assert ok==long(N,s,T)==verify_long(N,s,T)
    print("short relation guards PASS")


def build(N,lo,hi,want):
    ps=[]
    seen=set()
    tested=dups=short=0
    for first in range(lo+1,hi+1,1000000):
        for q in prime_interval(first,min(hi,first+999999)):
            M=N*q
            p=2*M+1
            if p%7==0 or p%11==0 or p%13==0:continue
            if not full(p,M,9,q) or not full(p,M,25,q):continue
            assert 10**15<p<3**37 and p%4==3 and M>isqrt(p)
            tested+=1
            s=slope(N,q,p)
            if s in seen:
                dups+=1
                continue
            if not long(N,s,1200):
                short+=1
                continue
            assert verify_long(N,s,1200)
            seen.add(s)
            ps.append((p,q,s))
            if len(ps)>=want:break
        if len(ps)>=want:break
    assert len(ps)==want==len(seen)
    digest=sha256("".join(f"{p},{q},{s}\n" for p,q,s in ps).encode("ascii")).hexdigest()
    print("D",N,"count",want,"tested,duplicates,short",tested,dups,short)
    print("first",*ps[0],"last",*ps[-1])
    print("sha256",digest)
    first_bound=F(0)
    for e in divisors(N):
        d=N//e
        c=Counter(s%d for p,q,s in ps)
        u=max(c.values())
        # Every binomial has one fixed constant of order e.
        bound=F(74*u,phi(e)*max(1,(1200+e-1)//e))
        print("e",e,"d",d,"max",u,"phi",phi(e))
        assert bound<=1,(N,e,u,bound)
        first_bound=max(first_bound,bound)
    cost=F(want**2,N*min(l**e for l,e in fac(N).items()))
    assert cost>1
    w=Cell(N,N)
    print("binomial ratio upper",first_bound,"cost lower",cost,"schedule C sole",want**2*fee(w,w))
    for p,q,s in ps[::10000]:
        # Avoid trial division to sqrt(p) in the reference if factorizations
        # of p-1 are not already supplied. Here p-1 = 2*N*q is easy.
        assert fk.periods(p)==(N*q,N*q)
    return ps


def main():
    start=monotonic()
    short_sample()
    N1=5*3**17
    N2=3*5**12
    a=build(N1,100000000,160000000,60000)
    b=build(N2,160000000,260000000,50000)
    assert len(set(p for p,q,s in a+b))==len(a)+len(b)==len(set(q for p,q,s in a+b))
    assert N1!=N2
    z=2*37**2*(F(len(a),phi(N1))+F(len(b),phi(N2)))
    assert z<F(828,1000)
    assert 16*len(a)**2>45*N1
    # Actual joint orders have distinct top q; use N>=min(N1,N2) directly.
    true=F(16*len(a+b),9*min(N1,N2)*100000000**2)
    assert true<F(1,10**19)
    print("general factor square",z,"true cost upper",true)
    print("PASS")
    print("sec,peak KiB",monotonic()-start,getrusage(RUSAGE_SELF).ru_maxrss,file=sys.stderr)


if __name__=="__main__":
    assert __debug__
    setrlimit(RLIMIT_AS,(960<<20,960<<20))
    main()
