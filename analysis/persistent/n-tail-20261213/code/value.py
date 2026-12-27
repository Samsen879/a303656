#!/usr/bin/env python3
"""Here: python3 -I -B code/value.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from native_height import cyclo,divisors,fac,heights


def sat(N,m):
    assert N>0
    while (d:=gcd(N,m))>1:N//=d
    return N


def actual(D):
    N=gcd(9**D-1,25**D-1)
    for q in fac(D):
        N=sat(N,gcd(9**(D//q)-1,25**(D//q)-1))
    return sat(N,120)


def directions(d):
    # Canonical unit orbits in (Z/d)^2.
    units=[i for i in range(d) if gcd(i,d)==1]
    seen=set()
    for u,v in product(range(d),repeat=2):
        if gcd(u,v,d)>1 or (u,v) in seen:continue
        rows={(u*i%d,v*i%d) for i in units}
        assert not seen.intersection(rows) and len(rows)==len(units)
        seen.update(rows)
        yield u,v
    assert len(seen)==sum(gcd(u,v,d)==1 for u,v in product(range(d),repeat=2))


def lift(u,v,d):
    if not v:v=d
    while gcd(u,v)!=1:u+=d
    a=pow(u,-1,v) if v>1 else 0
    if 2*a>v:a-=v
    b=(1-a*u)//v
    assert a*u+b*v==1
    return u,v,a,b


def reduced(u,v,d):
    u,v,a,b=lift(u,v,d)
    x,y=(v,-u),(d*a,d*b)
    def dot(p,q):return p[0]*q[0]+p[1]*q[1]
    while True:
        if dot(x,x)>dot(y,y):x,y=y,x
        n=dot(x,x)
        if 2*abs(dot(x,y))<=n:break
        q=(2*dot(x,y)+n)//(2*n)
        y=(y[0]-q*x[0],y[1]-q*x[1])
    assert abs(x[0]*y[1]-x[1]*y[0])==d
    assert (x[0]*u+x[1]*v)%d==(y[0]*u+y[1]*v)%d==0
    assert 3*dot(x,x)*dot(y,y)<=4*d*d
    return x,y


def rel(x,y,v):
    a,b=v
    return x**max(a,0)*y**max(b,0)-x**max(-a,0)*y**max(-b,0)


def angular(x,y,u,v,d):
    U,V,a,b=lift(u,v,d)
    T=F(x)**a*F(y)**b
    Z=F(x)**V*F(y)**(-U)
    assert T**U*Z**b==x and T**V*Z**(-a)==y
    def cp(z):
        f={1:z-1}
        for r in divisors(d)[1:]:
            f[r]=(z**r-1)/prod(f[e] for e in divisors(r) if e<r)
        return f[d]
    return sat(gcd(cp(T).numerator,(Z-1).numerator),120*d)


def section(x,y,D,d,u,v):
    m=D//d
    r,s=reduced(u,v,d)
    N=sat(gcd(rel(x**m,y**m,r),rel(x**m,y**m,s)),120)
    for q in fac(D):
        t=D//q
        N=sat(N,gcd(pow(9,t,N)-1,pow(25,t,N)-1,N))
    return N


def main():
    hits=Counter()
    for D in range(3,68,2):
        J=actual(D)
        tab=heights(J,D,5)
        full={}
        for h,g in product(divisors(D),repeat=2):
            if lcm(h,g)!=D:continue
            for s,t in product((-1,1),repeat=2):
                key=h,g,s,t
                A,B=cyclo(h,3*s),cyclo(g,5*t)
                f=gcd(A,B)
                a=pow(A//f,-1,abs(B//f)) if abs(B)>f else 0
                b=(f-a*A)//B
                m=1+(h+g)%3
                assert (a*A+b*B)**m==f**m
                W=sat(f,120*D)
                hits['grids']+=1
                hits['imprimitive']+=W!=f
                assert W==tab.get(key,(1,0))[0]
                full[key]=W
        bygrid={key:1 for key in full}
        for d in divisors(D):
            check=1
            for u,v in directions(d):
                for s,t in product((-1,1),repeat=2):
                    W=section(3*s,5*t,D,d,u,v)
                    hits['sections']+=1
                    assert gcd(check,W)==1
                    check*=W
                    if d==D:
                        h,g=D//gcd(D,u),D//gcd(D,v)
                        assert W==angular(3*s,5*t,u,v,D)
                        hits['orbits']+=1
                        if W>1:hits['hits']+=1
                        bygrid[h,g,s,t]*=W
            assert check==J
        assert full==bygrid
    print('odd D=3..67, Y=5',dict(hits))

if __name__=='__main__':
    assert __debug__
    main()
