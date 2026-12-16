#!/usr/bin/env python3
"""Here: python3 -I -B -S code/rank_model.py"""
from fractions import Fraction as F
from itertools import product
from random import Random
from math import isqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rank_pool import D,dual,scale
from rank_fit import fit
from moment4 import params,fk

def prices(x,y,K):
    # For integer x,y the extremizers in the conjugate search occur at
    # observed x values or on the unit-slope extension.
    m=max(x);n=max(y)
    g=[max((yi for xi,yi in zip(x,y) if xi<=a),default=0) for a in range(m)]
    def v(t):
        if t<=m:return 2*sum(g[:t])
        return 2*sum(g)+2*n*(t-m)+(t-m)**2
    a=[v(i) for i in range(K+1)]
    b=[max(2*t*u-v(t) for t in range(m+K+1)) for u in range(K+1)]
    assert a[0]==b[0]==0
    assert all(a[t]+b[u]>=2*t*u for t in range(K+1) for u in range(K+1))
    assert all(a[t]+b[u]==2*t*u for t,u in zip(x,y))
    return a,b
def norm(J,x):
    groups={}
    for j,t,v in zip(*J,x):
        groups.setdefault(j,[]).extend([v]*t)
    top=max(map(len,groups.values()))
    vals=[sorted(v,reverse=True)+[0]*(top-len(v)) for v in groups.values()]
    return vals,[sum(z) for z in zip(*vals)]
def trial(r,n):
    J=([r.randrange(4) for _ in range(n)],[r.randrange(1,5) for _ in range(n)])
    js,ws=J
    A=[r.randrange(1,4) for _ in range(n)]
    C=[r.randrange(0,15) for _ in range(n)]
    x=[r.randrange(a+1) for a in A]
    v,u=norm(J,x)
    K=5
    costs=[[z*z for z in range(K+1)] for row in v]
    for i in range(len(v)):
        for j in range(i):
            a,b=prices(v[i],v[j],K)
            for t in range(K+1):
                costs[i][t]+=a[t];costs[j][t]+=b[t]
    assert all(sum(a[t] for a,t in zip(costs,point))>=sum(point)**2 for point in product(range(K+1),repeat=len(v)))
    assert sum(sum(a[t] for t in row) for a,row in zip(costs,v))==sum(z*z for z in u)
    xi=sorted([r.randrange(1,20) for _ in u],reverse=True)
    def obj(x):
        v,u=norm(J,x)
        return sum(a*b for a,b in zip(u,xi))+sum(w*c*(a-t) for w,c,a,t in zip(ws,C,A,x))
    exact=min(obj(y) for y in product(*(range(a+1) for a in A)))
    val=0
    for j in set(js):
        last=set(range(n))
        for t in range(max(A)):
            ids=sorted([i for i in range(n) if js[i]==j and A[i]>t],key=lambda i:-C[i])
            def cost(z):
                return sum(xi[:sum(ws[i] for i in z)])+sum(ws[i]*C[i] for i in ids if i not in z)
            opt=min(cost(ids[:i]) for i in range(len(ids)+1))
            all_sets=[{i for i,q in zip(ids,mask) if q} for mask in product((0,1),repeat=len(ids))]
            assert opt==min(map(cost,all_sets))
            good=set.union(*(s for s in all_sets if cost(s)==opt))
            assert good<=last and cost(good)==opt
            last=good
            val+=opt
    assert val==exact
    # The histogram dual for unit amplitudes against all integral steps of size 1/3.
    hist={}
    for j,w,c in zip(js,ws,C):
        z=hist.setdefault(j,{})
        z[c]=z.get(c,0)+w*D
    lower,up,sq=dual(hist)
    certified,at,diag=fit(hist,9)
    assert lower<=certified<=diag
    lower=certified
    for a in product(range(4),repeat=n):
        v,u=norm(J,a)
        A0=sum(v0**2 for v0 in u)
        l=sum(w*(3-ai)*scale(c) for w,c,ai in zip(ws,C,a))
        assert A0>=max(0,F(3*lower,D)-l)**2
    return len(v)
def real():
    n=0;dup=0
    panels={}
    for p in fk.inert_primes(7,10000):
        h,g,d,u,q,L,s,k=params(p)
        for j in (p//2//d,1+2*sum(1+2*d*i>800 for i in range(1,p//2//d,2))):
            if p<=800:continue
            n+=1
        if p<=800:continue
        panels.setdefault(d,[]).append(p)
    for d,row in panels.items():
        if len(row)>1:dup+=1
        for z in (0,800):
            ranks=[1+2*sum(1+2*d*i>z for i in range(1,p//2//d,2)) for p in row]
            assert len(set(ranks))==len(row)
    print('actual ranks',n,len(panels),dup)
def main():
    assert __debug__
    r=Random(183)
    print('random tests',sum(trial(r,n)>=1 for n in range(2,7) for _ in range(25)))
    real()
if __name__=='__main__':main()
