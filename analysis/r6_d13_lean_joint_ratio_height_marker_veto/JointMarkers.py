"""Replay beside the six files in the original ratio-prune archive."""
from functools import cache
from math import isqrt
from collections import Counter
from replay import a, d0, A, S, B, E, div, crt, expected
from prune import local_mask, phase_numerators, label

PANEL = ((73, 1, 6), (5501, 4, 22))


@cache
def roots(p):
    out = {}
    for z in range(p):
        out.setdefault(z*z % p, []).append(z)
    return out


def rows(p, i):
    return [(pow(3,e,p*p),expected(i,j)) for j,e in enumerate(E,1)]


def oracle(P,Q,p,i):
    """Independent unit oracle, lifting sqrt(169*U²-PQ), not X*Y."""
    q = p*p
    M = P*Q % q
    assert M % p and (169-M)%p
    rs = roots(p).get((169-M)%p,())
    bare, ratio = set(), set()
    for u in (1,p-1):
        for U in range(u,q,p):
            if any(label(U*U-H,p) != k for H,k in rows(p,i)):
                continue
            delta = 169*U*U-M
            for r in rs:
                g = r+p*(div(delta-r*r,p)*pow(2*r,-1,p)%p)
                X,Y = (13*U+g)%q,(13*U-g)%q
                bare.add((X,Y))
                if P*X%p in roots(p) and Q*Y%p in roots(p):
                    ratio.add((X,Y,U))
    assert bare == set(local_mask(P,Q,p,rows(p,i),with_ratio=False))
    assert {(X,Y) for X,Y,_ in ratio} == set(local_mask(P,Q,p,rows(p,i)))
    return len(bare),ratio


x0,d,t = div(a,47749)*11227,d0,div(S,d0)
K0,V = div(A,x0),isqrt(2*B*B+25)
Z2 = 169*9*x0*d-div(K0,9)*t
assert Z2>0 and (13*B)**2+Z2*Z2 > (13*V)**2
# Xstock increases and Kstock decreases, so every integer j>=2 is out.

phase = ((169,18837,731),(4225,39741,1691))
want = (((276,0),(21988,10994)),((276,138),(21988,0)))
m0 = 64896
sq = {r*r % m0 for r in range(m0)}
for j in (0,1):
    x,K = x0*3**j,div(K0,3**j)
    P,Q = (13*x)**2+t*t,(13*d)**2+K*K
    M,I,T = P*Q,2*(K*t-169*x*d),13*x*d
    assert (13*B)**2 < M <= (13*V)**2
    r,s,u = phase[j]
    assert (r*s-M)%m0==(r+s-26*u)%m0==0
    assert (u%64,u%3)==(27,2) and T%13==0
    assert all(z%338==0 for pair in phase_numerators(r,s,I,T) for z in pair)
    assert P*r%m0 in sq and Q*s%m0 in sq
    for k,(p,i,_) in enumerate(PANEL):
        n,live = oracle(P,Q,p,i)
        assert (n,len(live)) == want[j][k]
        if live:
            q=p*p
            X,Y,U = (crt(c,(m0,q)) for c in zip(phase[j],min(live)))
            assert (X*Y-M)%(m0*q)==(X+Y-26*U)%(m0*q)==0
            assert all(z%338==0 for pair in phase_numerators(X,Y,I,T) for z in pair)
            assert (U%64,U%3)==(27,2)
    print("height-admissible j",j,"exact counts",want[j])


def robust(v,p):
    PP=(169*v+(S%p)**2)%p
    QQ=(169*v+(A%p)**2)*pow(v,-1,p)%p
    return bool(PP*QQ%p) and any(
        g!=0 and PP*(13+g)%p in roots(p) and QQ*(13-g)%p in roots(p)
        for g in roots(p).get((169-PP*QQ)%p,())
    )


hist = {
    73: {0:3,1:6,2:2,3:1},
    5501: {3:2,4:2,5:4,6:10,7:34,8:90,9:52,10:42,11:14},
}
period = []
for p,i,n in PANEL:
    assert min(j for j in range(1,n+1) if pow(9,j,p)==1)==n
    assert all(p%d for d in range(2,isqrt(p)+1)) and -1%p in roots(p)
    hs=rows(p,i)
    assert all((H%p==1)==(k==1) for H,k in hs)
    assert len({H for H,k in hs if k==1})==4
    remaining=set(roots(p))-{0}
    cnt=Counter()
    while remaining:
        v=min(remaining)
        orbit={v*pow(81,j,p)%p for j in range(n//2)}
        remaining-=orbit
        cnt[sum(robust(v,p) for v in orbit)]+=1
    assert dict(cnt)==hist[p]
    v=pow(x0*d,2,p)
    period.append({j for j in range(n) if robust(v*pow(9,j,p)%p,p)})
joint=[j for j in range(66) if j%6 in period[0] and j%22 in period[1]]
assert len(joint)==sum((a-b)%2==0 for a in period[0] for b in period[1])
assert joint and min(joint)>=2
print("robust periods",*[sorted(s) for s in period],"joint",joint)
