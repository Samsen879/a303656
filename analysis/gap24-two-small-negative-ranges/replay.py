"""Exact original two-negative control for both physical phases."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, isqrt, prod

v, r, s = 5**8, 5, 17
X, H = v**128, 5**682
Z = F(X, 3) + F(7, 10)
STEP = 216
SIGNS = tuple(product((-1, 1), repeat=2))

def split_primes(limit):
    sieve = bytearray(b"\x01")*(limit+1)
    sieve[:2] = b"\x00\x00"
    for p in range(2,isqrt(limit)+1):
        if sieve[p]:
            sieve[p*p::p] = b"\x00"*((limit-p*p)//p+1)
    return [p for p in range(5,limit+1,4) if sieve[p]]


def box(p):
    j = 0
    while p*p <= v:
        p *= p
        j += 1
    return j


primes = split_primes(v)
boxes = [[p for p in primes if box(p) == j] for j in range(max(map(box,primes))+1)]
top, next_box = boxes[:2]
watched = (r,s,*top,*next_box)
x = {p:F(2,p) for p in primes}


def uv_numerators(ps, cutoff, changes):
    # The two outputs have the same positive denominator prod(denominator).
    num = [1]+[0]*(cutoff+1)
    for p in ps:
        value = changes.get(p,x[p])
        a,b = value.numerator,value.denominator
        for k in range(cutoff+1,0,-1):
            num[k] = b*num[k]+a*num[k-1]
        num[0] *= b
    return sum((-1)**k*num[k] for k in range(cutoff+1)),num[-1]


def coupled(pair0,pair1):
    a,b = pair0
    c,d = pair1
    return a*c-b*c-a*d


def isqrt_minus_one(p):
    n = 2
    while pow(n,(p-1)//2,p) == 1:
        n += 1
    i = pow(n,(p-1)//4,p)
    assert (i*i+1)%p == 0
    return i


imag = {p:isqrt_minus_one(p) for p in watched}


def matrix(seed,t):
    a,b,c,d = seed
    return a+STEP*t*c,b+STEP*t*d,c,d


def norm(m):
    a,b,c,d = m
    assert (a-d)%2 == (b+c)%2 == 0
    return ((a-d)//2)**2+((b+c)//2)**2


def incidence(m,p):
    a,b,c,d = m
    i = imag[p]
    return sum((c+s*f*b+i*(s*d-f*a))%p == 0 for s,f in SIGNS)


def roots(seed,p):
    a,b,c,d = seed
    i = imag[p]
    hits = {(-(c+s*f*b+i*(s*d-f*a))*pow(STEP*f*(s*d-i*c),-1,p))%p
            for s,f in SIGNS}
    assert len(hits) == 4
    assert all(incidence(matrix(seed,t),p) == 1 for t in hits)
    return hits


def in_window(seed, all_roots, selected_primes):
    anchor,modulus = 0,1
    zero_primes = [(p,next(t for t in range(p) if t not in all_roots[p])) for p in (r,s)]
    conditions = zero_primes + [(p,min(all_roots[p])) for p in sorted(selected_primes)]
    for p,value in conditions:
        anchor += modulus*((value-anchor)*pow(modulus,-1,p)%p)
        modulus *= p
    a,b,c,d = seed
    a2 = (STEP//2)**2*(c*c+d*d)
    a1 = (STEP//2)*(c*(a-d)+d*(b+c))
    low,high = Z+F(H,3),Z+F(2*H,3)
    goal = low.__ceil__()
    t0 = (isqrt(a1*a1+4*a2*(goal-norm(seed)))-a1)//(2*a2)
    t = t0+(anchor-t0)%modulus
    excluded = [(p,all_roots[p]) for p in (*top,*next_box) if p not in selected_primes]
    while True:
        m = matrix(seed,t)
        value = norm(m)
        assert value <= high
        if value >= low and all(t%p not in forbidden for p,forbidden in excluded):
            return m
        t += modulus


def w(p,state):
    y = F(p+1,2*p-1)
    k_plus = F((p-2)*state,p-1)-F(4*(p-2),p*p-1)
    return x[p]+y*k_plus


assert box(r) > box(s) >= 2
assert all(len(ps) <= 12+2*j for j,ps in enumerate(boxes) if j >= 2)
assert r*s*v**20 <= v**29 and H**3 * 25 == X**2
assert F(X,3) <= Z <= X
assert (X+H)*(X+H+24) < (3*X)**2 and F(H,9*X)>F(H,100*X)
assert F(3,2)**6/factorial(6) < F(1,32)

# In this finite example all boxes below the first two are exact products.
# Thus partial_r partial_s W is the literal two-box coupled polynomial times
# the positive product over lower-box variables other than r and s.
B0 = uv_numerators(top,12,{})
B1 = uv_numerators(next_box,14,{})
u0,v0 = B0
u1,v1 = B1
f00 = coupled(B0,B1)
assert f00 > 0

for phase,seed in ((73,(-12,-12,-4,-6)),(181,(-12,-24,4,6))):
    assert norm(seed)%216 == phase and seed[2]**2+seed[3]**2 == 52
    all_roots = {p:roots(seed,p) for p in watched}
    for h1 in (14,15):
        E0,E1 = set(top[:13]),set(next_box[:h1])
        assert max(E0) <= v//2
        m = in_window(seed,all_roots,E0|E1)
        a,b,c,d = m
        n = norm(m)
        assert a*d-b*c == 24 and n%216 == phase
        assert ((a+d)//2)**2+((b-c)//2)**2 == n+24
        assert Z+F(H,3) <= n <= Z+F(2*H,3)
        assert incidence(m,r) == incidence(m,s) == 0
        pairs = []
        for ps,cutoff,E in ((top,12,E0),(next_box,14,E1)):
            states = {p:incidence(m,p) for p in ps}
            assert {p for p,state in states.items() if state == 1} == E
            assert 2 not in states.values()
            pairs.append(uv_numerators(ps,cutoff,{p:w(p,state) for p,state in states.items()}))
        a0,b0 = pairs[0]
        a1,b1 = pairs[1]
        f0,f1 = coupled(pairs[0],B1),coupled(B0,pairs[1])
        f01 = coupled(*pairs)
        correction = (b0*u0-v0*a0)*(b1*u1-v1*a1)
        assert f01*f00 == f0*f1-correction
        assert f0 > 0 and f1 > 0
        assert f01 > 0 if h1 == 14 else f01 < 0
        print(f"phase={phase}, incidences=(13,{h1}), both negative primes in S=0, "
              f"marginals=+,+, joint={'+' if f01 > 0 else '-'}")

print(f"Both entire boxes ({len(top)}, {len(next_box)}), original b={r*s}, "
      "the exact two-box correction and both endpoint margins verified.")

