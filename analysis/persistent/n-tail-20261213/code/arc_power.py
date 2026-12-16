#!/usr/bin/env python3
"""Here: python3 -I -B -S code/arc_power.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm,gcd,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))

from jet_index import index,tri
from hankel_box import det

def coeffs(t,w):
    X=(1,1);Y=(1,)+w
    def mult(f,g):
        out=[F(0)]*t
        for i,x in enumerate(f):
            for j,y in enumerate(g[:t-i]):out[i+j]+=x*y
        return tuple(out)
    p={(0,0):(F(1),)+(F(0),)*(t-1)}
    for i,j in tri(t)[1:]:
        p[i,j]=mult(p[i-1,j],X) if i else mult(p[i,j-1],Y)
    return list(zip(*p.values()))

def height(A,c):
    arr=[];p=1
    for v in A:
        m=lcm(*(a.denominator for a in v))
        p*=m
        arr.append([int(m*a) for a in v])
    rk,d=index(arr)
    assert rk==len(arr)
    g=det([[sum(a*b for a,b in zip(v,w)) for w in arr] for v in arr])
    assert g%(d*d)==0 and d>=1 and p%d==0
    c['arch']+=1
    c['finite']+=int(d!=p)
    return g//(d*d),F(g,p*p),p//d

def check():
    c=Counter()
    for s in (4,7,10,14,18):
        for w in [(),(F(1),),(F(2),F(-3)),(F(1,3),F(2,5)),
                  (F(2,7),F(-7,3),F(15,2),F(1,16)),
                  tuple(F((-1)**i*i,i+1) for i in range(1,s))]:
            H,G,q=height(coeffs(s,w),c)
            for l in range(1,s//2+1):
                h,g,r=height(coeffs(l,w),c)
                # Sectional volume is sqrt(H). Finite-place part has
                # product q. Verify the claimed propagation separately.
                assert h**(s*s)<=H**(12*l*l)*3**(14*l*l*s*s)
                assert r**(s*s)<=q**(12*l*l)
                assert g**(s*s)<=G**(12*l*l)*3**(14*l*l*s*s)
                c['shortens']+=1
    print(c)

def divisibility():
    c=Counter()
    # Integer arcs with Y-1=w(X-1). J=(Y-1-w(X-1),(X-1)^s).
    for L,s,w in product(range(1,12),range(2,14),range(-3,7)):
        A=9**L-1;B=25**L-1
        d=gcd(A**s,B-w*A)
        for l in range(1,s+1):
            u=ceil(F(s,l))
            for z in (A**l,B-w*A+A**l,(B-w*A)*5-A**l):
                assert pow(z,u,d)==0
                c['powers']+=1
    print(c)

def bounds():
    for k in (1,2,5,25,200,10**4):
        for v in (F(1),F(10*k+3,9),F(10**8,k)):
            D=ceil(200*v);l=ceil(20*v*D)
            assert D<=201*v and l<=21*v*D
            assert l*100<=11*D*D and l>D
            assert 3*19*16*l*l<=10**6*D*D*v*v
    assert F(10**30 *201**3*192*14*2*10**6)<10**47
    assert 10**47*4<10**15*10**34
    print('bounds',18)

if __name__=='__main__':
    bounds()
    check()
    divisibility()
