from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
import sys

import numpy as np

X, CORE, SLICE = 2**15, 64*27, 216
SEED = (7, 11, 19, 31, 71)
SCALE = 10**15


def inert(Y):
    return tuple(p for p in range(7,Y+1,4)
                 if all(p%d for d in range(2,isqrt(p)+1)))


P = inert(71)
assert set(SEED) <= set(P)


def order(a,m):
    seen,x,i = {},1%m,0
    while x not in seen:
        seen[x] = i
        x,i = a*x%m,i+1
    return i-seen[x]


DA,DB = order(3,CORE),order(5,CORE)
A = {p:order(3,p) for p in P}
B = {p:order(5,p) for p in P}
a = {p:A[p]//gcd(A[p],DA) for p in P}
b = {p:B[p]//gcd(B[p],DB) for p in P}
GA,GB = gcd(DA,lcm(*A.values())),gcd(DB,lcm(*B.values()))
phases = tuple(product(range(GA),range(GB)))
assert (DA,DB,GA,GB) == (16,144,2,18)


def components(ps):
    remaining = set(ps)
    parts = []
    while remaining:
        block = [min(remaining)]
        remaining.remove(block[0])
        for p in block:
            adj = [q for q in sorted(remaining)
                   if gcd(a[p],a[q])>1 or gcd(b[p],b[q])>1]
            block.extend(adj)
            remaining.difference_update(adj)
        parts.append(tuple(sorted(block)))
    return tuple(parts)


COMP = components(P)
print("rows and components",P,
      [(c,lcm(*(a[p] for p in c)),lcm(*(b[p] for p in c))) for c in COMP])


def norm_counts(m):
    squares = [j*j%m for j in range(m)]
    return Counter((x+y)%m for x in squares for y in squares)


n64,n27 = norm_counts(64),norm_counts(27)
wm = [n64[t%64]*n27[t%27] for t in range(CORE)]
assert sum(wm) == CORE**2
core_labels = [(i%GA*GB+j%GB,
                (pow(3,i+DA,CORE)+pow(5,j,CORE))%CORE)
               for i in range(DA) for j in range(DB)]


@lru_cache(None)
def weights(n):
    z = [0]*len(phases)
    for j,s in core_labels:
        z[j] += wm[(n-s)%CORE]
    return tuple(F(w,CORE*DA*DB) for w in z)


def labels(ps):
    da = lcm(*(a[p] for p in ps))
    db = lcm(*(b[p] for p in ps))
    assert da*db*prod(p+1 for p in ps) < 2**63
    rows = {}
    for p in ps:
        x = np.array([pow(3,DA*(u%a[p]),p) for u in range(da)],dtype=np.int64)
        y = np.array([pow(5,DB*(v%b[p]),p) for v in range(db)],dtype=np.int64)
        aa = np.outer([pow(3,i,p) for i,j in phases],x)
        bb = np.outer([pow(5,j,p) for i,j in phases],y)
        rows[p] = (aa[:,:,None]+bb[:,None,:])%p
    return da*db,rows


def block_exact(n,data):
    count,rows = data
    w = np.ones_like(next(iter(rows.values())))
    for p,row in rows.items():
        w *= p+1-p*(row==n%p)
    den = count*prod(rows)
    return [F(int(v),den) for v in w.sum(axis=(1,2),dtype=np.int64)]


def moment_tables(ps):
    d,rows = labels(ps)
    m = prod(ps)
    address = np.zeros_like(next(iter(rows.values())))
    for p,row in rows.items():
        c = m//p
        address += c*pow(c,-1,p)*row
    address %= m
    return m,d,[Counter(map(int,z.ravel())) for z in address]


def event_moments(n,data):
    m,d,tables = data
    return [F(t[n%m],d) for t in tables]


def max_forest(nodes,edge_weights):
    parent = {p:p for p in nodes}

    def root(p):
        while parent[p]!=p:
            p = parent[p]
        return p

    value = 0
    for (p,s),w in sorted(edge_weights.items(),
                          key=lambda row:row[1],reverse=True):
        a,b = root(p),root(s)
        if a != b:
            parent[a] = b
            value += w
    return value


CENTRAL = COMP[0]
SINGLES = {p:moment_tables((p,)) for p in CENTRAL}
PAIRS = {s:moment_tables(s) for s in combinations(CENTRAL,2)}
PLUS = prod(1+F(1,p) for p in CENTRAL)
ALPHA = {p:F(p,p+1) for p in CENTRAL}
DETAIL = {c:labels(c) for c in COMP}
OLD = {c:labels(c) for c in components(SEED)}


def profile(n):
    W = weights(n%CORE)
    fixed = [1]*len(phases)
    for c in COMP[1:]:
        fixed = [x*y for x,y in zip(fixed,block_exact(n,DETAIL[c]))]
    W = [x*y for x,y in zip(W,fixed)]
    central = block_exact(n,DETAIL[CENTRAL])
    hits = {p:event_moments(n,d) for p,d in SINGLES.items()}
    pairs = {s:event_moments(n,d) for s,d in PAIRS.items()}
    l0=l1=u=h=F(0)
    for i,w in enumerate(W):
        first = {p:ALPHA[p]*v[i] for p,v in hits.items()}
        second = {(p,q):ALPHA[p]*ALPHA[q]*v[i] for (p,q),v in pairs.items()}
        r = 1-sum(first.values())
        L0 = PLUS*max(0,r)
        L1 = PLUS*max(0,r+max_forest(CENTRAL,second))
        U = PLUS*min(1-max(first.values()),r+sum(second.values()))
        assert L0 <= L1 <= central[i] <= U
        l0 += w*L0
        l1 += w*L1
        u += w*U
        h += w*central[i]

    old = [1]*len(phases)
    for d in OLD.values():
        old = [x*y for x,y in zip(old,block_exact(n,d))]
    return l0,l1,u,h,sum(x*y for x,y in zip(old,weights(n%CORE)))


def powers(a):
    x = 1
    while x <= 2*X:
        yield x
        x *= a


def gaussian(ns):
    r = [0]*(2*X+1)
    for a in range(isqrt(2*X)+1):
        for b in range(isqrt(2*X-a*a)+1):
            r[a*a+b*b] += (1+(a!=0))*(1+(b!=0))
    labels = Counter(a+b for a in powers(3) for b in powers(5) if a+b<=2*X)
    return [sum(w*r[n-s] for s,w in labels.items() if n>=s) for n in ns]


def logbounds(a):
    z = F(a-1,a+1)
    v = 2*sum(z**(2*j+1)/(2*j+1) for j in range(50))
    return v,v+2*z**101/(101*(1-z*z))


def at(a):
    v = sum(F((-1)**j,(2*j+1)*a**(2*j+1)) for j in range(40))
    return v,v+F(1,81*a**81)


lo,hi = logbounds(2)
c,d = logbounds(3)
e,f = logbounds(5)
U0,U1 = c*e/(15*hi)**2,d*f/(15*lo)**2
a0,a1 = at(5)
b0,b1 = at(239)
P0,P1 = 16*a0-4*b1,16*a1-4*b0


def out(l,h):
    return (l*SCALE).__floor__(),(h*SCALE).__ceil__()


def error(G,L,U):
    lo=hi=F(0)
    for g,l,h in zip(G,L,U):
        a,b = U0*g-P1*h,U1*g-P0*l
        lo += 0 if a<=0<=b else min(a*a,b*b)
        hi += max(a*a,b*b)
    return out(lo/len(G),hi/len(G))


ns = range(X+1+(11-X-1)%SLICE,2*X+1,SLICE)
G = gaussian(ns)
l0,l1,u,h,old = map(list,zip(*(profile(n) for n in ns)))
print("X, N, raw G2, q71",X,len(G),sum(g*g for g in G),CORE*prod(P))
print("strict forest improvements, changed seed controls",
      sum(x<y for x,y in zip(l0,l1)),sum(x!=y for x,y in zip(h,old)))
print("D x1e15, union / forest / exact:",
      error(G,l0,u),error(G,l1,u),error(G,h,h))
for tau in (F(1,2),F(3,4)):
    print("threshold and actual profile low counts:",tau,
          sum(x<=tau for x in l0),sum(x<=tau for x in l1),sum(x<=tau for x in h))
mean = sum(g*x for g,x in zip(G,h))/len(G)
print("actual GH x1e15:",out(mean,mean))

q = CORE*prod(inert(35801))
if hasattr(sys,"set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
print("full inert prime count and q/216 digits",len(inert(35801)),len(str(q//216)))
cw = norm_counts(216)
totals = Counter(sum(cw[(r-pow(3,c+2,216)-pow(5,d,216))%216]
                     for c in range(2) for d in range(18)) for r in range(216))
assert totals == {10368:72,6480:72,4536:36,8424:36}
print("216 integer kernel weight sums",sorted(totals.items()))

# Independent joint enumeration across the first two components.
n = ns[0]
ps = COMP[0]+COMP[1]
left,right = 3465,385
assert left*right*prod(p+1 for p in ps)<2**63
z = np.ones((left,right),dtype=np.int64)
for p in ps:
    x = np.array([pow(3,16*u,p) for u in range(left)],dtype=np.int64)
    y = np.array([pow(5,144*v,p) for v in range(right)],dtype=np.int64)
    z *= p+1-p*((x[:,None]+y[None,:])%p==n%p)
dense = F(int(z.sum()),left*right*prod(ps))
assert dense == prod(block_exact(n,DETAIL[c])[0] for c in COMP[:2])
print("dense two-component check",n,dense)

tau = F(3,4)
for lower in (l0,l1):
    count = sum(x<=tau for x in lower)
    dplus = F(error(G,lower,u)[1],SCALE)
    bound = F(count,len(G))+dplus/(P0**2*tau**2)
    print("TV-free zero bound ceiling x1e15",out(0,bound)[1])
