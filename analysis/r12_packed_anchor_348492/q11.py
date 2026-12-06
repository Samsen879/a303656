from functools import cache
"""Exact q=11 three-row cap, for the direct phase (1,3)."""
from collections import Counter, defaultdict
from itertools import product
from fractions import Fraction as F
from math import prod

def cap11(c=1,d=3):
    p=2663
    n=1331
    z=11
    X=[pow(3,c+2*x,p) for x in range(n)]
    Y=[pow(5,d+18*y,p) for y in range(n)]
    H=[Counter() for _ in range(p)]
    for x,u in enumerate(X):
        for y,v in enumerate(Y):
            H[(u+v)%p][(x%z)*z+y%z]+=1
    top=max(sum(h.values()) for h in H)
    def masks(p):
        h=defaultdict(int)
        for x,y in product(range(z),repeat=2):
            t=(pow(3,c+2*x,p)+pow(5,d+18*y,p))%p
            h[t]|=1<<(x*z+y)
        return h
    A,B=map(masks,(23,67))
    M=max((a|b).bit_count() for a,b in product(A.values(),B.values()))
    assert top<n*n//(z*z)
    unions={a|b for a,b in product(A.values(),B.values()) if (a|b).bit_count()==M}
    extras=[]
    ordered=sorted(((sum(h.values()),t) for t,h in enumerate(H)),reverse=True)
    for m in unions:
        k=0
        for n0,t in ordered:
            if n0<=k:break
            k=max(k,sum(v for j,v in H[t].items() if not (m>>j)&1))
        extras.append(k)
    return (M,top,max(extras),len(unions)),F(M*n*n//(z*z)+max(extras),n*n)

if __name__=='__main__': print(cap11())

@cache
def block11(c=1,d=3):
    base=11
    size=1331**2
    def profile(p,n):
        X=[pow(3,c+2*x,p) for x in range(n)]
        Y=[pow(5,d+18*y,p) for y in range(n)]
        H=[Counter() for _ in range(p)]
        for x,u in enumerate(X):
            for y,v in enumerate(Y):
                H[(u+v)%p][(x%base)*base+y%base]+=1
        return H
    def mask(h):
        return sum(1<<j for j in h)
    A=[mask(h) for h in profile(23,11)]
    B=[mask(h) for h in profile(67,11)]
    M=max((a|b).bit_count() for a,b in product(A,B))
    unions={a|b for a,b in product(A,B) if (a|b).bit_count()==M}
    H=[(profile(p,n),size//(n*n)) for p,n in ((727,121),(2179,121),(2663,1331))]
    marg=sum(max(sum(h.values()) for h in hints)*w for hints,w in H)
    assert marg<size//base**2
    def rest(m,hints):
        return max(sum(v for j,v in h.items() if not (m>>j)&1) for h in hints)
    bonus=max(sum(rest(m,hints)*w for hints,w in H) for m in unions)
    assert (M,len(unions),marg,bonus)==(15,8,6292,bonus)
    return (M,len(unions),marg,bonus),F(M*size//base**2+bonus,size)

if __name__=='__main__': print(block11())
