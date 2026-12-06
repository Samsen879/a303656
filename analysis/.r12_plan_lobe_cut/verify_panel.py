from math import gcd, prod
from plan88 import path, extract, optimize, literal, greedy
from cut87 import arith, join, vp, GM
from window77 import panel

def blocks(P,k):
    return tuple(tuple(j for j in range(k) if C>>j&1) for C in P)

A,B,Q,w = path()
r,e,_ = extract(A,B,Q,w)
for c,h,S in (optimize(r,e,2),greedy(r,e,2)):
    z,t,_ = join(A,B,Q,w,blocks(S,len(Q)))
    assert (z,t[5],len(t[4]))==(78,c,h)
print('path R87 PASS profiles 27 and 39, cap 78')

R = panel()
assert len(R)==8059 and all(R[p][0]==m for p,m in GM.items())
for n,P,exposure,expected,cap in (
    (55511151231259980715147636353293616712,(71,23,967,167,53),
     {71:2,23:2,967:1,167:1,53:1},((6,0),(6,0)),58),
    (55511151231259980715146697567373467712,(23,43,199,179,53),
     {23:2,43:2,199:1,179:1,53:1},((9,0),(3,1)),29),
):
    F,rs,(A,B,*Q),K,hit = arith(n,P)
    w = (tuple(range(1,len(F)+1)) if P[0]==71 else
         (2,6,2,5,1,3,3,6,5,6,3,6,1,3,1,3,4,1,4,5,5,6,1))
    V = prod(rs)
    remaining = set(R)-GM.keys()
    g = gcd(V,prod(remaining))
    assert {p:vp(V,p) for p in remaining if g%p==0}==exposure
    assert hit=={i for i,v in enumerate(rs) if any(v%m==0 for m,_,_ in R.values())}
    assert Q[-1]=={None:set()} and sum(vp(v,53) for v in rs)==1
    if P[0]==71:
        assert len(F)-len(hit)==19 and 3 not in R and all(vp(v,3)==1 for v in rs)
    assert max(literal(A,B,Q,w).values())==cap
    r,e,_ = extract(A,B,Q,w)
    for b,val in enumerate(expected):
        c,h,S = optimize(r,e,b)
        z,t,_ = join(A,B,Q,w,blocks(S,len(Q)))
        assert (c,h)==val and (z,t[5],len(t[4]))==(cap,c,h)
    print('8059-row PASS',n,expected,'cap',cap)
