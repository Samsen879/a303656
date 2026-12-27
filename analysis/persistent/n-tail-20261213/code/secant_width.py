#!/usr/bin/env python3
"""From here: python3 -I -B -S code/secant_width.py"""
from collections import Counter
from itertools import product,combinations
from math import prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fac
from coupled_cosets import rank
from many_shifts import col,powlin,mul

def secant():
    p=1000003
    assert fac(p)=={p:1}
    T=Counter()
    for s,B in ((1,2),(1,3),(1,5),(1,9),(2,2),(2,3)):
        r=2*s;C=8*s*(r+1)+1;L=(C*B)**s;H=C*(C*B)**(s-1)
        assert H*B<p
        c=[i*i+2 for i in range(r)]
        box=list(product(range(B),repeat=r));N=len(box)
        d=2*B**s+1
        for x,y in ((0,1),(-1,5)):
            V=[]
            for n in box:
                a=col(c,x,n,H,d,p)
                b=col(c,y,n,-H,d,p)
                V.append([u*v%p for u in a for v in b])
            D=rank(V,p)
            assert 4*D>=3*N
            T["secant rank"]+=D
            # all global diagonal coefficients via enough distinct center values
            V=[[] for n in box]
            for z in range(-2,-2-d*r,-1):
                for n,row in zip(box,V):
                    A=col(c,z,n,H,d,p)
                    row.extend(u*pow(A[0],-1,p)%p for u in A)
            orders=[];bas={}
            for j in range(1,d+1):
                for i in range(j-1,len(V[0]),d):
                    row=[v[i] for v in V]
                    for b,x0 in enumerate(row):
                        if not x0:continue
                        if b not in bas:
                            bas[b]=[x*pow(x0,-1,p)%p for x in row];break
                        for a in range(b,N):row[a]=(row[a]-x0*bas[b][a])%p
                k=len(bas)
                orders.extend([j-1]*(k-len(orders)))
                assert k<=j+(r-1)*j*(j-1)//2
            T["diagonal rank"]+=len(orders)
            assert 4*len(orders)>=3*N and sum(orders)<=2*(r+1)*N*L
            T["diagonal orders"]+=sum(orders);T["cases"]+=1
    print(T)

def widths():
    T=Counter()
    for r,B,H,e,p in ((2,3,1,3,101),(2,3,3,4,101),(3,2,5,2,211),(3,2,11,3,307),(2,3,71,1,503)):
        c=[j+1 for j in range(r)]
        for sig,mask in product((-1,1),range(4)):
            box=[a for a in product(range(B),repeat=r) if (sum(a)+mask)%7]
            N=len(box)
            # polynomial rows share a clearing denominator
            ell=r*(B-1)*H+e+1
            assert ell<=p
            V=[]
            for a in box:
                n=a if sig==1 else [B-1-x for x in a]
                v=col(c,0,n,H,ell,p)
                q=powlin(e,1+sum(a)+mask,ell,p) if mask>=2 else [1]+[0]*(ell-1)
                V.append(mul(v,q,p))
            t=rank(V,p)
            bases=[I for I in combinations(range(N),t) if rank([V[i] for i in I],p)==t]
            assert bases
            T["bases"]+=len(bases);T["trials"]+=1
            for i in range(r):
                w=[sum(box[j][i] for j in I) for I in bases]
                assert H*(max(w)-min(w))<=t*e+r*t*(t-1)//2
                T["axis widths"]+=1;T["nonzero"]+=max(w)>min(w)
                for b in range(B):
                    u=[sum(box[j][i]>=b for j in I) for I in bases]
                    assert max(u)-min(u)<=max(w)-min(w)
                    T["thresholds"]+=1
            assert N*H**r<=t*(H+2*B*(e+r*t))**r
    print(T)
if __name__=="__main__":
    secant();widths()
