#!/usr/bin/env python3
"""Here: python3 -I -B -S code/slice_discriminant.py"""
from fractions import Fraction as Q
from math import prod
from itertools import combinations, product
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log, G, lift
c=Counter()

def conj(z):return z[0],-z[1]
def sq(z):return z[0]**2+z[1]**2
def sub(z,w):return z[0]-w[0],z[1]-w[1]
def scale(a,z):return a*z[0],a*z[1]
def mul(z,w):return z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0]
one=Q(1),Q(0)

def disks():
    pts=[(Q(x,5),Q(y,5)) for x,y in ((0,0),(1,-2),(3,4),(-3,4),
        (5,0),(-5,0),(9,3),(0,11),(-7,1),(1,-1),(12,16))]
    for z,w in product(pts,repeat=2):
        a=max(1,sq(z));b=max(1,sq(w))
        u,v=scale(1/Q(a),z),scale(1/Q(b),w)
        assert sq(sub(z,w))<=a*b*sq(sub(one,mul(u,conj(v))))
        c['distances']+=1
        if sq(z)<=1 and sq(w)<=1:
            assert sq(sub(z,w))<=sq(sub(one,mul(z,conj(w))))
            for t in (Q(1,2),Q(11,15),Q(999,1000)):
                t1=mul(z,conj(w))
                assert t*sq(sub(one,t1))<=sq(sub(one,scale(t,t1)))
                c['radial']+=1
    for n in range(1,7):
        for h,zs in enumerate(combinations(pts,n)):
            if h%7:continue
            r=1-Q(1,2*n)
            bs=[scale(1/Q(max(1,sq(z))),z) for z in zs]
            t=prod(max(1,sq(z)) for z in zs)
            D=Q(prod(sq(sub(z,w)) for z,w in combinations(zs,2)),t**(n-1))
            psq=prod(sq(sub(one,scale(r,mul(z,conj(w))))) for z,w in product(bs,repeat=2))
            assert psq>=((1-r)**n*r**(n*(n-1)//2)*D)**2
            E=log(2*n)*n+n-log(D)
            # finite truncation of the energy series, checked against its full value
            u=[one]*n;s=b=Q(0)
            for j in range(1,21):
                u=list(map(mul,u,bs))
                U=tuple(map(sum,zip(*u)))
                s+=r**j*sq(U)/j;b+=r**j*U[0]/j
                assert b*b<=s*sum(r**k/k for k in range(1,j+1))
            # tiny differences need absolute, not relative, rounding
            if n>1 or s:
                v=-log(psq)/2
                assert v.h<=E.l and (lift(s)-v).h<10**6
            c['energies']+=1
            c['circle roots']+=int(any(sq(z)==1 for z in zs))

def products():
    # Y^b-u X^a factors. Distinct a/b => pairwise coprime.
    shapes=[(1,1),(2,3),(5,1),(1,4),(7,2),(3,5),(2,7),(4,1),(7,6)]
    for i in range(1,len(shapes)+1):
        for mode in range(5):
            P={(0,0):1};M=1
            for k,(a,b) in enumerate(shapes[:i]):
                u=(1 if mode<2 else (k+mode)%4+1)*(-1)**(k*mode+mode//3)
                Z=Counter()
                for (x,y),v in P.items():
                    Z[x,y+b]+=v;Z[x+a,y]-=u*v
                P={k:v for k,v in Z.items() if v}; M*=abs(u)
            d=max(sum(k) for k in P)
            J=log(2*d);T=log(M)+J+1
            s=log(Q(sum(map(abs,P.values())),M))
            assert s*s*s<729*d*d*T*J
            for xy in (0,1):
                Z=Counter()
                for k,v in P.items():Z[k[xy]]+=v
                # integral specialization could lose its constant or acquire multiple roots
                a=log(Q(sum(map(abs,Z.values())),M))
                assert a<2*(d*T*J).root()+d*log(2)
                c['axes']+=1
            c['tables']+=1

def bounds():
    for d,u in product((1,2,5,10,20,100,10**3,10**4,10**8,10**20,10**40),
                       (0,1,5,10,10**4,10**10)):
        J=log(2*d);T=1+u+J
        assert (2*d*T*J).root()+Q(1,2)<2*(d*T*J).root()
        assert J*J<d*d*T
        if 8*T*J<d:
            assert 2+(lift(8)).root()+2<7
            c['Poisson']+=1
        else:
            assert 8*T*J>d
            assert (2*log(2))*(2*log(2))*(2*log(2))<729*T*J/d
        c['constants']+=1
if __name__=='__main__':
    disks();products();bounds();print(dict(c))
