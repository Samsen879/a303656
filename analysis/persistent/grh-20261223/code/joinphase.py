"""Here: python3 -I -B -S code/joinphase.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm,prod
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from joincheck import z28
from moments import fk,fac,divisors

cases={461101:(30432667,185362603),331433:(662867,1988599),
       374793:(749587,26235511),442895:(885791,2657371),
       386861:(773723,2321167),497033:(994067,12922859),466941:(933883,4669411)}

def points(p,D,a,b,z):
    h,g=fk.periods(p)
    assert fk.is_inert(p) and lcm(h,g)==D
    hit={};v=5**b
    for j in range(g):
        hit[(z-v)%p]=j
        v=v*25%p
    assert len(hit)==g
    u=3**a
    for i in range(h):
        if u in hit:
            for x in range(i,D,h):
                for y in range(hit[u],D,g):
                    yield (x,y)
        u=u*9%p

def local(p,D,a,b):
    q=max(fac(D));r=D//q**fac(D)[q]
    return {m:Counter() for m in divisors(r)}

def norms(p,D,a,b,z):
    cols=local(p,D,a,b)
    for i,j in points(p,D,a,b,z):
        for m,counts in cols.items():counts[i%m,j%m]+=1
    return cols

def lines(p,D,m,a,b):
    s=pow(9,D//m,p);t=pow(25,D//m,p)
    T={}
    for j in range(m):
        T.setdefault(pow(t,2*j+b,p),[]).append(j)
    return {(i,j) for i in range(m) for j in T.get(pow(s,2*i+a,p),[])}

def zle(y,k,D):
    return y<=0 or y**3*D<=k*k

def joint(D,P):
    q=max(fac(D));r=D//q**fac(D)[q]
    K={p:D//gcd(*fk.periods(p)) for p in P}
    assert all(16*k*k<=D for k in K.values())
    N=len(P)
    T=sum(z28(D,k) for k in K.values())
    ok=16*N*T<=1<<28
    checked=mixed=zc=0
    for a,b in [(1,0),(0,1),(1,1)]:
        tabs={}
        for p in P:
            for z in (1,):
                tabs[p,z]=norms(p,D,a,b,z)
                C=p//2//D;k=K[p]
                for m,c in tabs[p,z].items():
                    W=F(m*sum(v*v for v in c.values()),D**2)
                    assert W<=1 and zle((W-F(1,2*C))/3,k,D)
                    checked+=1
            if pow(3**a*5**b,D,p)==p-1:
                # For order D the line projects with multiplicity D/m.
                tabs[p,0]={}
                for m in divisors(r):
                    A=lines(p,D,m,a,b)
                    assert len(A)==m
                    tabs[p,0][m]=Counter({xy:D//m for xy in A})
                    zc+=1
                if r>1:
                    z0=norms(p,D,a,b,0)
                    assert tabs[p,0]==z0
        for p in P:
            t=next(v for v in P if v!=p)
            if (p,0) not in tabs:continue
            for m in divisors(r):
                w=prod(l**e for l,e in fac(m).items() if l<=251)
                def c(d):return F(sum(tabs[t,1][d][ij] for ij in tabs[p,0][d]),D)
                delta=c(m)-F(w,m)*c(w)
                assert zle(delta/F('2.1'),K[t],D)
                assert delta**2*gcd(*fk.periods(t))**2<=t
                mixed+=1
        for i,j in product((0,1),repeat=2):
            if (P[0],i) not in tabs or (P[1],j) not in tabs:continue
            H=0
            if i==j==0:
                for l in fac(r):
                    if l>251 and tabs[P[0],0][l]==tabs[P[1],0][l]:H=2
            W={}
            for m in divisors(r):
                c=tabs[P[0],i][m]+tabs[P[1],j][m]
                W[m]=F(m*sum(v*v for v in c.values()),D**2)
                assert W[m]<=N**2
            for m in W:
                w=prod(l**e for l,e in fac(m).items() if l<=251)
                V=W[m]-F(w,m)*W[w]
                assert V>=0
                if ok:assert V<=N+H
    print('D',D,'k',*K.values(),'test',int(ok),'nonzero',checked,'zero',zc,'cross',mixed,flush=True)

if __name__=='__main__':
    assert F(253,100)**3>16 and F(9,16**2)+F(6,16)<F(1,2)
    assert F(4327,1000)**3<27*4
    assert F(21,10)>F(208,100)+F(1,60) and 60**3<300001
    assert F(1415,1000)**2>2+F(1,300001)
    for D,P in cases.items():joint(D,P)
    print('PASS')
