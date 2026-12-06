from itertools import combinations, product
from math import isqrt, prod

H = 2312
assert H == 3**7+5**3

def powers(b):
    x = 1
    while x < H:
        yield x
        x *= b

S = {a+b for a,b in product(powers(3),powers(5)) if a+b < H}
assert len(S) == 37

def val(x,p):
    assert x
    v = 0
    while x%p == 0:
        x //= p
        v += 1
    return v

def legal(x,p,e):
    x %= p**e
    if not x:
        return True
    v = val(x,p)
    return (e-v == 1 or (x>>v)%4 == 1) if p == 2 else v%2 == 0

def hit(row,F):
    p,e,a = row
    return {h for h in F if not legal(a-h,p,e)}

head = [(2,9,418),(3,6,449)]
D = S-set().union(*(hit(row,S) for row in head))
assert D == {8,26,82,126,368,634,730}
W = D-{368}

def prime(p):
    return p >= 2 and all(p%d for d in range(2,isqrt(p)+1))

def edges(a,b):
    d = abs(a-b)
    return {p for p in range(7,d+1,4) if d%p == 0 and prime(p)}

P = set().union(*(edges(a,b) for a,b in combinations(D,2)))

def buckets(p):
    return {frozenset(x for x in D if x%p == h%p) for h in D}

assert all(len(B&W) <= 2 for p in P for B in buckets(p))
cases = {(p,B&W) for p in P for B in buckets(p)
         if 368 in B and len(B&W) == 2}
assert cases == {(11,frozenset((82,126))),(19,frozenset((26,634)))}
for p,B in cases:
    L = W-B
    assert len(L) == 4 and 8 in L
    for h in L-{8}:
        x,y = sorted(L-{8,h})
        assert not any(q != r
                       for q in edges(8,h)-{p}
                       for r in edges(x,y)-{p})

reserve = [(7,2,5),(11,2,16),(19,2,27),(23,2,13)]
assert [p for p in range(7,24,4) if prime(p)] == [7,11,19,23]
assert [hit(row,D) for row in reserve] == [
    {26,82},{82,126,368},{8,730},{82,634}]

rows = head+reserve
assert len({p for p,e,a in rows}) == len(rows)
N,M = 0,1
for p,e,a in rows:
    q = p**e
    assert legal(a-H,p,e)
    N += M*((a-N)*pow(M,-1,q)%q)
    M *= q

x,y = 477315,4897449
assert (N,M) == (24212836319138,422611989262848)
assert N == H+x*x+y*y and 0 < N < M
assert all(N%p**e == a for p,e,a in rows)
assert set().union(*(hit(row,S) for row in rows)) == S
assert [val(N-H,p) for p,e,a in rows] == [1,4,0,0,0,0]
assert (N-H)//2%4 == 1
for p,e,a in reserve:
    assert all(val(N-h,p) == 1 for h in hit((p,e,a),D))
assert M == 512*729*prod(p*p for p in (7,11,19,23))

print("witness, modulus, coordinates",N,M,x,y)
print("earlier shifts rejected",len(S))

