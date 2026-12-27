#!/usr/bin/env python3
"""Here: python3 -I -B -S code/chord_jet.py"""
from itertools import product
from collections import Counter
from math import gcd,comb,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from power_chord import vp

def local(A,C,p,E):
    # Kernel projection over Z_p by unimodular row and column operations.
    # Precision is lost only when dividing a pivot by p^h. Keep track conservatively.
    q=p**E
    W=[[x%q for x in row] for row in A+C]
    for k in range(len(A)):
        choice=min((vp(x,p),i,j) for i in range(k,len(A)) for j,x in enumerate(W[i]) if x)
        h,i,j=choice
        W[k],W[i]=W[i],W[k]
        row=W[k];s=p**h
        assert s<q
        q//=s
        E-=h
        inv=pow(row[j]//s,-1,q)
        row=[a//s*inv%q for a in row]
        # x_j is minus the linear combination from all remaining columns.
        for r in range(k+1,len(W)):
            a=W[r]
            W[r]=[(x-a[j]*y)%q for u,(x,y) in enumerate(zip(a,row)) if u!=j]
    return W[len(A):],E

def index(C,p,E):
    # p-part of the gcd of maximal minors.
    W=C
    v=0
    for k in range(len(C)):
        h,i,j=min((vp(x,p),i,j) for i in range(k,len(W)) for j,x in enumerate(W[i]) if x)
        W[k],W[i]=W[i],W[k]
        h0=p**h;v+=h;E-=h
        assert E>0
        q=p**E;inv=pow(W[k][j]//h0,-1,q)
        u=[a//h0*inv%q for a in W[k]]
        for r in range(k+1,len(W)):
            a=W[r];W[r]=[(x-a[j]*y)%q for i,(x,y) in enumerate(zip(a,u)) if i!=j]
    return v

def trial(px,jobs,t,n,stats):
    x,y=px
    B=sum(max(r,u+s)*m for k,r,s,u,m in jobs)+n
    I=[(a,l-a) for l in range(B+1) for a in range(l+1)]
    A=[];gs=[];det=1
    for k,r,s,u,m in jobs+[(t,1,1,0,n)]:
        det*=r*s
        d=abs(t-k)
        if d:gs.append((gcd(x**(r*d)-1,(x**u*y**s)**d-1),m))
        for i in range(m):
            for j in range(m-i):
                for w in product(range(r),range(s)):
                    V=[comb(a,i)*comb(b,j)*x**(a*k)*y**(b*k)
                       if ((a-(b//s)*u)%r,b%s)==w else 0 for a,b in I]
                    G=gcd(*V)
                    if G:A.append([v//G for v in V])
    C=[[comb(a,n-j)*comb(b,j)*x**(a*t)*y**(b*t)
            for a,b in I] for j in range(n+1)]
    stats['systems']+=1
    for p in (2,7,11,19,31,43):
        if all(g%p for g,m in gs):continue
        P=p-1;e=vp(x**P-1,p);e1=vp(y**P-1,p)
        swap=e1<e;e=min(e,e1)
        u,v=(y,x) if swap else (x,y)
        vs=[sum(vp(g,p)*max(m-j,0) for g,m in gs) for j in range(n+1)]
        stats["swap"]+=swap
        a=0;N=e+max(vs)+4
        for i in range(e,N):
            q=p**(i+1)
            h=pow(u,P,q);t1=pow(v,P,q)
            d=next(c for c in range(p) if pow(h,a+c*p**(i-e),q)==t1)
            a+=d*p**(i-e)
        W,prec=local(A,C,p,256)
        assert prec>sum(vs)
        for V0 in zip(*W):
            V=V0[::-1] if swap else V0
            for j,d in enumerate(vs):
                coeff=sum(V[i]*comb(i,j)*a**(i-j) for i in range(j,n+1))
                assert coeff%p**d==0
                stats['coefficients']+=1
        r=index(W,p,prec)
        assert r>=sum(vs)
        stats['vsum']+=sum(vs)
        if det%p:
            assert r==sum(vs),(px,jobs,t,n,p,r,vs)
            stats['equal']+=1
        else:
            stats['ramified']+=1
            stats['strict']+=r>sum(vs)

def main():
    stats=Counter()
    for x,y in ((9,25),(9**7,25**7)):
        for jobs,t in [
            ([(5,1,1,0,2),(10,1,1,0,2)],0),
            ([(3,1,1,0,1),(6,1,1,0,1),(9,1,1,0,1)],0),
            ([(1,3,3,0,1),(4,1,1,0,2)],7),
            ([(0,3,1,2,2),(1,1,1,0,1)],4),
            ([(0,1,1,0,2),(3,2,1,1,1)],6),
            ([(3,7,1,0,1),(6,1,1,0,1)],0),
            ([(3,1,1,0,2),(24,1,1,0,1)],0),
            ([(1,1,1,0,1),(2,1,1,0,1),(6,1,1,0,2)],0)]:
            for n in (1,2,3):
                trial((x,y),jobs,t,n,stats)
    print(stats)
if __name__=='__main__':
    assert __debug__
    main()
