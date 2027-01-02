"""Here: python3 -I -B -S code/zeromasktest.py | cmp - code/receipts/zeromasktest.txt"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
import maskfast as fast
import zeromask as z
from zeromask import S,raycap,sc

def cost(a,h,n,d,x):
    total=sum(n)
    m=sum(x)
    assert d*total<=m<=total
    q=F(1,1-d)
    k=q/(4*d)
    return k*(sum(v*b for v,b in zip(x,a))/total)**2+q*(
        sum(F(v*b,total) for v,b in zip(n,h))-d*sum(v*b for v,b in zip(x,h))/m)

def vertices(n,d):
    req=sum(n)*d
    for flags in product((0,1),repeat=len(n)):
        x=[F(v*b) for v,b in zip(n,flags)]
        if sum(x)>=req:
            yield tuple(x)
        else:
            missing=req-sum(x)
            for j,v in enumerate(n):
                if not x[j] and v>missing:
                    x[j]=missing
                    yield tuple(x)
                    x[j]=F(0)

def ordered(a,h,n,d):
    e=F(1,2*d*d)
    points={F(0),e}
    for i in range(len(a)):
        for j in range(i):
            if a[i]==a[j]:continue
            b=F(h[i]-h[j],a[i]-a[j])
            if 0<b<e:points.add(b)
    sequence=sorted(points)
    points.update((v+w)/2 for v,w in zip(sequence,sequence[1:]))
    req=sum(n)*d
    out=set()
    for l in sorted(points):
        x=[F(0)]*len(n)
        for i in sorted(range(len(a)),key=lambda j:h[j]-l*a[j]):
            if sum(x)<req<sum(x)+n[i]:
                x[i]=req-sum(x)
                out.add(tuple(x))
            x[i]=F(n[i])
            if sum(x)>=req:out.add(tuple(x))
    return out

def decompose(n,d,x):
    req=sum(n)*d
    js=[i for i,m in enumerate(n) if 0<x[i]<m]
    if not js or (len(js)==1 and sum(x)==req):
        return {tuple(x):F(1)}
    i=js[0]
    u=x.copy()
    v=x.copy()
    if sum(x)>req:
        b=min(x[i],sum(x)-req); c=n[i]-x[i]
    else:
        j=js[1]
        b=min(x[i],n[j]-x[j]); c=min(n[i]-x[i],x[j])
        u[j]+=b
        v[j]-=c
    u[i]-=b
    v[i]+=c
    assert min(b,c)>0
    ans=Counter()
    for y,r in [(u,c/(b+c)),(v,b/(b+c))]:
        for k,t in decompose(n,d,y).items():ans[k]+=r*t
    return ans

def verify():
    rnd=Random(5662)
    for i in range(12000):
        q=(3,37)[i%2]
        D=Counter()
        for j in range(rnd.randint(1,16)):
            h=rnd.randrange(20)*S//13
            D[bool(rnd.randrange(2)),h]+=rnd.randrange(1,600)
        a=z.optimized(D,q);b=z.upper(D,q);c=z.quantile(D,q)
        assert a==b and a<=c<=z.free(D,q)+1
    print('binary price tables',i+1)
    stats=Counter()
    for i in range(800):
        n=[rnd.randrange(1,20) for j in range(rnd.randrange(1,8))]
        d=(F(1,4),F(1,2))[i%2]
        a=[F(rnd.randrange(10),9) if i%4>=2 else F(rnd.randrange(2)) for _ in n]
        h=[F(rnd.randrange(23),16) for _ in n]
        V=set(vertices(n,d))
        U=ordered(a,h,n,d)
        assert U<=V
        result=max(cost(a,h,n,d,x) for x in V)
        assert result==max(cost(a,h,n,d,x) for x in U)
        if i%4<2:
            D=Counter()
            for t,v,p in zip(n,a,h):D[bool(v),int(S*p)]+=t
            assert ceil(result*S)==z.optimized(D,(3,37)[i%2])
        x=[F(t*rnd.randrange(6),5) for t in n]
        if sum(x)<d*sum(n):
            b=(d*sum(n)-sum(x))/(sum(n)-sum(x))
            x=[v+b*(t-v) for t,v in zip(n,x)]
        beta=decompose(n,d,x)
        assert set(beta)<=V
        gamma={k:w*sum(k)/sum(x) for k,w in beta.items()}
        assert sum(gamma.values())==sum(beta.values())==1
        for j,t in enumerate(n):
            assert sum(gamma[k]*k[j]/sum(k) for k in beta)==x[j]/sum(x)
            if x[j]==t:assert all(k[j]==t for k in beta)
        assert cost(a,h,n,d,x)<=result
        stats['vertices']+=len(V)
        stats['ordered']+=len(U)
        stats['used']+=len(beta)
    print('rational price tables',i+1,dict(sorted(stats.items())))
    ps=[p for p in range(7,1200,4) if sc.fk.is_prime(p) and sc.fk.is_inert(p)
        and sc.params(p)[1]<=41]
    checks=points=0
    for q in sorted({sc.params(p)[1] for p in ps}):
        test=[p for p in ps if sc.params(p)[1]>=q and raycap.h(p,q)<=81]
        b=max(raycap.h(p,q) for p in test)
        actual=Counter()
        for x,y in product(range(b),repeat=2):
            mask=sum(1<<j for j,p in enumerate(test) if raycap.local(p,q,x,y))
            actual[mask]+=1
        assert actual==z.signatures(test,q)
        checks+=1
        points+=b*b
        seg,last,N=fast.index(actual)
        assert N==b*b
        for i in range(180):
            j=rnd.getrandbits(len(test));r=rnd.getrandbits(len(test))
            expected=Counter()
            for t,m in actual.items():expected[bool(t&r&j),t&r&~j]+=m
            assert seg(j,r)==expected and last(r)==sum(m for t,m in actual.items() if t&r)
    assert 41 in {sc.params(p)[1] for p in ps}
    print('true primes',len(ps),'top groups',checks,'current points',points,'masks',checks*180)
    for i in range(96):
        c=i%4
        active=[p for p in ps if sc.active(p,c)]
        sub=tuple(rnd.sample(active,min(len(active),rnd.randint(2,10))))
        u,w,v=fast.compute(sub)
        assert (u,v)==z.compute(sub)
        assert u<=w and w<=v+2*checks
    print('panels',i+1,'PASS')
if __name__=='__main__':verify()
