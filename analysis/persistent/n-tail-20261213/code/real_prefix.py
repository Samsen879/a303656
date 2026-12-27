#!/usr/bin/env python3
"""Here: python3 -I -B -S code/real_prefix.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import prod,lcm,isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from batch import histories,model
from energy import Cell,fac,divisors,inflation,fk

def root(t,deg):
    if t in (0,1):return t
    a,b=0,1<<40
    while a+1<b:
        c=(a+b)//2
        if F(c,1<<40)**deg>=t:b=c
        else:a=c
    return F(b,1<<40)

def demo():
    stat=Counter()
    for P in ((7,19,163,487),(11,31,151,251,751),(43,71,211,491,1471),
               (23,67,331,727,3631),(23,67,331,463,727,2311),(79,131,547,911,2731),(223,2591)):
        cells=[Cell(*fk.periods(p)) for p in P]
        r=lcm(*(x.r for x in cells));V=model(r)
        tau={v:len(divisors(v)) for v in V}
        m1=sum(tau[v]*w for v,w in V.items())
        mu={(v,l):F(inflation(lcm(v,l)),lcm(v,l))/F(inflation(v),v) for v in V for l in V}
        for v in V:
            assert sum(mu[v,l] for l in V)<=tau[v]*m1
        hist=histories(r)
        for c in product((0,1),repeat=2):
            for mode in (0,1):
                terms=[]
                for p,x in zip(P,cells):
                    z=0 if mode==0 else (pow(3,c[0],p)+pow(5,c[1],p))%p
                    pts=fk.fibre(p,c,z);cnt=Counter((a%x.m,b%x.n) for a,b in pts)
                    D=lcm(x.h,x.g);L=D//x.r
                    s=1 if z==0 else D//max(x.h,x.g)
                    e=F(D*len(pts),x.h*x.g)
                    assert e<=s
                    terms.append((x,F(s,L),e/s,cnt,(x.h//x.m)*(x.g//x.n)))
                states=Counter()
                for (i,j),v in hist.items():
                    Z=sum(F(cnt[i%x.m,j%x.n],den) for x,_,__,cnt,den in terms)
                    states[Z]+=F(v,r**2)
                stat['states']+=len(states)
                for m in (1,2,3,4,6,9):
                    b=Counter()
                    for x,s,t,_,__ in terms:
                        fac1=root(t*t,2*m+1)
                        b[x.r]+=s*fac1
                    K=max(F(sum(a for l,a in b.items() if v%l==0),tau[v]) for v in V)
                    pref={1:F(1)}
                    for _ in range(m):
                        nxt=Counter()
                        for v,k in pref.items():
                            for l,a1 in b.items():
                                nxt[lcm(v,l)]+=a1*k
                        pref=nxt
                    # Both checks clear all square roots using outward 2^-80 intervals.
                    def sqrt_bounds(t):
                        n=isqrt((t.numerator<<160)//t.denominator)
                        if F(n,1<<80)**2==t:return (F(n,1<<80),)*2
                        return F(n,1<<80),F(n+1,1<<80)
                    lhs=sum(w*Z**m*sqrt_bounds(Z)[1] for Z,w in states.items())
                    low=high=0
                    for v,w in pref.items():
                        mult=F(w*inflation(v),v)
                        lower,upper=sqrt_bounds(sum(a1*mu[v,l] for l,a1 in b.items()))
                        low+=mult*lower;high+=mult*upper
                    rhs=K**m*sum(w*tau[v]**m*sqrt_bounds(tau[v]*m1*K)[0] for v,w in V.items())
                    if r==1:
                        assert len(states)==1 and next(iter(states))<=K and m1==1 and pref=={1:K**m}
                        stat["singleton"]+=1;stat["checks"]+=1;continue
                    assert lhs<=low and high<=rhs,(lhs-low,high-rhs,m,P,mode)
                    stat['checks']+=1
                    stat['strict']+=lhs<low and high<rhs
    print(stat)

if __name__=='__main__':demo()
