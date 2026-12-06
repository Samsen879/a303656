"""Exact two- and three-rectangle CRT Pareto frontier for the native 51 rows."""
from math import gcd,lcm
from functools import lru_cache
from native_core import core

ROWS=tuple(core(12251))
N=len(ROWS)
assert N==51 and not core(12250)
FULL=(1<<N)-1

@lru_cache(None)
def period(mask):
    if not mask:return (1,1)
    b=mask&-mask
    a,c=period(mask^b)
    _,x,y=ROWS[b.bit_length()-1]
    return lcm(a,x),lcm(c,y)

@lru_cache(None)
def saturating_mask(key):
    a,b=key
    return sum((1<<i) for i,(_,x,y) in enumerate(ROWS) if a%x==0 and b%y==0)

@lru_cache(None)
def closures(mask):
    assert mask
    hit={(1,1)}
    while mask:
        b=mask&-mask;mask^=b
        _,a,c=ROWS[b.bit_length()-1]
        hit|={(lcm(a,x),lcm(c,y)) for x,y in hit}
    return tuple(sorted(hit-{(1,1)}))

def areas(P):
    sx=sy=1
    for i,(a,b) in enumerate(P):
        for c,d in P[:i]:
            sx=lcm(sx,gcd(a,c));sy=lcm(sy,gcd(b,d))
    return max(a*b for a,b in P),sx*sy

def rowids(mask):
    return tuple(p for i,(p,*_) in enumerate(ROWS) if mask>>i&1)

def optimize():
    C=closures(FULL)
    assert len(C)==2023
    assert len(C)-1==2022 # omit the full period
    two={};three={}
    visited=0
    def save(store,P,r):
        a,b=areas(P)
        old=store.get(a)
        v=(b,tuple(sorted(P)),r)
        if old is None or v<old:store[a]=v
    for P in C:
        S=saturating_mask(P)
        A=FULL^S
        if not A:continue
        AP=period(A)
        save(two,(P,AP),(S,A))
        for Q in closures(A):
            T=saturating_mask(Q)&A
            U=A^T
            if not U:continue
            visited+=1
            save(three,(P,Q,period(U)),(S,T,U))
    def frontier(t):
        cutoff=None
        out=[]
        for a,(b,P,parts) in sorted(t.items()):
            if cutoff is None or b<cutoff:
                cutoff=b
                out.append((a,b,P,parts))
        return out
    return frontier(two),frontier(three),visited

if __name__=='__main__':
    two,three,n=optimize()
    print('tested normalized three cuts:',n)
    for k,f in ((2,two),(3,three)):
        print("Normalized strictly",k,"blocks:",len(f))
        for a,b,P,_ in f:print(a,b,P)
    pairs=sorted({(a,b) for a,b,_,_ in two+three})
    combined=[]
    for a,b in pairs:
        if not combined or b<combined[-1][1]:combined.append((a,b))
    assert combined==[
      (102710278125,23057409375),(152178901875,6288384375),
      (456536705625,2096128125),(513551390625,419225625),
      (37283830959375,128334375),(62139718265625,18822375),
      (111851492878125,4753125),(559257464390625,9)]
    print("Exact 2-or-3 partition frontier:",combined)
    lim=513551390625
    best=min((k for k in three if k[0]<lim),key=lambda k:k[1])
    assert not any(k[0]<lim for k in two)
    assert (best[0],best[1],best[2])==(456536705625,2096128125,
                    ((14625,1625),(429975,238875),(2027025,225225)))
    print("PASS narrowest sub-threshold 3-block common area: 2096128125")
