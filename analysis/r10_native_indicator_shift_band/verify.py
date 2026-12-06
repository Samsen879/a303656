from collections import Counter, defaultdict
from fractions import Fraction
from math import isqrt

def powers(a,h):
    out=[]
    j=1
    while j<=h:
        out.append(j)
        j*=a
    return out

def labels(a,b,x):
    return [s+t for s in powers(a,2*x) for t in powers(b,2*x) if s+t<=2*x]

def exact_in_range(L,H,q):
    buckets=defaultdict(Counter)
    for s in L: buckets[s%q][s]+=1
    count=0
    for values in buckets.values():
        S=sorted(values)
        pref=[0]
        for s in S: pref.append(pref[-1]+values[s])
        j=0
        for i,s in enumerate(S):
            j=max(j,i+1)
            while j<len(S) and S[j]-s<=H: j+=1
            count+=values[s]*(pref[j]-pref[i+1])
    return 2*count

def cycle(a,q):
    seen,x={},1%q
    while x not in seen:
        seen[x]=len(seen)
        x=a*x%q
    return tuple(seen)[seen[x]:]

def rho(a,b,q):
    T=Counter((x+y)%q for x in cycle(a,q) for y in cycle(b,q))
    return Fraction(sum(k*k for k in T.values()),sum(T.values())**2)

for a,b,q in [(3,5,24),(7,13,56)]:
    for X in [256,4096]:
        L=labels(a,b,X)
        for H in [1,isqrt(X),X]:
            assert exact_in_range(L,H,q)==sum(
                0<abs(s-t)<=H and (s-t)%q==0 for s in L for t in L)
    assert rho(a,b,q)==Fraction(1,4)
    X=2**512
    L=labels(a,b,X)
    H=isqrt(X)
    all_=exact_in_range(L,2*X,1)
    allq=exact_in_range(L,2*X,q)
    rate=Fraction(exact_in_range(L,H,1),all_)
    rateq=Fraction(exact_in_range(L,H,q),allq)
    assert abs(rate-Fraction(1,16))<Fraction(1,100)
    assert abs(rateq-Fraction(1,16))<Fraction(1,100)
    S=[s+t for s in powers(a,H//4) for t in powers(b,H//4)]
    assert exact_in_range(S,H,q)<=exact_in_range(L,H,q)
    print(a,b,q,len(L),float(rate),float(rateq))

