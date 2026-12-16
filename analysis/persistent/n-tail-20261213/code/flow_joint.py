#!/usr/bin/env python3
"""Here: python3 -I -B -S code/flow_joint.py"""
from math import gcd,lcm
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from flow import fk

S={31:3,43:7,71:5,211:3,11:5}
qset=(3,5,7)
N=105
K,t=144,24  # m=2, C=12, eta=1/6

def sq(n):return product(range(n),repeat=2)
def rem(x,n):return tuple(i%n for i in x)

def trial(c,e,stat):
    f={};T={}
    for p,s in S.items():
        h,g=fk.periods(p);D=lcm(h,g)
        T[p]=[j for j in qset if j>=s and not D%j]
        assert N%D==0 and 1<=len(T[p])<=3
        z=(3**c[0]+5**c[1])%p if e else 0
        pts=set(fk.fibre(p,c,z))
        good=[(a,b) for a,b in sq(D) if (a%h,b%g) in pts]
        for M in [1,3,15,105]:
            d=gcd(D,M)
            A=Counter(rem(x,d) for x in good)
            # All f scaled by N^2. Each x represents the two CRT coordinates.
            f[p,M]=lambda x,d=d,A=A,D=D:A[rem(x,d)]*(N*d//D)**2
    P={(0,0):F(1)}
    M=1
    spent=old=F(0)
    for q in qset:
        prevZ={};classes={}
        V=inc=F(0)
        for x,px in P.items():
            Z={};I={}
            for j in qset:
                if j<q:continue
                Z[j]=I[j]=0
                for p,s in S.items():
                    if s<=q and j in T[p]:
                        w=f[p,M](x)*K**sum(v>=q for v in T[p])
                        Z[j]+=w
                        if s==q:I[j]+=w
            V+=px*sum(v*v for v in Z.values())
            inc+=px*sum(v*v for v in I.values())
            prevZ[x]=Z[q]
        assert V+spent<=old+inc or (V+spent-old-inc)**2<=4*old*inc
        for y in sq(q*M):
            x=rem(y,M)
            if x not in P:continue
            W=sum(f[p,q*M](y)*K**sum(u>q for u in T[p]) for p,s in S.items() if q in T[p])
            force=t*W>prevZ[x]
            stat['forced single']+=force
            b=rem(y,q)
            force=force or b==(q-1,q-1)
            ordinary=(b[0]+x[1])%q<=q//3
            classes.setdefault(x,[[],[],[]])[0 if force else 1 if ordinary else 2].append(y)
        P2={}
        for x,(r,s0,d) in classes.items():
            c0=len(r);a0=c0+len(s0)
            assert 4*c0<q*q
            if 4*a0>q*q:
                for y in s0:P2[y]=P[x]*F(4*a0-q*q,3*q*q*len(s0))
                for y in d:P2[y]=P[x]*F(4,3*q*q)
            else:
                for y in d:P2[y]=P[x]/len(d)
            stat['histories']+=1
        assert sum(P2.values())==1
        V2=F(0)
        for y,py in P2.items():
            Z={j:sum(f[p,q*M](y)*K**sum(v>q for v in T[p])
                     for p,s in S.items() if s<=q and j in T[p])
               for j in qset if j>q}
            V2+=py*sum(v*v for v in Z.values())
            if any(f[p,q*M](y) and T[p][-1]==q for p in S):
                assert prevZ[rem(y,M)]>=t*N*N
                stat['last hit']+=1
        z2=sum(v*v*P[x] for x,v in prevZ.items())
        assert V2+F(3,4)*z2<=V
        spent+=F(3,4)*z2
        old=V2+spent
        P=P2;M*=q
        stat['insertions']+=1
    risk=sum(py for y,py in P.items() if any(f[p,N](y) for p in S))
    assert risk*3*(t*N*N)**2 <= 4*spent
    stat['nonzero final risk']+=risk>0

if __name__=='__main__':
    assert __debug__
    stat=Counter()
    for c in fk.CLASSES:
        for e in (0,1):trial(c,e,stat)
    print(stat)
