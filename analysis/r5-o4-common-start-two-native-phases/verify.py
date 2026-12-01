from bisect import bisect_right
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt,lcm

lo,hi,h0,h1=57701705,58737601,215444,230000
ps=(13,17,29)
den=3*lcm(*(p+1 for p in ps))
pr=[p for p in range(2,isqrt(hi+h1+24)+1) if all(p%d for d in range(2,isqrt(p)+1))]
@lru_cache(None)
def w(n):
    out=F(1)
    for p in pr:
        if p*p>n: break
        e=0
        while n%p==0:n//=p;e+=1
        if e and p%4==1:
            out*=e+1
            if p==5:out*=F(1,3)
        if p%4==3 and e%2:return F(0)
    if n>1:
        if n%4==3:return F(0)
        if n%4==1:out*=2
    return out

def data(alpha):
    ms=[];S=[0];C=[0]
    for m in range(lo+1+(alpha-lo-1)%216,hi+h1+1,216):
        W=w(m)*w(m+24)
        if W==0: continue
        k=sum(w((m+s)//p)*w(m+24-s) for s in (0,24) for p in ps if (m+s)%p==0)
        k-=sum(2*W/F(p+1) for p in ps)
        assert (W*den).denominator==(k*den).denominator==1
        ms.append(m);S.append(S[-1]+int(W*den));C.append(C[-1]+int(k*den))
    return ms,S,C
D={a:data(a) for a in (73,181)}
def at(a,z,only=False):
    ms,S,C=D[a]
    l=bisect_right(ms,z)
    u=bisect_right(ms,z+h0)
    v=(u if only else bisect_right(ms,z+h1))
    best=F(-1)
    for i in range(u,v+1):
        val=F(C[i]-C[l],S[i]-S[l])
        if val>best:best=val
    return best,u-l
events={lo,58176001}
for ms,S,C in D.values():
    for m in ms:
        for e in (m,m-h0,m-h1):
            if lo<=e<hi:events.add(e)
t0,t1=F(9,5000),F(1)
low={73:10**9,181:10**9}
one={73:False,181:False}
for z in sorted(events):
    p,u=at(73,z);q,v=at(181,z)
    low[73]=min(low[73],u);low[181]=min(low[181],v)
    one[73]|=p<=t0;one[181]|=q<=t0
    t1=min(t1,max(p,q))
assert t1==F(1066,563535)>t0 and low=={73:191,181:196} and all(one.values())
assert all(at(a,lo,True)[0]<=t0 for a in (73,181))
print(len(events),t1,low)
