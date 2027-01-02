"""Here: OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -I -B code/countcover.py solve 236 30
Verify: python3 -I -B -S code/countcover.py verify code/receipts/countcover.txt
"""
import sys
from pathlib import Path
from math import comb,ceil
from time import process_time
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bycount import (G,S,top,limits,maxmean,counts,costs,price_cap,
                       support,money,data,series)
Z=1<<64
def columns(B,u):
    L,_,A=limits()
    v=u+8
    for a,b in support(B,v):
        t=[u+k for k in (0,1,2,3,4,5,6,8,-2,-4,-8,-16,-28,-40) if L[a]+A[b]<(u+k)*G]
        if price_cap(B,a,b)<=v*G:t.append(0)
        if t:yield a,b,t
def test(B,H1,u,obj,compact=False):
    # All inequalities are checked on the integer data, including the worst ratio.
    assert 18<=B<=48 and 36<=u<=116 and 0<H1<=390*G
    for (a,b,t),w in obj.items():
        assert 0<=a<=10 and 0<=b<=23 and w>0 and 0<=t<=u+8
        if not t:assert price_cap(B,a,b)<=(u+8)*G
    p,q=1,0
    active=counts(H1)
    for m,n in active:
        e=max(1,m)*max(1,n)*G
        v=0
        for (a,b,t),w in obj.items():
            if a>m or b>n:continue
            if t:
                x,y=maxmean(B,H1,m,n,a,b)
                assert G*y==e
                f=max(0,t*e-x)
            else:f=e
            v+=comb(m,a)*comb(n,b)*w*f
        assert v>0
        den=e*(4**m)*(2**n)*Z
        num=v*(3**m)
        if q==0 or num*q<p*den:p,q=num,den
    assert p*10>=q
    # Scale to 2^-64 before reuse.
    r={k:top(v*q,p) for k,v in obj.items()}
    if not compact:
        p1,q1,_=test(B,H1,u,r,True)
        assert p1>=q1
    return p,q,r
def solve(B,H1,u,r,H,E,method=costs):
    import numpy as np
    from scipy.optimize import linprog
    import scipy.sparse as sp
    active=counts(H1)
    vals=[];cost=[];keys=[]
    for a,b,ts in columns(B,u):
        wa=list(method(B,u,r,H,E,a,b,ts))
        vs=[];xs=[]
        for m,n in active:
            if a<=m and b<=n:
                x,y=maxmean(B,H1,m,n,a,b)
                xs.append(x/(G*y))
                vs.append(comb(m,a)*comb(n,b)*(3**m)/(4**m*2**n))
            else:vs.append(0.0);xs.append(1e5)
        z=np.array(vs);k=np.array(xs)
        for t,w in zip(ts,wa,strict=True):
            row=z*np.maximum(0,t-k) if t else z
            if not row.max() or min(w)<=0:continue
            keys.append((a,b,t))
            vals.append(row)
            cost.append([g/S**2 for g in w])
    v=np.asarray(vals).T
    out=[]
    for money1 in np.array(cost).T:
        c=np.maximum(money1,v.max(axis=0)*1e-5)
        fit=linprog(np.ones(len(c)),A_ub=sp.csc_matrix(-(v/c)),b_ub=-np.ones(len(active)),
                    method='highs-ds',options={'time_limit':30.0})
        if not fit.success:
            # Fall back when the simplex solver returns Unknown. Exact test
            # and the independent integer auditor still check every weight.
            print('retry IPM',B,H1,u,fit.message,file=sys.stderr,flush=True)
            fit=linprog(np.ones(len(c)),A_ub=sp.csc_matrix(-(v/c)),b_ub=-np.ones(len(active)),
                        method='highs-ipm',options={'time_limit':30.0,'presolve':False})
        assert fit.success,fit.message
        w=np.maximum(fit.x,0)/c
        d={k:ceil(Z*x) for k,x in zip(keys,w) if x>0}
        p,q,obj=test(B,H1,u,d)
        out.append(obj)
    return out
def debit(B,u,r,H,E,pair,method=costs):
    # independence of signed and unsigned columns
    by={}
    for a,b,t in set(pair[0])|set(pair[1]):
        by.setdefault((a,b),[]).append(t)
    c=[0,0]
    for (a,b),ts in by.items():
        for t,w in zip(ts,method(B,u,r,H,E,a,b,ts),strict=True):
            assert 0<=w[0]<=w[1]<=2*w[0]
            for i in range(2):c[i]+=w[i]*pair[i].get((a,b,t),0)
    y,x=[top(v,S*Z) for v in c]
    # Each of the actual signed or unsigned sums is <= its bound.
    # The signed formula without signs is at most twice its value.
    return min(x,2*y),min(x,y)
def encode(d):
    return ' '.join(f'{a},{b},{t},{w}' for (a,b,t),w in sorted(d.items()))
def decode(s):
    d={}
    for v in s.split():
        a,b,t,w=map(int,v.split(','))
        assert (a,b,t) not in d
        d[a,b,t]=w
    return d
def emit(j,l,B):
    u,r,H,E=money(j,l,B)
    H1=j*G-l
    pair=solve(B,H1,u,r,H,E)
    print('count',j,l,B,H1,u,r,H,E)
    print(encode(pair[0]))
    print(encode(pair[1]))
    print('price',*debit(B,u,r,H,E,pair),flush=True)
def read(path):
    with Path(path).open() as f:
        for line in f:
            assert line.startswith('count ')
            j,l,B,H1,u,r,H,E=map(int,line.split()[1:])
            assert j*G-l==H1 and (u,r,H,E)==money(j,l,B)
            pair=[decode(next(f)),decode(next(f))]
            for d in pair:
                p,q,_=test(B,H1,u,d,True)
                assert p>=q>0
            x,y=debit(B,u,r,H,E,pair)
            assert next(f).split()==['price',str(x),str(y)]
            yield (j,l,B),(x,y),pair
if __name__=='__main__':
    if sys.argv[1]=='solve':
        for j,B in zip(*[iter(map(int,sys.argv[2:]))]*2,strict=True):
            emit(j,(6 if B<=26 else 7 if B<=36 else 9)*G,B)
            print('after',j,B,'cpu',round(process_time(),2),file=sys.stderr)
    elif sys.argv[1]=='verify':
        for path in sys.argv[2:]:
            for (j,l,B),(x,y),pair in read(path):
                print(j,l,B,len(counts(j*G-l)),len(pair[0]),len(pair[1]),
                      'free/signed x1e6',*(top(v*10**6,S) for v in (x,y)),flush=True)
    else:raise ValueError('command')
