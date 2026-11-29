from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import gcd, isqrt, prod
from sys import argv

def shifts(H):
    def powers(b):
        z = 1
        while z < H:
            yield z
            z *= b
    return [a+b for a,b in product(powers(3),powers(5)) if a+b < H]

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

def inert(p):
    return p%4 == 3 and prime(p)

@lru_cache(None)
def factors(n):
    assert n > 0
    out = []
    d = 2
    while d*d <= n:
        if n%d == 0:
            out.append(d)
            while n%d == 0:
                n //= d
        d += 1
    return tuple(out + ([n] if n > 1 else []))

def gap(D):
    return gcd(*(x-D[0] for x in D[1:]))

def collision_index(F,lo):
    buckets = defaultdict(set)
    for a,b in combinations(F,2):
        for p in factors(abs(a-b)):
            if p >= lo and p%4 == 3:
                buckets[p,a%p].update((a,b))
    return {k:frozenset(v) for k,v in buckets.items()}

def min_pair(D,index,lo,p0,p1):
    if len(D) <= 2:
        return p0*p1,p0,p1
    best = None
    for (p,_),C in index.items():
        if len(D&C) < 2:
            continue
        E = sorted(D-C)
        q = (p0 if p != p0 else p1) if len(E) < 2 else next(
            (q for q in factors(gap(E)) if q >= lo and q%4 == 3 and q != p),
            None)
        if q is not None:
            a,b = sorted((p,q))
            key = (a*b,a,b)
            best = key if best is None else min(best,key)
    return best

def legal(r,p,e):
    r %= p**e
    if r == 0:
        return True
    v = 0
    while r%p == 0:
        r //= p
        v += 1
    return (e-v == 1 or r%4 == 1) if p == 2 else v%2 == 0

def rejected(F,p,e,a):
    return frozenset(h for h in F if not legal(a-h,p,e))

def pareto(T):
    out = {}
    for F,m in sorted(T.items(),key=lambda z:(z[1],-len(z[0]),sorted(z[0]))):
        if not any(F <= G for G in out):
            out[F] = m
    return out

def catalogue(F,H,p,cap,literal=False):
    cheapest = {}
    step = 1 if p == 2 or literal else 2
    e = 1 if literal else 2
    while (q := p**e) <= cap:
        if literal:
            A = range(q)
        elif p == 2:
            A = {(h+3*(q//4))%q for h in F}
        else:
            m = q//p
            digits = {h%m:set() for h in F}
            for h in F|{H}:
                j,r = divmod(h%q,m)
                if r in digits:
                    digits[r].add(j)
            A = set()
            for r,J in digits.items():
                A.update(r+m*j for j in J)
                free = next((j for j in range(p) if j not in J),None)
                if free is not None:
                    A.add(r+m*free)
        for a in A:
            if legal(a-H,p,e):
                G = rejected(F,p,e,a)
                if G:
                    cheapest.setdefault(G,q)
        e += step
    return pareto(cheapest)

def envelope(F,H,head,cap,oracle=False):
    T = {frozenset():1}
    transitions = 0
    for p in head:
        C = catalogue(F,H,p,cap)
        if oracle:
            assert C == catalogue(F,H,p,cap,True)
        U = T.copy()
        for A,m in T.items():
            for B,b in C.items():
                transitions += 1
                if m*b <= cap:
                    AB = A|B
                    U[AB] = min(m*b,U.get(AB,cap+1))
        T = pareto(U)
    return T,transitions

def witness(H,n,x,y,rows,F):
    assert n == H+x*x+y*y
    assert len({p for p,e,a in rows}) == len(rows)
    A = set()
    for p,e,a in rows:
        assert prime(p) and (p == 2 or inert(p))
        assert n%p**e == a and legal(a-H,p,e)
        A.update(rejected(F,p,e,a))
    assert F <= A
    return prod(p**e for p,e,a in rows)

H,M = 268,3415104
assert H == 3**5+5**2
labels = shifts(H)
S = frozenset(labels)
assert (len(labels),len(S),labels.count(28)) == (22,21,2)
F = frozenset((8,26,28,52,134,152,244,248))
assert F <= S
head = (2,3,7)
lo,p0,p1,p2 = 11,11,19,23
assert [p for p in range(lo,p2+1) if inert(p)] == [p0,p1,p2]
assert M < (p0*p1*p2)**2
cap = M//(p0*p1)**2
T,tries = envelope(F,H,head,cap,True)
I = collision_index(F,lo)
counts = []
geometry = []
for A,m in T.items():
    D = F-A
    b = min_pair(D,I,lo,p0,p1)
    assert b is None or m*b[0]**2 > M
    if b is not None:
        geometry.append((m,tuple(sorted(D)),b))
    counts.append(len(D))
assert (cap,len(T),tries,min(counts)) == (78,13,100,3)
assert geometry == [(32,(28,134,152,248),(589,19,31))]
print("two-reserve",cap,len(T),tries,len(I),geometry)

if '--oracle' in argv:
    P = [p for p in range(lo,isqrt(M)//p0+1) if inert(p)]
    raw = ncases = 0
    for p,q in combinations(P,2):
        if (p*q)**2 > M:
            continue
        raw += 1
        for A,m in T.items():
            if m*(p*q)**2 > M:
                continue
            ncases += 1
            D = F-A
            assert not any(all(h%p == a or h%q == b for h in D)
                           for a,b in product({h%p for h in D},{h%q for h in D}))
    print("literal pair oracle",raw,ncases)

D = F-rejected(F,2,5,0)
assert D == {28,134,152,248} and legal(-H,2,5)
assert 32*(11*19)**2 <= M
assert all(32*p*p <= M for p in (19,31))
wrong = ((2,5,0),(19,2,1),(31,2,59))
assert witness(H,3572096,212,1878,wrong,F) == 11101472 > M
print("actual forcing-set price control",11101472,3572096)

single,_ = envelope(S,H,head,M//p0**2)
singles = []
for A,m in single.items():
    D = sorted(S-A)
    assert D
    top = isqrt(M//m)
    P = range(lo,top+1) if len(D) == 1 else factors(gap(D))
    singles.extend((m,tuple(D),p) for p in P if lo <= p <= top and inert(p))
assert (len(single),singles) == (441,[(28224,(6,),11)])
zero,_ = envelope(S,H,head,M)
assert len(zero) == 575 and S not in zero
assert witness(H,544880,54,736,((2,6,48),(3,2,2),(7,2,0),(11,2,17)),S) == M
print("zero/single checks",len(zero),len(single),singles)

H1 = 128
assert H1 == 3+5**3
S1 = frozenset(shifts(H1))
rows = ((2,2,1),(3,2,7),(11,2,19),(19,2,13))
D1 = S1-rejected(S1,2,2,1)-rejected(S1,3,2,7)
J = collision_index(S1,lo)
assert D1 == {8,32,52} and gap(sorted(D1)) == 4
assert min_pair(D1,J,lo,p0,p1) == (209,11,19)
assert D1&rejected(S1,11,2,19) == {8,52}
assert D1&rejected(S1,19,2,13) == {32}
M1 = witness(H1,2226661,322,1457,rows,S1)
assert M1 == 36*(11*19)**2 == 1572516 < (p0*p1*p2)**2
print("true two-reserve",H1,M1,2226661,sorted(D1))
