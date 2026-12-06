from itertools import combinations, product
from math import prod

H,n = 2312,521749
assert H == 3**7+5**3 and n == H+221**2+686**2

def powers(b):
    v = 1
    while v < H:
        yield v
        v *= b

S = {a+b for a,b in product(powers(3),powers(5)) if a+b < H}
assert len(S)==37

def factor(r):
    d = 2
    while d*d <= r:
        e = 0
        while r%d==0:
            r//=d
            e+=1
        if e:
            yield d,e
        d+=1
    if r>1:
        yield r,1

def requirements(r):
    v = (r&-r).bit_length()-1
    out = {2:v+2} if (r>>v)%4==3 else {}
    out.update({p:e+1 for p,e in factor(r) if p%4==3 and e%2})
    return out

R = {h:requirements(n-h) for h in S}
cost = {h:min(p**e for p,e in T.items()) for h,T in R.items()}
P = set().union(*R.values())
W = {2:4,8:121,28:9,32:49,128:191**2,152:223**2,
     244:81,248:59**2,2192:127**2}
assert set(W)<=S

for p in P:
    for e in {T[p] for T in R.values() if p in T}:
        assert prod(W.get(h,1) for h,T in R.items()
                    if p in T and T[p]<=e) <= p**e
M = prod(W.values())
assert M == 1760990024327552579032164

A = {h for h in S if 2 in R[h]}
B = {h for h in S-A if 3 in R[h]}
D = {8,128,152,248,2192}
groups = [A,B,{32,368}]+[{h} for h in D]
assert set().union(*groups)==S and sum(map(len,groups))==len(S)
assert all(R[x].keys()&R[y].keys() for G in groups
           for x,y in combinations(G,2))
best_disjoint = prod(max(cost[h] for h in G) for G in groups)
anchors = {2,28,32}|D
assert all(not (R[x].keys()&R[y].keys()) for x,y in combinations(anchors,2))
assert prod(cost[h] for h in anchors)==best_disjoint==872040327547663211290276
assert M*361==best_disjoint*729 and M>best_disjoint

def rejects(r,p,e):
    r %= p**e
    if r==0:
        return False
    v = 0
    while r%p==0:
        r//=p
        v+=1
    return (v+2<=e and r%4==3) if p==2 else v%2==1

rows = [(2,2,1),(3,6,514),(7,2,46),(11,2,118),
        (59,2,3080),(127,2,5621),(191,2,11015),(223,2,24459)]
assert len({p for p,e,a in rows})==len(rows)
assert prod(p**e for p,e,a in rows)==M
assert all(n%p**e==a and not rejects(a-H,p,e) for p,e,a in rows)
assert all(any(rejects(a-h,p,e) for p,e,a in rows) for h in S)
print("best disjoint",best_disjoint)
print("dual = optimum",M)
print("target and square coordinates",n,221,686)

