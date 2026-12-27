#!/usr/bin/env python3
"""Here: python3 -I -B -S code/jet_index.py"""
from math import comb,gcd,prod
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import log

def full(A,D):
    # The rows generate a subgroup containing D times Z^n.
    n=len(A[0]);z=1
    while n:
        pivot=[D]+[0]*(n-1)
        new=[]
        for row in A:
            v=list(row)
            while v[0]:
                q=pivot[0]//v[0]
                pivot,v=v,[y-q*x for x,y in zip(v,pivot)]
            new.append([x%D for x in v[1:]])
        z*=abs(pivot[0])
        A=new;n-=1
    return z

def index(rows):
    # Choose row and column bases by fraction-free elimination.
    A=list(map(list,rows))
    c=1;I=list(range(len(A)));J=list(range(len(A[0])))
    r=0
    while r<min(len(I),len(J)):
        t=next(((i,j) for i in range(r,len(I)) for j in range(r,len(J)) if A[i][j]),None)
        if t is None:break
        i,j=t
        A[r],A[i]=A[i],A[r];I[r],I[i]=I[i],I[r]
        for v in A:v[r],v[j]=v[j],v[r]
        J[r],J[j]=J[j],J[r]
        p=A[r][r]
        for v in A[r+1:]:
            for j in range(r+1,len(J)):
                u=v[j]*p-v[r]*A[r][j]
                assert u%c==0
                v[j]=u//c
        c=p;r+=1
    if not r:return 0,1
    # Every maximal minor factors into a row minor times a column minor / c.
    D=abs(c)
    u=full([[v[j] for j in J[:r]] for v in rows],D)
    v=full([[rows[i][j] for i in I[:r]] for j in J],D)
    assert u*v%D==0
    return r,u*v//D
def tri(n):
    return [(i,h-i) for h in range(n+1) for i in range(h+1)]

def box(h,k,c):
    # R=Z[u,v]/(u^h,v^k), X=1+u, Y=1+v+c*u^2
    E=list(product(range(h),range(k)))
    def mon(i,j,a=0,b=0,r=0,s=0):
        w={(r,s):1}
        for dx,dy,z,m in [(1,0,1-a,i),(0,1,1-b,j)]:
            for _ in range(m):
                d=Counter()
                for (t,v),x in w.items():
                    d[t,v]+=z*x
                    if t+dx<h and v+dy<k:d[t+dx,v+dy]+=x
                    if dy and c and t+2<h:d[t+2,v]+=c*x
                w=d
        return [w.get(q,0) for q in E]
    return E,mon

def one(h,k,c,a,b,C):
    E,mon=box(h,k,c)
    indices=[1]
    for t in range(1,5):
        r,z=index([mon(i,t-i,a,b,u,v) for i in range(t+1) for u,v in E])
        assert r==len(E)
        d=z//indices[-1]
        assert z==d*indices[-1] and d%indices[1 if t>1 else 0]==0
        if t>=2: assert d%(indices[-1]//indices[-2])==0
        indices.append(z)
        assert z%indices[1]**t==0
        C["t"]+=1
        C["strict"]+=z>indices[1]**t
        for n in sorted(set([t,t+1,h+t-1,h+k+t])):
            T=tri(n)
            H=[mon(i,j) for i,j in T]
            s,w=index(H)
            AH=[p+[comb(i,u)*comb(j,v)*a**(i-u)*b**(j-v) if u<=i and v<=j else 0 for u,v in tri(t-1)]
                    for (i,j),p in zip(T,H)]
            l,y=index(AH)
            if l==s+t*(t+1)//2:
                assert y%(w*z)==0
                C["project"]+=1
                C["incomplete"]+=s<len(E)
                C["nonsaturated"]+=w>1
            else:
                assert n<h+t-1
                C["low rank"]+=1
    return indices

if __name__=='__main__':
    C=Counter()
    for k,h,c in [(1,1,0),(2,2,0),(4,3,0),(1,4,1),(1,5,3),(2,5,2),(3,5,1)]:
        for a,b in [(9,25),(4,10),(7,11),(9**3,25**3),(9**5,25**5)]:
            v=one(h,k,c,a,b,C)
            if (a,b)==(9,25):print(h,k,c,*v)
    print(dict(C))
