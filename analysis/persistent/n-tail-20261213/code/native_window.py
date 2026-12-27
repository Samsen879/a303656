#!/usr/bin/env python3
"""Here: python3 -I -B -S code/native_window.py"""
from math import comb,gcd,lcm,prod
from itertools import product
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors,subset_products,fac
from rms_window import log,G
from power_relation import resultant,interp
from square_lift import order_at,mul,raised,val

@cache
def g(n):
    return gcd(9**n-1,25**n-1)

@cache
def q(n):
    s=prod(Q(g(n//u))**t for u,t in subset_products(n))
    assert s.denominator==1
    return s.numerator

def beta(j):
    return prod(1-Q(1,p*p) for p in fac(j))

def arithmetic():
    c=Counter()
    for L,T in ((2,1),(3,1),(7,2),(15,7),(31,4),(45,12),(63,4),(81,9),(105,18),(315,3)):
        s=0
        for r in range(1,18):
            for t in range(-r*min(2,T),r*min(2,T)+1):
                j=gcd(r,t);b=r//j;a=t//j
                m=b*L-a;n=j*m
                s=prod(Q(g(n//u))**w for u,w in subset_products(j))
                assert s.denominator==1
                assert s.numerator==prod(q(d) for d in divisors(n) if d//gcd(d,m)==j)
                assert not s.numerator%q(n)
                assert sum(Q(1,u*u) for u,w in subset_products(j))<=2
                assert G//2<=G*beta(j)<=G
                c['arithmetic']+=1
                if s>q(n):c['proper']+=1
        x=0
        for t in range(-T,T+1):
            x+=log(q(L-t))*log(q(L-t))/(log(25)*(L-t)*log(25)*(L-t))
        assert x<10
    print(c)

def images():
    c=Counter()
    # Primitive line A X+B Y+C=0 through (9^L,25^L) and translated lower point
    for L,v,r in product((3,5,7),(-1,0,1),range(1,6)):
        a,b=9**L,25**L
        u,w=Q(9)**v,Q(25)**v
        X,Y,Z=b-w,u-a,a*w-b*u
        m=lcm(X.denominator,Y.denominator,Z.denominator)
        A,B,C=(int(z*m) for z in (X,Y,Z))
        # norm polynomial in the power variables using two integer interpolations
        def norm(x,y):
            # product ((A*T+C)^r-(-B)^r*y) over T^r=x
            d=[comb(r,i)*C**(r-i)*A**i for i in range(r+1)]
            d[0]-=(-B)**r*y
            return resultant([-x]+[0]*(r-1)+[1],d)
        cols=[interp([norm(x,y) for y in range(r+1)]) for x in range(r+1)]
        P={(i,j):z for j in range(r+1) for i,z in enumerate(interp([row[j] for row in cols])) if z}
        assert max(map(sum,P))==r and not val(P,a**r,b**r)
        assert order_at(P,u**r,w**r)==1
        for k in (-2,2):
            assert val(P,-7,k)==norm(-7,k)
        c['push']+=1
    # Curve through a full b-grid with local order m
    for b,j,m,t in product(range(1,6),range(1,7),range(1,4),(-1,0,1)):
        r=b*j
        if gcd(b,t)!=1:continue
        P=raised({(b,0):1,(0,b):2,(0,0):-Q(9)**t-2*Q(25)**t},m)
        assert order_at(P,Q(9)**Q(t,b) if b==1 else 1, Q(25)**t if b==1 else 1)==(m if b==1 else 0)
        # exact phases for primitive strata
        z=sum(gcd(i,k,j)==1 for i,k in product(range(r),repeat=2))
        assert z==r*r*beta(j)
        assert sum((b*d)**2*beta(d) for d in divisors(j))==r*r
        c['strata']+=1
    print(c)

def proj(j):
    c=[0]*(j*j)
    for u,w in subset_products(j):
        e=j//u
        for i,k in product(range(u),repeat=2):
            c[(e*i)*j+e*k]+=w*e*e
    return c

def projector():
    c=Counter()
    for j in range(1,26):
        z=proj(j);nz=[(i//j,i%j,x) for i,x in enumerate(z) if x]
        assert z[0]==j*j*beta(j)
        for i,k in product(range(j),repeat=2):
            assert sum(a*z[((i-u)%j)*j+(k-v)%j] for u,v,a in nz)==j*j*z[i*j+k]
        c['idempotents']+=1
    for p in fk.inert_primes(5,12000):
        D=lcm(*fk.periods(p))
        if D>6000:continue
        for j in divisors(D):
            if j>30:continue
            T=D//j;z=proj(j)
            for R in (1,2,3):
                m=p**R
                x,y=pow(9,T*p**(R-1),m),pow(25,T*p**(R-1),m)
                assert pow(x,j,m)==1 and pow(y,j,m)==1
                assert (sum(a*x**(i//j)*y**(i%j) for i,a in enumerate(z) if a)-j*j)%m==0
                c['lifted']+=1
    print(c)

def scales():
    c=Counter()
    for a,b,h in product((1,2,3,5,7,10,100,10**4,10**50),(1,2,3,10),(0,1,2,100,10**20)):
        t=Q(1,a);u=500*a*b+Q(h,h+1)
        s=int((1-t/8)*u)
        assert s*(s+1)<=(1-t/5)*u*u
        assert s>=(1-t/7)*u
        assert (1-t/7)*(1-t/100)*(1+2*t/5)>1+t/7
        assert (1-t/500)**2*(1+t)>1
        assert (1+2*t/5)**2<=1+t
        c['scales']+=1
    print(c)

if __name__=='__main__':
    arithmetic()
    images()
    projector()
    scales()
