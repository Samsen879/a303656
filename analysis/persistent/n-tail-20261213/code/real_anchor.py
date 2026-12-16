#!/usr/bin/env python3
"""Here: OPENBLAS_NUM_THREADS=1 python3 -I -B code/real_anchor.py   # NumPy for the analytic diagnostics only."""
from collections import Counter,defaultdict
from itertools import combinations
from math import gcd,exp,log,sqrt
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from anchor_norm import fk,divisors,subgroup,determinant,add,mul
import numpy as np

def tables():
    st=Counter()
    for p in fk.inert_primes(5,800):
        h,g=fk.periods(p)
        for H,G,a,b in [(h,g,3,5),(g,h,5,3)]:
            if H>150:continue
            for f in divisors(G):
                if not 5<=f<=min(H,60):continue
                z=subgroup(p,f)
                v=subgroup(p,H)
                U=[pow(z,i,p) for i in range(f)]
                X=[pow(v,i,p) for i in range(H)]
                for c,d in fk.CLASSES:
                    A,B=pow(b,d,p),pow(a,c,p)
                    gr=defaultdict(set)
                    for x in X:
                        for y in U:
                            t=(A*y+B*x)%p
                            if t:gr[t].add(y)
                    t=max(gr,key=lambda w:len(gr[w]))
                    S=gr[t]
                    if len(S)<4:continue
                    for q in divisors(f):
                        if q<5:continue
                        bucket=defaultdict(set)
                        for y in S:bucket[pow(y,q,p)].add(y)
                        V=max(bucket.values(),key=len)
                        assert len(V)*f>=q*len(S)
                        mid=defaultdict(list)
                        for y,w in combinations(sorted(V),2):
                            x=pow(y*w,(f+1)//2,p)
                            assert x*x%p==y*w%p and pow(x,q,p)==pow(w,q,p)
                            mid[x].append((y,w))
                        if not mid:continue
                        center=max(mid,key=lambda b:len(mid[b]))
                        assert len(mid[center])*2*q>=len(V)*(len(V)-1)
                        st['centers']+=1
                        if center not in V:st['not_hit']+=1
                        vals={ (t-A*y)*(t-A*w)%p for y,w in mid[center]}
                        assert len(vals)==len(mid[center])
                        if len(vals)<3:continue
                        base=next(iter(vals))
                        assert all(pow(x*pow(base,-1,p),H,p)==1 for x in vals)
                        a0=(t-A*center)**2%p
                        a1=t*A*center%p
                        for i in range(1,q):
                            if gcd(i,q)>1:continue
                            u=pow(z,i*(f//q),p)
                            tags=[]
                            for j in range(1,(q+1)//2):
                                w=pow(u,j,p)
                                y=center*w%p
                                y1=center*pow(w,-1,p)%p
                                if y in V and y1 in V:
                                    t0=(2-w-pow(w,-1,p))%p
                                    assert (a0+a1*t0)%p==(t-A*y)*(t-A*y1)%p
                                    tags.append(t0)
                            assert len(tags)==len(vals)
                            st['rotations']+=1
                        st['rich']+=1
    print('finite field',dict(sorted(st.items())))

def analytic():
    c=Counter()
    for q in (9,15,25,27,35,45,65,75,81,105,125,135,225,243,375,625,729,1125):
        ids=np.array([i for i in range(q) if gcd(i,q)==1])
        A=q/len(ids)
        for step in (1,2,4):
            x=np.cos((2*np.pi/q)*(ids[:,None]*np.arange(1,(q+1)//2,step)%q))
            n=x.shape[1]
            m=len(ids)
            for alpha in (np.full(m,.3+1.2j),np.full(m,99j),
                          x[:,0]+1e-9j,x[np.arange(m),np.arange(m)%n]+1e-11j,
                          np.sin(ids)+2e-5j,np.cos(ids)*100):
                a=np.real(alpha)[:,None]
                L=1+np.abs(alpha[:,None])**2
                la=(1+2*np.abs(a))/L
                D=(x*x-2*x*a)/(1+2*np.abs(a))
                C=D-D.mean(axis=1,keepdims=True)
                M=np.log(abs(x-alpha[:,None])**2/L)/la
                assert np.isfinite(M).all()
                assert np.max(M)<=1+1e-7
                for b in (2,3,7,9,28,61,79):
                    hits=(M<(-b)).sum(axis=1)
                    assert (hits*(hits-1)).mean()<=5*A*n*(n-1)*exp(-b/8)+1e-7
                    c['tails']+=1
                assert ((M*M).sum(axis=1)-(M*M).max(axis=1)).mean() <= (4+512*sqrt(5*A))*n+1e-7
                assert np.linalg.norm(C,ord=2)**2<=4*m*A+1e-6
                s=(C*C).sum()/m
                assert s>=n/10-4*sqrt(A*n)-4*A-1e-6
                assert (C*M).sum()/m>=s/3-1e-6
                assert (x*x).sum()/m >= n/2-sqrt(A*n)/2-1e-7
                c['tests']+=1
                c['rows']+=m
    for k in [64,128,256,512,1024,2048]:
        K=1<<k
        n=K**3
        assert n//10>1000000
        assert n>10*10**10*(K+1)
        assert (2*log(K)-log(10**11))*(2/log(K))>1+log(K+1)*2.**(-k)
        assert K**4>10 and 3*5*K**24<K**28
    print('analytic',dict(sorted(c.items())))

def differences(H,rows,k,n):
    groups=defaultdict(list)
    for a in combinations(range(n),k):
        groups[tuple(sum(tag[i] for i in a)%H for tag in rows)].append(set(a))
    for U in groups.values():
        for s,t in combinations(U,2):
            if len(s-t)>=2:yield (tuple(sorted(s-t)),tuple(sorted(t-s)))

def equation(y,pair):
    x=[]
    for sign,w in zip([1,-1],pair):
        f=[sign]
        for i in w:f=mul(f,[-y[i],1])
        x=add(x,f)
    return x

def syl(y,u,v):
    d,e=len(u[0])-1,len(v[0])-1
    M=[]
    for f,w,r in [(equation(y,u),d,e),(equation(y,v),e,d)]:
        assert len(f)<=w+1
        for j in range(r):M.append([0]*j+f+[0]*(d+e-j-len(f)))
    return determinant(M)

def algebraic():
    c=Counter()
    for H,p in [(7,29),(11,23),(13,53),(17,103),(19,191)]:
        x=subgroup(p,H)
        for n in range(6,min(11,H)+1):
            for count in range(1,3):
                rows=[list(range(n))]
                if count==2:rows.append([(i**3+5*i*i+3*i)%H for i in range(n)])
                for k in (2,3,4):
                    D=list(differences(H,rows,k,n))[:18]
                    for u,v in combinations(D,2):
                        y=[2**i for i in range(n)]
                        R=syl(y,u,v)
                        h=len(u[0])*len(v[0])-1
                        d=3
                        assert syl([v*d+7 for v in y],u,v)==R*d**h
                        if R:
                            assert abs(R)<=2**(2*k*(k+1))*max(y)**h
                            c['nonzero']+=1
                        else:c['zero']+=1
                        for row in rows:
                            for B in [0,3,7]:
                                t=[(6+B*pow(x,a,p))%p for a in row]
                                assert syl(t,u,v)%p==0
                                c['vanish']+=1
                            if count>1:c['mixed']+=1
    print('resultants',dict(sorted(c.items())))

if __name__=='__main__':
    tables()
    analytic()
    algebraic()
