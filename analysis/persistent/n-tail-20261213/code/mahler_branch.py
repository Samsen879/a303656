#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/mahler_branch.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, prod
from pathlib import Path
import sympy as sp
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from rms_window import log, G

X,Y=sp.symbols("X Y")
c=Counter()


def vandermonde():
    for n in range(2,7):
        for r in combinations(range(-4,6),n):
            b=[1+(abs(x)%3) for x in r]
            if len(set(F(x,y) for x,y in zip(r,b)))<n: continue
            P=sp.Poly(prod(y*Y-x for x,y in zip(r,b)),Y)
            v=sp.discriminant(P,Y)
            M=prod(max(abs(x),y) for x,y in zip(r,b))
            w=prod((r[i]*b[j]-r[j]*b[i])**2 for i in range(n) for j in range(i))
            assert v==w and abs(v)<=n**n*M**(2*n-2)
            c["one variable"]+=1


def norm(P):
    return sum(abs(x) for x in P.all_coeffs())


def order(P,x):
    Q=sp.Poly(P.as_expr().subs(X,X+x),X)
    return min(i for i, in Q.monoms())


def resultant():
    for L in (1,2,3,5):
        a,b=9**L,25**L
        U,V=X-a,Y-b
        for t in (2,3,4):
            for Z in (U**(t+1)+V**t,U**t+U*V**(t-1)+V**t,
                      U*V**(t+1)+V**t+U**t,U**2*V**(t+1)+V**t+U**t):
                n=sp.degree(Z,Y)
                D=sp.Poly(sp.discriminant(Z,Y),X)
                E=sp.Poly(sp.resultant(Z,sp.diff(Z,Y),Y),X)
                f=sp.Poly(Z,Y).LC()
                assert E and E.as_expr().expand()==((-1)**(n*(n-1)//2)*f*D.as_expr()).expand()
                assert order(E,a)>=t*(t-1)
                assert a**(t*(t-1))<=norm(E)
                c["single curve"]+=1
                c["degree drop"]+=int(f.subs(X,a)==0)
        V1=(V,V+U,U*V+U+V,V**2+U,U*V**2+V+U,U+V**3)
        for Z,T in combinations(V1,2):
            E=sp.Poly(sp.resultant(Z,T,Y),X)
            D=sp.Poly(sp.discriminant(Z*T,Y),X)
            D1=sp.Poly(sp.discriminant(Z,Y),X)
            D2=sp.Poly(sp.discriminant(T,Y),X)
            assert E and D and D==D1*D2*E**2
            assert order(D,a)>=2 and norm(D)>=a**2
            c["pair"]+=1


def constants():
    assert 140**3>=4*6*10**5 and 2240**3<10**11
    assert 4**5<=11**3
    assert (10**55*5)**17*(10**11)**48<(10**88)**17
    for v,r,h,t in product((1,3,10**4,10**15),(1,2,7,2500,10**5,10**30,10**90),
                            (1,10,10**12,10**50),(1,2,20,10**30)):
        assert 4*t*r+1>=t
        assert log(4*t*r)<t*log(8*r)
        T=h+log(8*r)
        assert log(8*r)<2*T
        assert 2*4*r*(log(8*r)+8*h)<100*r*T
        assert 8*r*(log(8*r)+16*h)<200*r*T
        c["factor constants"]+=1
        if t!=1 or r<=10**12*v**3*h:continue
        # e=r, T=h here.  Round (e^2 T)^(1/3) upwards.
        x=r*r*h
        lo,hi=0,1<<((x.bit_length()+2)//3)
        while hi-lo>1:
            m=(lo+hi)//2
            if m**3<x:lo=m
            else:hi=m
        p=hi
        assert 140*p<r
        W=1+log(F(r,h))
        for m in (1,2,p,140*p):
            J=440*h+m*(3+log(F(3*r,m)))
            assert J<1000*p*W
            L=10**15*v**3*r*p*W
            assert 10**5*v**3*m*J<L
            d=r+16*v*m
            assert d<2300*v*r
            assert d*(log(d)+2*(4*h+200*v*v*J))<L
            c["second curve checks"]+=1


if __name__=="__main__":
    vandermonde()
    resultant()
    constants()
    print(c)
