#!/usr/bin/env python3
"""Replay from here: python3 -I -B -S code/crossing.py"""
from decimal import Decimal as D,localcontext
from fractions import Fraction as F
from itertools import permutations,product
from math import factorial,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fac,divisors
from curve import curve,integ


def crossings():
    n=0
    for ps in [(3,5,7,11,13),(7,11,13,17,19,23)]:
        v={p:p%9+2 for p in ps}
        a={p:F(p+6,p*4) for p in ps}
        lam=sum(a.values())
        for stop in [4,10,20,24]:
            seq=F(0); comb=F(0)
            for k in range(1,len(ps)+1):
                for t in permutations(ps,k):
                    H=sum(v[p] for p in t)
                    if H-v[t[-1]]<stop<=H:seq+=prod(a[p]/lam for p in t)
                    n+=1
                for p in ps:
                    for r in divisors(prod(ps)//p):
                        if len(fac(r))!=k-1:continue
                        s=sum(v[m] for m in fac(r))
                        if s<stop<=s+v[p]:
                            comb+=factorial(k-1)*a[p]*prod(a[m] for m in fac(r))/lam**k
            assert seq==comb<=1
    print('stopped paths',n)


def orders():
    ps=(3,5,7,11,13)
    forms=prod(ps)
    # integer test weights, deliberately not a large-scale asymptotic example
    C={d:2+(d%31)+int(d**.5) for d in divisors(forms) if d!=1}
    n=0
    for order in permutations(ps):
        allcost=F(0);subtotal=F(0)
        for k,z in enumerate(order):
            p0=prod(order[:k])
            for r in divisors(p0):
                prob=F(1,r)*prod(F(p-1,p) for p in fac(p0//r))
                U=r*z;q=max(fac(U))
                mass=sum(C[z*d] for d in divisors(r))
                lower=sum(C[d] for d in divisors(U) if d%z==d%q==0)
                assert mass>=lower
                allcost+=prob*max(0,F(mass,z)-F(1,2))
                subtotal+=prob*max(0,F(lower,z)-F(1,2))
                assert prob>=F(z,U)*prod(F(p-1,p) for p in ps)
                n+=1
        assert allcost>=subtotal
    print('last digit masks',n)


def slopes():
    # P includes some histories on which a low axis is not a unit.
    ps=(3,5,7);q=11
    tot=0
    for R in divisors(prod(ps)):
        # pair at each prime meets the common slope iff both unit
        # and b/a matches, or both nonunits.
        z=F(0)
        for w in product(range(4),repeat=3):
            units=prod(p for p,u in zip(ps,w) if u==3)
            n=0
            for g in product(*(range(1,p) for p in ps)):
                happy=prod(p for p,m,t in zip(ps,g,w) if t==0 or (t==3 and m==1))
                if happy%R==0:n+=1
            h=F(n,prod(p-1 for p in ps))
            assert h>=F(int(units%R==0),R)
            z+=h
            tot+=1
        assert z>0
    a=0
    for n in range(1,3*q+1):
        used={x%(q-1)+1 for x in range(n)}
        actual=sum(any(j%q==(u*i)%q for u in used) for i,j in product(range(q),repeat=2))
        assert actual==1+(q-1)*min(n,q-1)
        a+=1
    b=0
    for q in [3,5,7,11]:
        for n in (1,2,3,4):
            W=sum(1+len(set(ss))*(q-1) for ss in product(range(1,q),repeat=n))
            assert F(W,(q-1)**n)==1+(q-1)**2*(1-F(q-2,q-1)**n)
            b+=(q-1)**n
    print('unit cases, cyclic and random unions',tot,a,b)


def scales():
    with localcontext() as c:
        c.prec=85
        for k in (2050,4096,8192):
            x=D(2)**k
            a,b,s,T,L,z,K,d=curve(x)
            W=x*x.sqrt()/a
            assert a*100000<x**D('0.2')
            assert D('0.99')<L*a/x<D('1.01')
            assert (T-100*x)/(L+a)>x/4
            assert d>2
            assert 0<(s-2*z)*x<1
            assert 2*integ(x,(s-2*z)*x)<5*a
            assert T-201*W>curve(x/2)[3]
            assert 100000*(a-1)-128*402**2-402*200/a-101*a>10000*a
            assert 21**2+1+(2*L).ln()<2*a
            print('a, x(s-2z), mass/cut',*(format(u,'.8f') for u in (a,x*(s-2*z),b*100/a)))
if __name__=='__main__':
    crossings();orders();slopes();scales()
