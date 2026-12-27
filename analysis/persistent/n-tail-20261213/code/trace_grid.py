#!/usr/bin/env python3
"""Here: python3 -I -B -S code/trace_grid.py"""
from collections import Counter
from itertools import product
from math import comb
from fractions import Fraction as F
from random import Random

def boxes():
    C=Counter()
    for g,r,b,D in ((2,1,5,1),(3,2,6,1),(3,2,5,2),(3,3,5,1)):
        hits=0
        for a in product(range(b),repeat=2*g):
            good=[[i for i in R if D<=a[i]<b-D] for R in (range(g),range(g,2*g))]
            if min(map(len,good))<r:continue
            S=good[0][:r]+good[1][:r]
            for lead in (0,1,D):
                assert all(0<=a[i]-lead<=a[i]-lead+D<b for i in S)
            hits+=1
        d=g-r+1
        B=sum(comb(g,i)*(2*D)**i*(b-2*D)**(g-i) for i in range(d))
        assert hits==B**2
        assert 1-F(hits,b**(2*g))<=2*comb(g,d)*F(2*D,b)**d
        C['pivots']+=hits
    return C

def test_params():
    N=0
    for j in range(9,10001):
        n=2*j-1;g=23*(j+1)//20
        assert F(g,j)<=F(23,18) and (g-j)*20>=3*j
        for beta in (F(203,100*j),min(F(251,1000),F(203,100*(j-1)))):
            r=1+beta-F(3,n)+F(2,100*j)
            tau=j*j*beta/n
            assert 0<j*(r-1)<=F(697,1000)
            assert r+F(1,100)<tau<=F(6,5)
            assert (2+beta+F(5,1000*j)-r)*n<2*(j+1)-F(28,1000)
            assert tau+beta<F(3,2)
            assert 2*F(1,5000)*g*g<=F(8,10000)*j*j
            N+=1
    return N

def trace(z,p):return (z+pow(z,-1,p))%p
def mob(Y,r,p):
    a,b,c,d=r
    return (a*Y+b)*pow(c*Y+d,-1,p)%p

def normalize(X,Y,p):
    x,h=X[:2];y=Y[0]
    def la(z):return -((z-y)*(h-x))*pow((z-x)*(h-y),-1,p)%p
    u=[-pow(la(i),-1,p)%p for i in X[1:]]
    v=[la(i) for i in Y[1:]]
    assert u[0]==1
    return u,v

def grid():
    rng=Random(9820);C=Counter()
    for p,f,a,k,N in ((31,15,2,2,400),(127,63,2,3,2000),(211,35,1,5,400),(1009,63,1,10,300)):
        H=(p-1)//a
        B=[i for i in range(1,p) if pow(i,f,p)==1]
        assert len(B)==f
        for T in range(1,4):
            h=lambda w:pow(T-w,H,p)==1
            E=sum(h(w) for w in B)
            A=[(z,w) for z in B for w in B if h(z*w) and h(w*pow(z,-1,p))]
            assert len(A)==E*E
            C['edges']+=len(A)
            ok=set(A)
            if k==2:
                cnt=sum(sum((z,w) in ok and (zz,w) in ok for w in B)**2 for z,zz in product(B,repeat=2))
                assert cnt*f**4>=E**8
                C['jensen']+=1
            for _ in range(N):
                z=rng.sample(B,k)
                tick=[w for w in B if all((x,w) in ok for x in z)]
                if len(tick)<k:continue
                w=rng.sample(tick,k)
                X=[trace(i,p) for i in z];Y=[trace(i*pow(T,-1,p)%p,p) for i in w]
                if len(set(X+Y))<2*k:continue
                assert all((T-z[i]*w[l])*(T-w[l]*pow(z[i],-1,p))%p==T*w[l]*(Y[l]-X[i])%p
                           for i,l in product(range(k),repeat=2))
                u,v=normalize(X,Y,p)
                for i,l in product(range(1,k),repeat=2):
                    q=(1+u[i-1]*v[l-1])%p
                    r=(Y[l]-X[i])*(Y[0]-X[0])*pow((Y[0]-X[i])*(Y[l]-X[0]),-1,p)%p
                    assert q==r and pow(q,H,p)==1
                    C['entries']+=1
                M=rng.sample(range(1,p),4)
                if M[0]*M[3]%p==M[1]*M[2]%p or any((M[2]*x+M[3])%p==0 for x in X+Y):continue
                assert (u,v)==normalize([mob(x,M,p) for x in X],[mob(y,M,p) for y in Y],p)
                C['mobius']+=1
                C['mobius index '+str(a)]+=1
    return C

def budget():
    # F=2^i.  ln(2F)<=i+1.  All three logarithmic slack ratios
    # in these tests are decreasing for larger i.
    count=0
    for i in range(3000000,3000100):
        assert 40*(i+1)**4<=2**133
        assert 133000+1451*(i+1)<=1500*i
        assert 3001*(i+1)<=3010*i
        assert 65536*1000<23*i
        assert 1500*16+3010+23*16<(1749-30)*16
        count+=1
    # 2^(.03) > 1.01.
    assert 101**100 < 8*100**100
    return count

def triples():
    p=31
    C=Counter()
    for t in (1,3,5):
        A={trace(t*i%p,p) for i in range(1,p) if pow(i,15,p)==1}
        z=0
        for a,b,c in product(range(p),repeat=3):
            # Normalize first nonzero of (c,d) to 1.
            for r in ((a,b,1,c),)+(((a,b,0,1),) if c==0 else ()):
                h,i,j,k=r
                if (h*k-i*j)%p==0:continue
                X=sum((j*x+k)%p!=0 and mob(x,r,p) in A for x in A)
                z+=X*(X-1)*(X-2)
                C['maps']+=1
        l=len(A)
        assert z==(l*(l-1)*(l-2))**2
        C['triples']+=z
    return C

if __name__=='__main__':
    print(boxes(),flush=True)
    print('parameters',test_params(),flush=True)
    print(grid(),flush=True)
    print(triples(),flush=True)
    print('budget',budget())
