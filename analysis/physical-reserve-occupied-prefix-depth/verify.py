from functools import lru_cache
from itertools import combinations, product
from math import isqrt, prod

def shifts(H):
    def powers(b):
        x = 1
        while x < H:
            yield x
            x *= b
    return frozenset(a+b for a,b in product(powers(3),powers(5)) if a+b < H)

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

def allowed(p):
    return p >= 7 and p%4 == 3 and prime(p)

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
    return out + ([n] if n > 1 else [])

def val(n,p):
    assert n != 0
    v = 0
    while n%p == 0:
        n //= p
        v += 1
    return v

def legal(n,p,e):
    n %= p**e
    if n == 0:
        return True
    v = val(n,p)
    return (e-v == 1 or n//2**v%4 == 1) if p == 2 else v%2 == 0

def hit(F,p,e,a):
    return frozenset(h for h in F if not legal(a-h,p,e))

def palette(F,H,K):
    special = {p for a,b in combinations(sorted(F|{H}),2)
               for p in factors(b-a) if allowed(p)}
    ordinary = []
    p = 7
    while len(ordinary) < K:
        if p not in special and allowed(p):
            ordinary.append(p)
        p += 4
    return tuple(sorted(special|set(ordinary)))

def menu(F,H,p,literal=False):
    L = max((val(b-a,p) for a,b in combinations(sorted(F|{H}),2)),default=0)
    E = 2*((L+1)//2)+2
    rows = {}
    for e in range(1,E+1) if literal else range(2,E+1,2):
        m,q = p**(e-1),p**e
        if literal:
            candidates = range(q)
        else:
            digits = {h%m:set() for h in F}
            for x in F|{H}:
                j,r = divmod(x%q,m)
                if r in digits:
                    digits[r].add(j)
            candidates = []
            for r,J in digits.items():
                candidates.extend(r+j*m for j in J)
                if len(J) < p:
                    j = next(j for j in range(len(J)+1) if j not in J)
                    candidates.append(r+j*m)
        for a in candidates:
            if legal(a-H,p,e):
                A = hit(F,p,e,a)
                if A:
                    item = (q,(p,e,a))
                    rows[A] = min(item,rows.get(A,item))
    return rows

def geometric(F,p):
    return {frozenset(h for h in F if h%p == a):(p*p,(p,2,a))
            for a in {h%p for h in F}}

def solve(F,rows,K):
    P = tuple(rows)
    multi = [(p,A,q,R) for p in P for A,(q,R) in rows[p].items()
             if len(A)>1]
    cheapest = {(p,h):min((v for A,v in rows[p].items() if h in A),default=None)
                for p in P for h in F}

    def assign(D,used):
        T = {frozenset():(1,())}
        for p in P:
            if p in used:
                continue
            U = T.copy()
            for A,(m,R) in T.items():
                for h in D-A:
                    entry = cheapest[p,h]
                    if entry is not None:
                        q,row = entry
                        key = A|{h}
                        item = (m*q,R+(row,))
                        U[key] = min(item,U.get(key,item))
            T = U
        return T.get(D)

    @lru_cache(None)
    def walk(D,used,r):
        d = len(D)
        if not d:
            return 1,()
        if not r:
            return None
        best = assign(D,used) if d <= r else None
        t = max(2,(d+r-1)//r)
        for p,A,q,row in multi:
            if p in used or len(A&D) < t:
                continue
            z = walk(D-A,used|{p},r-1)
            if z is not None:
                item = (q*z[0],tuple(sorted((row,)+z[1])))
                best = item if best is None else min(best,item)
        return best
    return walk(F,frozenset(),K)

def required(menu,T):
    return min((q for A,(q,row) in menu.items() if T <= A),default=None)

def check(H,n,x,y,rows,F):
    assert n == H+x*x+y*y
    assert len({p for p,e,a in rows}) == len(rows)
    assert all(n%p**e == a and legal(a-H,p,e) for p,e,a in rows)
    assert F <= frozenset().union(*(hit(F,*row) for row in rows))
    return prod(p**e for p,e,a in rows)

def independent(F,rows,K):
    prices = []
    for k in range(K+1):
        for P in combinations(rows,k):
            for selection in product(*(rows[p].items() for p in P)):
                if F <= frozenset().union(*(A for A,v in selection)):
                    prices.append(prod(v[0] for A,v in selection))
    return min(prices,default=None)

H = 126
assert H == 1+5**3
S = shifts(H)
head = ((2,7,0),(3,2,0))
assert all(legal(a-H,p,e) for p,e,a in head)
D = S-hit(S,*head[0])-hit(S,*head[1])
assert D == {14,28,86} and len(S) == 14
P = palette(D,H,2)
assert P == (7,11,19)
G = {p:geometric(D,p) for p in P}
A = {p:menu(D,H,p) for p in P}
L = {p:menu(D,H,p,True) for p in P}
for p in P:
    assert {T:q for T,(q,r) in A[p].items()} == {
        T:q for T,(q,r) in L[p].items()}
    for h in D:
        assert required(A[p],{h}) == p**(2+2*(val(H-h,p)//2))
assert required(A[7],{14,28}) == 2401
g,b = solve(D,G,2),solve(D,A,2)
assert g[0] == 5929 and b[0] == independent(D,L,2) == 290521
R = head+((7,4,371),(11,2,9))
assert (val(371-14,7),val(371-28,7),val(371-H,7)) == (1,3,2)
M = check(H,659941632,1575,25641,R,S)
assert M == 1152*b[0] == 334680192
print("full H126",len(S),sorted(D),P,g[0],b[0],1152*g[0],M,659941632)

F = frozenset((6,14,28))
assert F <= S
P = palette(F,H,2)
A = {p:menu(F,H,p) for p in P}
assert required(A[7],{14,28}) == 2401
assert solve(F,A,2)[0] == 5929
R = ((7,2,28),(11,2,39))
assert hit(F,*R[0]) == {14} and hit(F,*R[1]) == {6,28}
assert check(H,4879,28,63,R,F) == 5929
print("shared bucket",sorted(F),2401,5929,4879)

H = 3152
F = frozenset((6,248))
assert H == 3**3+5**5 and F <= shifts(H)
assert val(248-6,11) == val(H-6,11) == val(H-248,11) == 2
P = palette(F,H,1)
A = {p:menu(F,H,p) for p in P}
assert all(required(A[11],{h}) == 11**4 for h in F)
assert required(A[11],F) is None
assert solve(F,{p:geometric(F,p) for p in P},1)[0] == 121
assert solve(F,A,1) is None
print("jointly impossible",H,sorted(F),121,11**4)

