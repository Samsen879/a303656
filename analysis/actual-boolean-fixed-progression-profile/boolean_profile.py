from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import isqrt

def factors(n):
    p = 2
    while p*p <= n:
        if n%p == 0:
            e = 0
            while n%p == 0:
                n //= p
                e += 1
            yield p,e
        p += 1
    if n > 1:
        yield n,1

def cycle(a,q):
    seen = {}
    x = 1%q
    while x not in seen:
        seen[x] = len(seen)
        x = x*a%q
    return list(seen)[seen[x]:]

def beta2(r,e):
    if r == 0:
        return 1
    v = 0
    while r%2 == 0:
        v += 1
        r //= 2
    return 1 if e-v == 1 else 2*int(r%4 == 1)

def profile(q):
    w = q&-q
    e = w.bit_length()-1
    dyadic = [beta2(t,e) for t in range(w)]
    shifts = Counter((a+b)%q for a,b in product(cycle(3,q),cycle(5,q)))
    den = sum(shifts.values())
    terms = [(1,1)]
    for p,k in factors(q//w):
        if p%4 == 1:
            continue
        den *= p
        seq = [p+1 if j%2 == 0 else 0 for j in range(k)]
        seq += [p if k%2 == 0 else 1]
        ds = [(1,seq[0])]
        ds += [(p**j,seq[j]-seq[j-1]) for j in range(1,k+1)]
        terms = [(a*b,x*y) for (a,x),(b,y) in product(terms,ds)]
    out = [0]*q
    for d,coeff in terms:
        if not coeff:
            continue
        block = [0]*(w*d)
        for s,count in shifts.items():
            for h in range(w):
                t = (s+d*h)%(w*d)
                block[t] += count*dyadic[(t-s)%w]
        for r in range(q):
            out[r] += coeff*block[r%(w*d)]
    assert sum(out) == q*den
    return out,den

def detail(q,Q):
    a,d = profile(q)
    b,e = profile(Q)
    assert Q%q == 0
    for r in range(q):
        assert sum(b[r::q])*d == a[r]*e*(Q//q)
    diff = [(x*d-a[r%q]*e)**2 for r,x in enumerate(b)]
    gain = F(sum(diff),Q*(d*e)**2)
    assert gain == (F(sum(x*x for x in b),Q*e*e)
                    -F(sum(x*x for x in a),q*d*d))
    cell = F(sum(diff[11::216]),(Q//216)*(d*e)**2) if q%216==0 else None
    print(q,Q,"gain and slice 11",gain,cell)
    return gain,cell

assert [beta2(r,3) for r in range(8)] == [1,2,2,0,1,2,0,0]
for q,Q,w,u in (
    (1,8,0,None),
    (108,216,F(1,48),None),
    (216,432,0,0),
    (216,648,0,0),
    (216,216*65,0,0),
    (1512,10584,0,0),
    (216,1512,F(551,285768),F(29,11907)),
    (35208,105624,F(103,28066462092),F(41,4677743682)),
    (65016,455112,F(985,1806339528),F(1819,3687943203)),
):
    assert detail(q,Q) == (w,u)
table = ((16,13,7),(16,10,10),(16,13,7),(16,10,10),
         (16,7,13),(16,10,10),(16,7,13),(16,10,10))
v,d = profile(216)
assert all(F(x,d)==F(table[r%8][r%3],12) for r,x in enumerate(v))
assert len(cycle(5,163)) == 54
assert len(cycle(3,43)) == len(cycle(5,43)) == 42

# Exact complete Boolean window, plus an independent endpoint replay.
X = 2**18
def powers(p):
    u = 1
    while u < 2*X:
        yield u
        u *= p

tags = [a+b for a in powers(3) for b in powers(5) if a+b<=2*X]
assert tags.count(28) == 2
b = bytearray(2*X+1)
for x in range(isqrt(2*X)+1):
    for y in range(isqrt(2*X-x*x)+1):
        b[x*x+y*y] = 1
T = [0]*X
for s in tags:
    for n in range(max(X+1,s),2*X+1):
        T[n-X-1] += b[n-s]

def actual(q):
    A,J = [0]*q,[0]*q
    for n,v in enumerate(T,X+1):
        A[n%q] += v
        J[n%q] += 1
    return A,J

def energy(A,J):
    return sum(F(a*a,j) for a,j in zip(A,J) if j)/X

q,Q = 216,648
A,J = actual(q)
B,H = actual(Q)
fib = [[] for _ in range(Q)]
for u in range(1,2*X+1):
    if b[u]:
        fib[u%Q].append(u)
r = 11
ap = 0
for s in tags:
    vs = fib[(r-s)%Q]
    ap += bisect_right(vs,2*X-s)-bisect_right(vs,X-s)
    ap += int(X<s<=2*X and s%Q==r)
assert ap == B[r]
gain = energy(B,H)-energy(A,J)
check = sum(h*(F(t,h)-F(A[i%q],J[i%q]))**2
            for i,(t,h) in enumerate(zip(B,H)) if h)/X
assert gain == check and gain > 0
print("finite targets, tags, numerator, fiber size",X,len(tags),B[r],H[r])
print("finite detail for unnormalized T",gain)
