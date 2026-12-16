#!/usr/bin/env python3
"""Here: python3 -I -B -S code/unit_determinant.py"""
from fractions import Fraction as F
from math import gcd,lcm,isqrt,prod
from collections import Counter
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk
from rms_window import log
def absq(x,q):
    if not x:return F(0)
    if not q:return abs(x)
    a,b=x.numerator,x.denominator
    t=0
    while a%q==0:a//=q;t-=1
    while b%q==0:b//=q;t+=1
    return F(q)**t
def height(x):return max(x.numerator,x.denominator)
def elt(w):return F(9)**w[0]*F(25)**w[1]
def norm(w):return sum(a*a for a in w)
def clean(a):return int(prod(absq(a-1,q) for q in (0,3,5)))
def det(w,v):return w[0]*v[1]-w[1]*v[0]
def gauss(w,v):
    while True:
        if norm(v)<norm(w):w,v=v,w
        h=sum(a*b for a,b in zip(w,v))
        if 2*abs(h)<=norm(w):return w,v
        q=(2*h+norm(w))//(2*norm(w))
        v=tuple(b-q*a for a,b in zip(w,v))
def basis(p):
    h,g=fk.periods(p)
    d=lcm(h,g);e=d//h
    a=pow(25,-e,p)
    t=next(i for i in range(h) if pow(9,i,p)==a)
    w,v=gauss((h,0),(t,e))
    assert abs(det(w,v))==d and norm(w)<=2*d and norm(w)*norm(v)<=4*d*d
    L=isqrt(norm(w)-1)
    if p<=137:
        for i,j in product(range(-L,L+1),repeat=2):
            if 0<i*i+j*j<norm(w):assert pow(9,i,p)*pow(25,j,p)%p!=1
    return w,v
def verify(w,v,r,s,P,st):
    a,b=elt(w),elt(v)
    M=gcd(clean(a),clean(b));C=clean(b)//M
    if P:assert M%P==0
    V=max(map(abs,v))
    N=r+(r+1)*s
    first=[C*a**i*(a-1)/(b-1) for i in range(r)]
    last={(j,l):C*a**j*b**(-l) for j in range(r+1) for l in range(1,s+1)}
    for x in first+list(last.values()):
        z=x.denominator
        for q in (3,5):
            while z%q==0:z//=q
        assert z==1
    total=F(1)
    for q in (0,3,5):
        A=absq(a,q);B=absq(b,q)
        st['expanding '+str(q)]+=B>1
        g=F(height(b),M) if not q else 1
        for i,x in enumerate(first):
            if B>1:
                x-=sum(last[i+1,l]-last[i,l] for l in range(1,s+1))
                assert x==first[i]/b**s
            bound=A**i*max(A,1)/F(max(B,1))**(s+1)*g*(5*V if q else 1)
            assert absq(x,q)<=bound
            total*=bound
        for (j,l),x in last.items():
            bound=A**j/B**l*g
            assert absq(x,q)<=bound
            total*=bound
    assert total==F(height(a)**r*height(b)**s*(5*V)**(2*r),M**N)
    st['tuples']+=1
    st['overlap']+=bool(P and M>P)
    st['axis']+=0 in w+v

def bounds():
    # K>=1/144. Use R<=60000K; Euclidean scales U<=3 sqrt X.
    assert F(100,6)+1 <= F(106,6)
    assert 112*112*4<=60000
    assert 144+2000*106*4<=10**6
    assert F(12,100)+F(2,100)+F(9,100)+F(1,10)<1
    assert log(60000)+log(10**6)<10*log(100*10**6)
    assert 3+log(1700)+log(10**6)<3*log(10**6)
    assert 1+(2*6*3)<40
    assert 8*10**24*(144*60000*34000+1944*60000**2*6)<10**39
if __name__=='__main__':
    assert __debug__
    st=Counter()
    for p in fk.inert_primes(5,1100):
        w,v=basis(p)
        for r,s in ((1,1),(1,2),(2,1),(2,3)):
            verify(w,v,r,s,p,st);verify(tuple(-x for x in v),w,r,s,p,st)
    for a,b in product(range(-10,11),repeat=2):
        if a*b:verify((a,0),(0,b),2,2,None,st)
    print(st)
    bounds()
