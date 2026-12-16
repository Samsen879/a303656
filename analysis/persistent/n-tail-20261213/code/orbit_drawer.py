#!/usr/bin/env python3
"""Here: python3 -I -B -S code/orbit_drawer.py"""
from collections import Counter,defaultdict
from itertools import combinations,product
from math import gcd,prod,lcm,comb,isqrt,ceil
from fractions import Fraction as F
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from angular_rank import tot,ram,fk,rowbasis,assign
from square_lift import val,raised,mul,norm
from neighbour_mass import normval

def triangular(s):
    return s*(s+1)//2


def pairs(s):
    return [(i,h-i) for h in range(s) for i in range(h+1)]


def rows(P,o,s):
    t,a,b=o
    d=tot(t)
    return {(u,v,k):sum(z*comb(i,u)*comb(j,v)*ram(t,(a*i+b*j+k)%t)
                        for (i,j),z in P.items())
            for u,v in pairs(s) for k in range(t)}


def ker(A):
    # integer columns in the rational kernel by fraction-free back substitution
    piv={}
    for row in A:
        x=list(row)
        for k,y in piv.items():
            if x[k]:
                b=x[k]
                x=[y[k]*t-b*r for r,t in zip(y,x)]
                g=gcd(*x)
                if g>1:x=[i//g for i in x]
        if any(x):piv[next(i for i,a in enumerate(x) if a)]=x
    for i in range(len(A[0])):
        if i in piv:continue
        x=[0]*len(A[0]);x[i]=1
        for k,y in reversed(piv.items()):
            a=-sum(u*v for u,v in zip(x,y))
            b=y[k];g=gcd(a,b)
            x=[j*(b//g) for j in x];x[k]=a//g
        assert all(not sum(y*t for y,t in zip(x,r)) for r in A)
        yield x


def one(e,L,pack,c):
    n=triangular(e)
    # At the torus all Gs have the same true point.
    A=[]
    M=0
    for o,s,q,G,r0 in pack:
        assert val(G,9**L,25**L)==0
        t,a,b=o
        d=tot(t)
        T=rows(G,o,s+1)
        r=min((u+v for (u,v,k),z in T.items() if z),default=s+1)
        assert r==r0
        if not r:assert normval(G,t,a,b)%q==0
        idx=[(i,j,k) for i,j in pairs(s) for k in range(d)]
        B=[[T.get((u-i,v-j,(l+k)%t),0) for u,v,l in idx] for i,j,k in idx]
        _,C=rowbasis(B)
        delta=len(B)-len(C)
        assert delta==d*(triangular(s)-triangular(max(0,s-r)))
        c['blocks']+=1;c['rank deficient']+=delta>0
        w=max(1,ceil(F(e,max(r,1))))
        Q=[[comb(i,u)*comb(j,v)*ram(t,(a*i+b*j+k)%t) for i,j in pairs(e)] for u,v,k in idx]
        # All full columns used just to check the row norm and the weight loss.
        for l,(u,v,k) in enumerate(idx):
            b0=sum(abs(H[l])*w**(i+j) for H,(i,j,h) in zip(B,idx))
            a0=sum(abs(y) for y in Q[l])
            x=1+F(1,w)
            assert b0<=w**(u+v)*d*d*norm(G)*x**(3*e)
            assert a0<=w**(u+v)*d*n*x**e
            c['weighted rows']+=1
        heights={tuple(H):i+j for H,(i,j,k) in zip(B,idx)}
        # Independence does not depend on which identical column was used.
        assert sum(i+j for i,j,k in idx)-sum(heights[tuple(H)] for H in C)<=delta*s
        for h in A:h.extend([0]*len(C))
        A.extend([Q[l]+[0]*M+[-H[l] for H in C] for l in range(len(idx))])
        M+=len(C)
    if n+M<=len(A):return
    for z in ker(A):
        P={g:r for g,r in zip(pairs(e),z) if r}
        assert P
        x=val(P,9**L,25**L)
        Q=prod(q**s for o,s,q,G,r in pack)
        assert x%Q==0
        c['kernel values']+=1;c['nonzero']+=bool(x)
        c['mixed']+=len(pack)>1
        c['prime power']+=any(any(q%(p*p)==0 for p in range(7,31)) for _,_,q,_,_ in pack)
        c['high precision']+=max(s for _,s,q,G,r in pack)>=3


def samples(c):
    pp=[(p,lcm(*fk.periods(p))) for p in fk.inert_primes(5,15000)]
    for L in (1,3,5,7,9,15,21):
        E=defaultdict(list)
        for p,D in pp:
            t=D//gcd(L,D)
            if t<=11:E[assign(L,p,D)].append(p)
        B=[]
        for o,P in E.items():
            t,a,b=o
            if tot(t)>6:continue
            s=3 if tot(t)<=4 else 2
            e=max(5,(2*t+3)//3)
            for r in (0,1,2):
                G=mul({(0,1):1,(0,0):-25**L},raised({(t,0):1,(0,0):-1},r))
                assert max(map(sum,G))<=3*e
                pt=(o,s,prod(P),G,r)
                one(e,L,[pt],c)
                if r==1:B.append(pt)
            if P[0]<=31:
                p=P[0]
                G=mul({(0,1):1,(0,0):-25**(L*p)},{(t,0):1,(0,0):-1})
                one(e,L*p,[(o,s,p*p,G,1)],c)
        for i,j in combinations(B,2):
            if tot(i[0][0])+tot(j[0][0])<=8:one(7,L,[i,j],c)


def rounding(c):
    # Synthetic assignments obeying the hypotheses of the prefix argument.
    C=10**4;A=10**8
    for e in (10**7,10**12,10**30):
        T=1+e.bit_length()
        L=10**5*e*T
        R=F(A*e,L)
        for v in (1,2,5,10,100,10000):
            for d in (1,5,100,10**4,10**6):
                w=F(1,v)
                beta=T+v+1
                if not (d*w<=6*e and w>F(C*v,e) and beta<=2*v*T):continue
                a=F(d)*w*w/beta
                n=ceil(R/a)
                S=a*n
                h=16*e*w/(S*beta)
                s=int(h)
                assert h>=2 and 2*s>=h
                assert n*d*s*w>=8*e
                assert n*d*s*v<=F(e*e,4)
                assert n*d*s*s*beta<=F(256*e*L,A)
                assert 3*T+F(500*256*L,A*e)<F(L,100*e)
                c['prefix']+=1;c['oversized']+=a>2*R
    for t in range(1,150):
        d=tot(t)
        for a,b in product(range(min(t,10)),repeat=2):
            if gcd(t,a,b)!=1:continue
            k=isqrt(t)
            R={(i*a+j*b)%t for i,j in product(range(k+1),repeat=2)}
            assert len(R)<(k+1)**2
            c['short differences']+=1
    assert c['oversized'] and c['nonzero'] and c['mixed'] and c['prime power']


if __name__=='__main__':
    c=Counter()
    samples(c)
    rounding(c)
    print(c)
