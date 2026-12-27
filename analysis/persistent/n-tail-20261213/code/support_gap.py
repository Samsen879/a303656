#!/usr/bin/env python3
"""Here: python3 -I -B -S code/support_gap.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd,comb
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log,G

c=Counter()


def sub(x,y):return x[0]-y[0],x[1]-y[1]


def det(x,y):return x[0]*y[1]-x[1]*y[0]


def frac(e):
    for k in range(1,2*e+1):
        for u in range(1,k+1):
            if gcd(k,u)>1:continue
            if 25**(2*e*u-1)<=9**(2*e*k)<=25**(2*e*u+1):return k,u
    raise AssertionError


def lattice(P,brute):
    e=max(sum(q) for q in P)
    k,u=frac(e)
    B=[sub(q,P[0]) for q in P[1:]]
    s=gcd(*(det(x,y) for x,y in combinations(B,2)))
    if not s:return
    assert s<=e*e
    # In a rank-two sublattice adjoining z changes the index to the gcd
    # of s and the determinants of all pairs with z.
    v=(k,-u)
    r=next(i for i in range(1,s+1) if all(i*det(v,x)%s==0 for x in B))
    W=[u*i+k*j for i,j in P]
    w=max(W)
    g=min(w-z for z in W if z<w)
    assert s==r*gcd(*(w-z for z in W))
    assert g*r%s==0
    for t in set(W):
        I=[i for (i,j),z in zip(P,W) if z==t]
        l=max(I)-min(I)
        assert l%(r*k)==0
        assert 2**(l//(r*k))<=2**(e//(r*k))
        c["layers"]+=1
    if brute:
        S=[(a,b) for a,b in product(range(s),repeat=2) if
                  all((a*i+b*j)%s==0 for i,j in B)]
        assert len(S)==s
        assert r==next(i for i in range(1,s+1) if
                      all((a*k-b*u)*i%s==0 for a,b in S))
        c["rotation tests"]+=1
    c["supports"]+=1
    if W.count(w)<=1:return
    c["multiple top"]+=1
    c["nontrivial r"]+=r>1
    c["wide gap"]+=g>1
    # Evaluate a top Laurent sum and each lower layer using exact rationals.
    p=min(q for q,z in zip(P,W) if z==w)
    for L in (1,5,9):
        a,b=9**L,25**L
        x=F(a**k,b**u)**r
        for (i,j),z in zip(P,W):
            v0=F(a**i*b**j,a**p[0]*b**p[1])
            if z==w:
                assert v0==x**((i-p[0])//(r*k))
            else:
                assert v0**(2*k)<=F(1,25**(L*(w-z)))
                c["lower ratios"]+=1


def geometry():
    S=[(i,j) for i in range(5) for j in range(5-i)]
    for P in combinations(S,4):lattice(P,True)
    for t in (1,2,3):
        for x in range(3*t+1):
            for y in range(3*t+1-x):
                if (x,y) in ((3*t,0),(0,2*t)):continue
                for q in [(),((0,0),),((t,t),)]:
                    P=list(dict.fromkeys(((3*t,0),(0,2*t),(x,y))+q))
                    lattice(P,False)


def bounds():
    assert log(2*52**3)+4+F(687,2)*(2+F(1900,2191))<1010
    assert F(8923,100)-66*F(102,100)==F(2191,100)
    assert 4*10**16*200**2<10**22
    assert 5*4**3*3**2*30000<10**8
    assert 6*300**2*11**2<10**8
    assert (3*13*10**7*2)**2*8 < (3*10**9)**2
    assert F(5,4)**6>3 and F(5,4)**(6*16-1)>2*3**16
    for n,k,r,H in product((1,2,11,10**6,10**25),(1,7,10**11),
                               (1,3,10**19),(1,12,10**22,10**170)):
        e=n*r*k
        Lg=1+log(e)
        B=200*(1+e.bit_length())
        U=10**4*n*B
        J=10**4*n*k*U
        I=10**4*H*U
        N=I*J
        T=N//U
        # Check at a sufficient integral D, tracking N>D as well.
        D=10**20*e*H*(1+e.bit_length())
        L=r*D
        assert 4*I<L and T<5*L*J
        assert n*n+H*n<=N//10**12
        assert 8*I*U*H*1000<N*L
        assert 1+log(2*r*10**61*e**3)<200*Lg
        assert 4*10**4*H*10**4*n*200*2<r*10**20*e*H
        assert F(n*T*B+16*U*I*n*k+4*U*J*H,N)<F(29,10000)
        c["sizes"]+=1
        c["N at least rD"]+=N>=L
    for b in (16,32,64,128,256):
        K=3**b
        for j in range(1,6*b+1):
            R=F(5,4)**(j-1)
            if R>=2*K:break
            l=R/100
            if R>=100:
                assert F(149,100)*R-3*l == F(146,100)*R
                assert F(5,4)*R+3*l == F(128,100)*R
                assert 2+F(128,100)*R < F(146,100)*R
                assert (3*K/l)**2*(11*R)**2 <= 11*10**6*K**2
                for mu in (F(1),F(3,2),F(34350,2191),F(16),F(10000)):
                    delta=mu/(1+mu)
                    beta=3*delta
                    assert (1+2*delta)-delta == 1+delta
                    assert 3*mu+1==(1+mu)*(1+2*delta)
                    assert beta-1>=F(1,2)
                    assert (1+beta/delta)*F(5,4)/(beta-1)<=10
                    c["cells"]+=1


def examples():
    for a in range(1,12):
        for b in range(1,9):
            P=[(a,0),(0,b),(0,0)]
            for L in (1,2,5):
                x,y=9**L,25**L
                A=x**a-1
                B=y**b-1
                z=gcd(A,B)
                val=[B//z,-A//z,(A-B)//z]
                assert sum(f*x**i*y**j for f,(i,j) in zip(val,P))==0
                e=max(a,b)
                k,u=frac(e)
                W=[u*i+k*j for i,j in P]
                for t in set(W):
                    # Check the row bound on these sparse examples via
                    # h0 >= logarithm of any vertex coefficient.
                    assert sum(abs(v) for v,w in zip(val,W) if w==t)<=max(map(abs,val))*2**(W.count(t)-1)*comb(max(W),t)
                c['true zeros']+=1


if __name__=="__main__":
    geometry()
    bounds()
    examples()
    print(c)
