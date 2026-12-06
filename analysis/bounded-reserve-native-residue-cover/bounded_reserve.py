from collections import defaultdict
from functools import lru_cache
from itertools import combinations, product
from math import isqrt, prod

def prime(p):
    return p >= 2 and all(p % d for d in range(2,isqrt(p)+1))

def allowed(p):
    return p >= 7 and p%4 == 3 and prime(p)

def shifts(H):
    def powers(b):
        z = 1
        while z < H:
            yield z
            z *= b
    return frozenset(a+b for a,b in product(powers(3),powers(5)) if a+b < H)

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

def buckets(F,eligible):
    table = defaultdict(set)
    for x,y in combinations(sorted(F),2):
        for p in factors(y-x):
            if eligible(p):
                table[p,x%p].update((x,y))
    return tuple((p,a,frozenset(C)) for (p,a),C in sorted(table.items()))

def solver(F,K,eligible,first,exact=False):
    # first contains the first K eligible primes in order,
    # or all eligible primes if fewer exist.
    assert tuple(first) == tuple(sorted(set(first)))
    assert len(first) <= K and all(eligible(p) for p in first)
    index = buckets(F,eligible)

    @lru_cache(None)
    def visit(D,used,r):
        n = len(D)
        if r == 0:
            return None if n else (1,())
        if not n and not exact:
            return (1,())

        best = None
        if n <= r:
            s = r if exact else n
            small = tuple(p for p in first if p not in used)[:s]
            if len(small) == s:
                points = sorted(D)
                B = tuple((p,points[i]%p if i<n else 0)
                          for i,p in enumerate(small))
                best = (prod(small),B)
            if exact:
                return best

        t = max(2,(n+r-1)//r)
        for p,a,C in index:
            if p in used or len(C&D) < t:
                continue
            sub = visit(D-C,used|{p},r-1)
            if sub is not None:
                cost,B = sub
                candidate = (p*cost,tuple(sorted(B+((p,a),))))
                best = candidate if best is None else min(best,candidate)
        return best

    def solve(D):
        assert D <= F
        ans = visit(D,frozenset(),K)
        if ans is not None:
            cost,R = ans
            assert len(R) == len({p for p,a in R})
            assert len(R) <= K and (not exact or len(R) == K)
            assert all(eligible(p) and 0 <= a < p for p,a in R)
            assert all(any(h%p == a for p,a in R) for h in D)
            assert cost == prod(p for p,a in R)
        return ans

    return solve,index,visit.cache_info

def literal(D,P,k,exact):
    best = None
    for s in ((k,) if exact else range(k+1)):
        for Q in combinations(P,s):
            b = prod(Q)
            if best is not None and b >= best:
                continue
            opts = [sorted({h%p for h in D} or {0}) for p in Q]
            if any(all(any(h%p == a for p,a in zip(Q,R)) for h in D)
                   for R in product(*opts)):
                best = b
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

def reject(F,p,e,a):
    return frozenset(h for h in F if not legal(a-h,p,e))

def witness(H,n,x,y,R,F):
    assert n == H+x*x+y*y
    assert len(R) == len({p for p,e,a in R})
    covered = set()
    for p,e,a in R:
        assert prime(p) and (p == 2 or p%4 == 3)
        assert n % p**e == a and legal(a-H,p,e)
        covered |= reject(F,p,e,a)
    assert F <= covered
    return prod(p**e for p,e,a in R)

H = 128
assert H == 3+5**3
S = shifts(H)
D = S-reject(S,2,2,1)
assert D == {4,8,28,32,52} and legal(1-H,2,2)
first = tuple(p for p in range(7,24) if allowed(p))
assert first == (7,11,19,23)

s2,I,m2 = solver(D,2,allowed,first[:2])
assert s2(D) is None and m2().misses == 1
s3,I,m3 = solver(D,3,allowed,first[:3])
assert I == ((7,4,frozenset((4,32))),(11,8,frozenset((8,52))))
assert s3(D) == (1463,((7,4),(11,8),(19,9)))
assert m3().misses == 4
assert s2(frozenset((8,52))) == (11,((11,8),))

R = ((2,2,1),(7,2,46),(11,2,118),(19,2,351))
assert [D&reject(D,*row) for row in R[1:]] == [
    {4,32},{8,52},{28}]
M = witness(H,12688057,1205,3352,R,S)
assert M == 4*1463**2 == 8561476 < prod(first)**2
print("three reserve",sorted(D),len(I),m3().misses,M,12688057)

P = tuple(p for p in range(7,max(max(D)-min(D),first[-1])+1) if allowed(p))
assert P[:4] == first
nc = 0
for exact in (False,True):
    for k in range(5):
        solve,_,_ = solver(D,k,allowed,first[:k],exact)
        for d in range(len(D)+1):
            for W in combinations(sorted(D),d):
                W = frozenset(W)
                ans = solve(W)
                assert (None if ans is None else ans[0]) == literal(W,P,k,exact)
                nc += 1
assert nc == 320
print("literal oracle",len(P),nc)

G = frozenset((8,))
assert G <= shifts(106) and 106 == 3**4+5**2 and 8 == 3+5
g,_,_ = solver(G,1,allowed,(7,))
assert g(G) == (7,((7,1),))
assert (106-8)%49 == 0
assert all(legal(a-106,7,2) == legal(a-8,7,2) for a in range(49))
assert 7**3 > 11**2
assert witness(106,140,3,5,((11,2,19),),G) == 121
print("geometric versus physical",49,121,140)
