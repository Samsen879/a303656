#!/usr/bin/env python3
"""Here: python3 -I -B -S code/small_filter.py"""
from collections import Counter
from itertools import product
from math import gcd,comb,lcm,factorial
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log
from hankel_box import det
from shift_space import near

def check_multi(C):
    # Sparse certificates for the jet constraints on small parameter values
    for R in range(1,7):
        M=lcm(*range(1,2*R**2+1))
        P={M*k:(-1)**k.bit_count() for k in range(2**R)}
        for d in range(1,2*R*R+1):
            for j in range(R):
                Z=Counter()
                for a,z in P.items():Z[a%d]+=z*comb(a,j)
                assert not any(Z.values());C['filters']+=1
        assert P[0]==1
    for t in range(1,4000):
        x=t;d=2;phi=x
        while d*d<=x:
            if x%d==0:
                phi-=phi//d
                while x%d==0:x//=d
            d+=1
        if x>1:phi-=phi//x
        assert 2*phi**2>=t;C['phi']+=1
    for p,y in [(3,25),(5,81)]:
        for L in range(1,30):
            for t in range(1,301):
                v=L*t;mod=p*p
                while v%p==0:v//=p;mod*=p
                assert pow(y,t*L,mod//p)==1 and pow(y,t*L,mod)!=1
                C['lte']+=1

def realgap(C):
    la,lb=log(9),log(25)
    for M in (2,10,10**6,10**12,10**30,10**100):
        l=log(2*M)
        S=(10000*l.h)//10**26+1
        T=10**10*S;N=S*T;G=10**6*S
        assert 10**20*l*l>95*N
        assert 4*T*l+60*S*G<F(N,100)
        assert F(N,100)+2*log(2)+log(N)<log(2)*(F(N,8)-F(1,4))
        assert log(G)<30*l
    # Small nonzero minors of the same bivariate family.
    for u,v in product(range(1,12),repeat=2):
        if gcd(u,v)!=1:continue
        assert u*la>v*lb or u*la<v*lb
        for S,T in [(2,2),(2,3),(3,2)]:
            pts=[(i,j) for i,j in product(range(4),repeat=2)]
            A=[[(comb(v*i+u*j,r)*(9**i*25**j)**k)
                for r,k in product(range(T),range(S))] for i,j in pts]
            rows=[]
            for a in A:
                W=rows+[a]
                if det([[sum(u*v for u,v in zip(s,t)) for s in W] for t in W]):rows=W
                if len(rows)==S*T:break
            assert len(rows)==S*T and det(rows)
            C["real_minor"]+=1
    for m in [1,2,3,10,47,150,1000,10000]:
        Q=64*m
        def delta(j):
            x=j*lb/la;t=(x.l+5*10**25)//10**26
            return (x-t if x>t else t-x),t
        # Repeated rational endpoints can be cached instead of computing a log quotient.
        u=lb/la
        def residue(j):
            x=j*u;t=(x.l+5*10**25)//10**26
            return min(x.l-t*10**26,t*10**26-x.h) if x.l<=t*10**26<=x.h else min(abs(x.l-t*10**26),abs(x.h-t*10**26))
        k=min(range(1,Q+1),key=residue)
        d,t=delta(k)
        assert d>0 and d<F(1,Q)
        for i in range(19):
            y=F(i,19);t0=F(2,Q)
            z=F(d.h+d.l,2*10**26)
            diff=(-y-t0)%1 if k*u>t else (y+t0)%1
            j=k*(1+diff//z)
            val=u*j+y;l=val.h//10**26+1
            if not (l-val>F(1,Q) and l-val<F(3,Q)):
                j-=k
                val=u*j+y;l=val.h//10**26+1
                assert j>=0 and l-val>F(1,Q) and l-val<F(3,Q)
            assert j<=k*(1+10**26//d.l)
            C['angle']+=1

def scales(C):
    for L in [10**10,10**12,10**16,10**50,10**100]:
        J=L**8;R=L**10;M=R**9;H=10**5*log(L)
        assert H<L
        assert (4*L+5*L*log(L))*(100*L**4)<J-2*L
        assert (log(5)+log(2*L**3))*6<H
        assert log(2*R)+H/4<H/2
        assert 4*R**5*(R+1)*log(M+1)<(M+1)*log(2)
        assert 20*log(2*M+2)<H/4
        assert 6*R**2*L*100*R**4<10**6*R**8*L-1
        assert log(L**130)<10**22*log(L)*log(L)
        assert log(2*L)<2*log(L)
        C['levels']+=1

if __name__=='__main__':
    C=Counter();check_multi(C);realgap(C);scales(C);print(dict(C))
