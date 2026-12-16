#!/usr/bin/env python3
"""Replay: python3 -I -B code/extension.py"""
from collections import Counter
from fractions import Fraction as F
from math import prod,lcm,gcd,comb,factorial
from pathlib import Path
from itertools import product
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from shifts import phi,fac,fk
from energy import divisors

def dist(d,t,L,M):
    w=F(1)
    for q,e in fac(d).items():
        l=fac(L).get(q,0)
        m=fac(gcd(d,t)).get(q,0)
        if m==e:w*=F(max(M[q]-max(e-l,0),0),M[q])
        elif not l<=m<l+M[q]:return F(0)
        else:w*=F(1,M[q]*phi(q**(e-m)))
    return w

def prob(g,r,L,M):
    if g%r:return F(0)
    ans=F(1,phi(r))
    for q,e in fac(g).items():
        u=fac(r).get(q,0)
        l=fac(L).get(q,0)
        if u: ans*=F(int(l<=e-u<l+M[q]),M[q])
        else:ans*=F(max(M[q]-max(e-l,0),0),M[q])
    return ans

def actual():
    cases=pos=exception=flats=0
    for p in fk.primes_upto(3000):
        if not fk.is_inert(p):continue
        h,g=fk.periods(p)
        D=lcm(h,g)
        if D>95:continue
        for j in range(5):
            ds=divisors(D)
            L1=ds[(p+7*j)%len(ds)];L2=ds[(2*p+j)%len(ds)]
            L=lcm(L1,L2)
            K=fac(D)
            M={q:1+(p+j+q)%4 for q in K}
            w={t:dist(D,t,L2,M) for t in range(D)}
            w={t:y for t,y in w.items() if y}
            assert sum(w.values())==1
            for a,b in ((1,0),(1,1),(3,2),(L1,L2),(1+(p+j)%L1,1+(p+j)%L2)):
                rs=pow(9,a,p)*pow(25,-b,p)%p
                r=fk.order(rs,p)
                assert r>=1 and D%r==0
                exception+=r==1
                y=prob(g,r,L2,M)
                assert y<=F(1,phi(r)*prod(M[q] for q in fac(r)))
                us=[u for u in range(D) if gcd(u,D)==1 and (u-1)%L==0]
                assert len(us)*phi(L)==phi(D)
                freq=Counter()
                for u in us:
                    success=F(0)
                    for t,z in w.items():
                        A,B=(a*u)%D,(b*u+t)%D
                        assert (A-a)%L1==(B-b)%L2==0
                        freq[A,B]+=z/len(us)
                        if pow(9,A,p)==pow(25,B,p):success+=z
                    assert success==y
                    flats+=1
                bound=gcd(a,D)*phi(L)*L2*prod(F(q**(M[q]+1),M[q]*(q-1)**2) for q in K)
                assert D*D*max(freq.values())<=bound
                pos+=y>0
                cases+=1
    assert exception>0
    print("real:",cases,"conditional on U:",flats,"positive:",pos,"r=1:",exception)

def compare():
    # Exact rational coordinates for the lower-corner simplex integral estimate.
    count=0
    for s in range(1,5):
        for zs in ((1,)*s,tuple(range(1,s+1)),tuple(1+F(3*j,4) for j in range(s))):
            for X in (2,5,9):
                for Y in (X,11,15):
                    raw=F(0)
                    step=prod(zs)
                    for idx in product(*(range(1,int(Y/z)+1) for z in zs)):
                        d=sum(i*z for i,z in zip(idx,zs))
                        if d<=Y:raw+=F(step,max(X,d))
                    if s==1:
                        # Sum the first 128 terms of log(y) at z=(y-1)/(y+1).
                        z=F(Y-X,Y+X)
                        lower=1+sum(2*z**(2*j+1)/(2*j+1) for j in range(128))
                        assert raw<=lower
                    else:
                        v=F(Y**(s-1)-F(X**(s-1),s),(s-1)*factorial(s-1))
                        assert raw<=v
                    count+=1
    for s in range(2,61):
        c=24*s*s+sum(F(comb(s,j)*(24*s)**j,(j-1)*factorial(j-1)) for j in range(2,s+1))
        assert c<2*75**s
        assert F(13,4)*c/512**s<F(7,50)
        assert 512**s>=24*(4+3*s+4)
    assert F(78,512)+F(10,162)<F(1,4)
    print("simplex",count,"constants s=2..60")

if __name__=="__main__":
    assert __debug__
    actual()
    compare()
