"""Here: python3 -I -B -S code/controlcheck.py | cmp - code/receipts/controlcheck.txt"""
from fractions import Fraction as F
from collections import Counter
from math import gcd
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from selector import fk,params,active,line,gen,fac
def phi(x):return x*x if x<=1 else 2*x-1
def contained(A,i):return (A>>i)&1
def cap(sorteddata,r,n):
    a=F();b=F(n)
    for w,k in sorteddata:
        v=min(b,r*k);a+=v*w;b-=v
        if not b:return a/n
    assert False
def check(c,ps,rng):
    q=[params(p)[1] for p in ps]
    r=[params(p)[-1] for p in ps]
    b=[F(r[i],params(p)[5]) for i,p in enumerate(ps)]
    tags=[(i,) for i in range(len(ps))]
    for i,t in enumerate(q):
        prev=[j for j in range(i) if q[j]==t]
        if prev:tags.append((i,rng.choice(prev)))
    n=len(tags);N=1<<n
    top=[q[t[0]] for t in tags]
    weight=[b[t[0]]*(b[t[-1]]*2 if len(t)>1 else 1) for t in tags]
    fs=[{int(p):int(p)**int(v) for p,v in fac(x).items()} for x in r]
    v=[F()]*N;h=v.copy();free=v.copy()
    checks=0;pairs=0;subsets=0;unequal=0
    for l in sorted(set(q).union(*(set(f) for f in fs)),reverse=True):
        au=[f.get(l,1) for f in fs];A=max(au);outside=N-1
        mask=[0]*(A*A)
        bands=[F() for _ in tags]
        for i,t in enumerate(tags):
            if l>=top[i] or all(au[j]==1 for j in t):
                if l>=top[i]:outside^=1<<i
                else:bands[i]=F(1)
                for k in range(A*A):mask[k]|=1<<i
                continue
            for k in range(A*A):
                if all(au[j]==1 or (k//A%au[j],k%A%au[j]) in line(ps[j],au[j]) for j in t):
                    mask[k]|=1<<i
            bands[i]=F(sum(contained(s,i) for s in mask),A*A)
            expected=F(1,max(au[j] for j in t))
            if len(t)==2 and min(au[j] for j in t)>1:
                j,k=t;a1,a2=gen(ps[j],au[j]);b1,b2=gen(ps[k],au[k])
                d=min(au[j],au[k])
                expected*=F(gcd(a1*b2-a2*b1,d),d)
                pairs+=1;unequal+=int(expected<F(1,max(au[j],au[k])))
            assert bands[i]==expected
            checks+=1
        changed=Counter(s&outside for s in mask)
        inv=sorted({w for w in bands if w and w<1},reverse=True)
        zero=sum(1<<i for i,t in enumerate(bands) if t==1)
        groups=[sum(1<<i for i,t in enumerate(bands) if t==x) for x in inv]
        scale=F(4,3) if l<=31 else F(1)
        I=F(4,3) if l<=31 else F(2)
        choices=[1+(I-1)*F(i,5) for i in range(6)]
        nv=[];nh=[];nf=[]
        for state in range(N):
            due=[i for i in range(n) if contained(state,i) and top[i]==l]
            x=sum((weight[i] for i in due if len(tags[i])==1),F())
            z=scale*(phi(x)+sum(weight[i] for i in due if len(tags[i])>1))
            def tangent(w):
                u=zero&state;base=w[u];gain=F()
                for y,g in zip(inv,groups):
                    nex=u|(state&g);gain+=y*(w[nex]-w[u]);u=nex
                return base,gain
            a,d=tangent(v)
            # Chord under 1-1/r with coefficient 1/400.
            pen=lambda t:scale*((t-1)/I)**2/400
            nv.append(z+a+max(t*d-pen(t) for t in choices))
            scores=sorted([(h[s&state],count) for s,count in changed.items()],reverse=True)
            nh.append(z+max(cap(scores,t,A*A)-pen(t) for t in choices))
            u,y=tangent(free);nf.append(z+u+I*y)
            assert nh[-1]<=nv[-1]<=nf[-1]
        v,h,free=nv,nh,nf
        for a in range(N):
            for i in range(n):
                if contained(a,i):continue
                x=a|1<<i;assert v[x]>=v[a]
                for j in range(i):
                    if not contained(a,j):
                        y=a|1<<j
                        assert v[x|y]+v[a]>=v[x]+v[y]
                        subsets+=1
    return checks,pairs,unequal,subsets,int(h[-1]<v[-1]),int(v[-1]<free[-1])
def main():
    rng=Random(630193)
    out=[];primes=list(fk.inert_primes(7,3000))
    for c in (1,2,3):
        for q in (7,11,13,17):
            accept=lambda p:active(p,c) and 1<params(p)[-1] and all(l**e<=49 for l,e in fac(params(p)[-1]).items())
            same=[p for p in primes if params(p)[1]==q and accept(p)]
            prev=[p for p in primes if params(p)[1]!=q and params(p)[1]<=17 and accept(p)]
            for _ in range(3):
                ps=rng.sample(same,2)+rng.sample(prev,2)
                out.append(check(c,ps,rng))
    print('panels',len(out),'block checks, paired, unequal, supermodular, strict (real/nested, nested/free)')
    print(*map(sum,zip(*out)))
if __name__=='__main__':main()
