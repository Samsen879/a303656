"""Here: python3 -I -B -S code/allowold.py | cmp - code/receipts/allowold.txt"""
from fractions import Fraction as F
from collections import Counter
from math import gcd
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from controlcheck import cap,phi,contained
from selector import fk,params,active,line,fac
def reward(x,w,s,h):
    c=1+s*(w-1)
    return phi(w*x)/w-s/c*max(0,h-w*x)**2
def maximize(x,w,s,k,I,b,d,res,steps):
    # Lower interpolation of h(r)=1-1/r. Upper cap res on the old-only mass.
    assert I>1 and d>=0
    sig=s/(1+s*(w-1))
    best=None
    for i in range(steps):
        r=1+(I-1)*i/steps
        z=1+(I-1)*(i+1)/steps
        m=1/(r*z);a=1-1/r-1/z
        test=[r,z]
        if s:test.append(min(z,max(r,(res+w*x-a+d/(2*k*sig*m))/m)))
        for h in test:
            v=b+h*d+k*reward(x,w,s,max(0,a+h*m-res))
            if best is None or v>best:best=v
    return best

def scalar():
    cases=attain=0
    for w in [F(1),F(9,8),F(3,2),F(3)]:
        for s in [F(0),F(1,16),F(1,2),F(1)]:
            for a in range(9):
                h=F(a,16)
                prev=F(-10)
                for i in range(21):
                    x=F(i,16)
                    f=reward(x,w,s,h)
                    if w*x<=1:
                        if w==1:t=x
                        elif w*x>=h:t=w*x
                        else:
                            m=w/(w-1);t=(m*x+s*h)/(m-1+s)
                        assert t>=x
                        val=t*t-s*max(0,h-t)**2-(w/(w-1)*(t-x)**2 if w!=1 else 0)
                        assert val==f
                        attain+=1
                    if i>0:
                        assert f-old>=prev
                        prev=f-old
                    old=f
                    for j in range(17):
                        t=F(j,16)
                        if w==1 and x<t:continue
                        z=t*t-s*max(0,h-t)**2
                        if w!=1:z-=w/(w-1)*max(0,t-x)**2
                        assert z<=f
                        cases+=1
    print('pointwise cases, exact attaining',cases,attain)
def check(c,ps,rng):
    q=[params(p)[1] for p in ps]
    r=[params(p)[-1] for p in ps]
    weights=[F(r[i],params(p)[5]) for i,p in enumerate(ps)]
    fs=[{int(p):int(p)**e for p,e in fac(a).items()} for a in r]
    n=len(ps);N=1<<n
    v=[F()]*N;h=v.copy();free=v.copy();linear=v.copy()
    checks=0;subsets=0;early=0
    for l in sorted(set(q).union(*(set(f) for f in fs)),reverse=True):
        au=[f.get(l,1) for f in fs];A=max(au)
        mask=[0]*(A*A);zero=0;groups=Counter()
        for i in range(n):
            if l>=q[i]:continue
            if au[i]==1:
                zero|=1<<i
                for k in range(A*A):mask[k]|=1<<i
            else:
                for k in range(A*A):
                    if (k//A%au[i],k%A%au[i]) in line(ps[i],au[i]):mask[k]|=1<<i
                assert sum(contained(s,i) for s in mask)*au[i]==A*A
                groups[F(1,au[i])]|=1<<i
                checks+=1
        changed=Counter(mask)
        inv=sorted(groups.keys(),reverse=True)
        scale=F(4,3) if l<=31 else F(1)
        I=F(4,3) if l<=31 else F(2)
        choices=[1+(I-1)*F(i,6) for i in range(7)]
        w=rng.choice([F(1),F(5,4),F(2)])
        s=rng.choice([F(1),F(1,2),F(1,8)])
        res=rng.choice([F(0),F(1,24)])
        nv=[];nh=[];nf=[];nl=[]
        for state in range(N):
            x=sum((weights[i] for i in range(n) if contained(state,i) and q[i]==l),F())
            def tangent(a):
                u=zero&state;base=a[u];gain=F()
                for y in inv:
                    nex=u|(state&groups[y]);gain+=y*(a[nex]-a[u]);u=nex
                return base,gain
            a,d=tangent(v)
            nv.append(maximize(x,w,s,scale,I,a,d,res,8))
            a,d=tangent(linear)
            nl.append(maximize(x,w,s,scale,I,a,d,res,1))
            scores=sorted([(h[st&state],count) for st,count in changed.items()],reverse=True)
            nh.append(max(cap(scores,t,A*A)+scale*reward(x,w,s,max(0,1-1/t-res)) for t in choices))
            a,d=tangent(free);nf.append(scale*phi(w*x)/w+a+I*d)
            assert nh[-1]<=nv[-1]<=nl[-1]<=nf[-1]
            early+=int(nv[-1]<nl[-1])
        v,h,free,linear=nv,nh,nf,nl
        for a in range(N):
            for i in range(n):
                if contained(a,i):continue
                x=a|1<<i;assert v[x]>=v[a]
                for j in range(i):
                    if not contained(a,j):
                        y=a|1<<j
                        assert v[x|y]+v[a]>=v[x]+v[y]
                        subsets+=1
    return checks,subsets,int(h[-1]<v[-1]),int(v[-1]<free[-1]),early
def main():
    scalar()
    rng=Random(822683)
    out=[];primes=fk.inert_primes(7,3000)
    for c in (1,2,3):
        for q in (7,11,13,17):
            accept=lambda p:active(p,c) and 1<params(p)[-1] and all(l**e<=49 for l,e in fac(params(p)[-1]).items())
            same=[p for p in primes if params(p)[1]==q and accept(p)]
            prev=[p for p in primes if params(p)[1]!=q and params(p)[1]<=17 and accept(p)]
            for _ in range(3):
                ps=rng.sample(same,2)+rng.sample(prev,2)
                out.append(check(c,ps,rng))
    print('panels',len(out),'block checks, supermodular, strict (real/nested, nested/free), finer states')
    print(*map(sum,zip(*out)))
if __name__=='__main__':main()
