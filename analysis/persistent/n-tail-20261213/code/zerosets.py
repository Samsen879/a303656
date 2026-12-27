#!/usr/bin/env python3
"""Replay from here: python3 -I -B -S code/zerosets.py"""
from collections import Counter
from itertools import product
from fractions import Fraction as F
from math import gcd,lcm,isqrt
from pathlib import Path
from resource import RLIMIT_AS,setrlimit
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors,fac

def period(p,t):
    # Euler phi gives an upper bound divisible by the exact order.
    if t==1:return 1
    x=t
    for d in fac(t):x=x//d*(d-1)
    assert pow(p,x,t)==1
    for d in fac(x):
        while x%d==0 and pow(p,x//d,t)==1:x//=d
    return x

def direct_frob(p,m,u,v,h,g,b,c):
    # On triples of roots, residues are labels mod m,u,v.
    # 9=g0^b,25=g0^c in the prime field. Frob on an u-th root
    # is the affine permutation i -> p*i+b (mod u).
    assert (p-1)//gcd(p-1,b)==h and (p-1)//gcd(p-1,c)==g
    f=period(p,lcm(m,h*u,g*v))
    ans=set()
    for _,i,j in product((0,),range(u),range(v)):
        a,x,y=1%m,i,j
        for z in range(1,f+1):
            a,x,y=p*a%m,(p*x+b)%u,(p*y+c)%v
            if (a,x,y)==(1%m,i,j):break
        assert (a,x,y)==(1%m,i,j)
        ans.add(z)
    assert ans=={f}
    return f

def small():
    count=cycles=changes=0
    for p in fk.inert_primes(7,199):
        g0=next(i for i in range(2,p) if all(pow(i,(p-1)//q,p)!=1 for q in fac(p-1)))
        logs={pow(g0,j,p):j for j in range(p-1)}
        h,g=fk.periods(p)
        b,c=logs[9%p],logs[25%p]
        for m in (1,2,3,4,5,6,8,9,10,12,15,18,21,35):
            if m%p==0:continue
            for u,v in product(divisors(m),repeat=2):
                f=direct_frob(p,m,u,v,h,g,b,c)
                for k in sorted(set(fac((p-1)//2))):
                    t=1
                    while (p-1)%(t*k)==0:t*=k
                    h0=h//gcd(h,t);g1=g//gcd(g,t)
                    w=direct_frob(p,m,u,v,h0,g1,t*b,t*c)
                    assert f%w==0 and (f==w or m%k==0)
                    assert (w==1)==((p-1)%m==0 and (p-1)%(u*h0)==0 and (p-1)%(v*g1)==0)
                    changes+=w<f
                    count+=1
                    cycles+=u*v
    print("direct local tests",count,cycles,changes)

def test_large():
    ms=[]
    hits=Counter()
    tries=changed=preserved=0
    for k in (4,5,6,7):
        D=5*3**k
        ct=0
        for m in range(10021,10**6,30):
            if m in ms or not fk.is_prime(m):continue
            p=1+2*m*D
            if not fk.is_inert(p):continue
            h,g=fk.periods(p)
            if h!=m*D or g not in (m*D,m*D//5):continue
            assert all(m%d for d in range(2,isqrt(m)+1))
            assert h*h>p and all(pow(x,H,p)==1 and all(gcd(pow(x,H//l,p)-1,p)==1
                   for l in fac(H)) for x,H in ((9,h),(25,g)))
            ms.append(m)
            e=m*pow(m,-1,2*D)
            assert e%m==0 and e%(2*D)==1
            A,B=pow(9,e,p),pow(25,e,p)
            assert pow(A,D,p)==pow(B,D,p)==1
            for a,b in product(range(-3,4),repeat=2):
                if not (a or b):continue
                x=pow(9,a,p)*pow(25,b,p)%p
                y=pow(A,a,p)*pow(B,b,p)%p
                h1=1 if x==1 else fk.order(x,p)
                h2=1 if y==1 else fk.order(y,p)
                assert h2==h1//gcd(e,h1)
                for t in [1,3,5,15,2*D,m,2*m,6*m,10*m,2*m*D]:
                    f=period(p,t*h1);w=period(p,t*h2)
                    assert w and f%w==0
                    tries+=1
                    if w!=f:
                        assert t%m==0
                        changed+=1
                        if w==1:hits[(a,b,t)]+=1
                    if t%m:
                        assert pow(x,(p-1)//gcd(t,p-1),p)==pow(y,(p-1)//gcd(t,p-1),p)
                        preserved+=1
            ct+=1
            if ct==10:break
        assert ct==10
    assert len(ms)==len(set(ms))==40 and max(hits.values())==1
    print("mixed bases",tries,changed,preserved,len(hits))
    for k in (100,10000,100000):
        assert k**36//4>=k**35+5*k and 4*k+10<k**35
        assert 3**(2*k)>5**k*2
        assert 10*k+7<k**36//4
    # Rational check of a geometric majorant for the normalised local logarithm.
    for p in [2**20,2**40]:
        x=F(1,isqrt(isqrt(p)))
        assert 2*x/(1-x)<=4*x
    print("Euler error endpoints OK")

if __name__=='__main__':
    assert __debug__
    setrlimit(RLIMIT_AS,(128<<20,128<<20))
    small()
    test_large()
