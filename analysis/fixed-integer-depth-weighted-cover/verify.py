from collections import defaultdict
from itertools import product
from math import prod

H = 2312
assert H == 3**7+5**3

def powers(b):
    x = 1
    while x < H:
        yield x
        x *= b

S = sorted({a+b for a,b in product(powers(3),powers(5)) if a+b<H})
assert len(S)==37
ALL = (1<<len(S))-1

def factor(r):
    d = 2
    while d*d<=r:
        v = 0
        while r%d==0:
            r//=d
            v+=1
        if v:
            yield d,v
        d+=1
    if r>1:
        yield r,1

def requirements(n,h):
    r = n-h
    v = (r&-r).bit_length()-1
    out = {2:v+2} if (r>>v)%4==3 else {}
    out.update({p:v+1 for p,v in factor(r) if p%4==3 and v%2})
    return out

def menus(req):
    levels = defaultdict(dict)
    for i,h in enumerate(S):
        for p,e in req[h].items():
            M = levels[p]
            M[e] = M.get(e,0)|(1<<i)
    out = {}
    for p,D in levels.items():
        mask = 0
        rows = [(0,0)]
        for e,B in sorted(D.items()):
            mask |= B
            rows.append((e,mask))
        out[p] = rows
    return out

def solve(A,cap=None,prune=True):
    P = sorted(A,key=lambda p:(p not in (2,3),-A[p][-1][1].bit_count(),p))
    suffix = [0]*(len(P)+1)
    for i in range(len(P)-1,-1,-1):
        suffix[i] = suffix[i+1]|A[P[i]][-1][1]

    T = {(ALL,0):(1,())}
    sizes = []
    for i,p in enumerate(P):
        U = {}
        for (D,k),(m,rows) in T.items():
            for e,mask in A[p]:
                E = D&~mask
                j = k+int(e>0 and p>=7)
                if (cap is not None and j>cap) or E&~suffix[i+1]:
                    continue
                key = (E,j)
                item = (m*p**e,rows+(((p,e),) if e else ()))
                U[key] = min(item,U.get(key,item))
        if prune:
            T = {}
            for (E,j),item in sorted(U.items(),
                    key=lambda z:(z[1][0],z[0][1],z[0][0].bit_count())):
                if not any(F&E==F and k<=j for F,k in T):
                    T[E,j] = item
        else:
            T = U
        sizes.append(len(T))
    assert all(D==0 for D,k in T)
    return min(T.values(),default=None), (max(sizes),sum(sizes))

def rejects(r,p,e):
    r %= p**e
    if not r:
        return False
    v = 0
    while r%p==0:
        r//=p
        v+=1
    return (e>=v+2 and r%4==3) if p==2 else v%2==1

cases = [
    (610802,69,777,905578537780224,4,(754,8,10,34,82,106)),
    (123313,124,325,94526239615271611152516,6,(2,4,8,32,128,152,248,368)),
    (354074066,7455,17277,11739221923968,4,(754,8,10,126,706,106)),
]
for n,x,y,M,k,anchors in cases:
    assert n==H+x*x+y*y
    req = {h:requirements(n,h) for h in S}
    A = menus(req)

    # Independent lower bound from disjoint prime supports.
    F = [req[h] for h in anchors]
    assert len(set().union(*F))==sum(map(len,F))
    assert prod(min(p**e for p,e in R.items()) for R in F)==M

    best,small = solve(A)
    plain,raw = solve(A,prune=False)
    capped,_ = solve(A,cap=4)
    assert best==plain and best[0]==M
    assert capped==(best if k<=4 else None)
    rows = [(p,e,n%p**e) for p,e in sorted(best[1])]
    assert sum(p>=7 for p,e,a in rows)==k
    assert prod(p**e for p,e,a in rows)==M
    assert all(not rejects(a-H,p,e) for p,e,a in rows)
    assert all(any(rejects(a-h,p,e) for p,e,a in rows) for h in S)
    print(n,M,k,"cap4",capped is not None,"states",raw,small)
    print(rows)

deep = dict(A)
for p in (2,3):
    deep[p] = A[p][-1:]
assert deep[2][0][0]==9 and deep[3][0][0]==4
assert solve(deep)[0][0]==4*M
print("full heads control",4*M)

