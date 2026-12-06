"""Exact finite control for the coupled top and next Brun boxes."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, isqrt, prod

v, r = 2**18, 17
X, H = v**128, 2**1536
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
watched = (r,*top,*next_box)
x = {p:F(2,p) for p in primes}


def uv(ps, cutoff, changes):
    num = [1]+[0]*(cutoff+1)
    den = 1
    for p in ps:
        x_p = changes.get(p,x[p])
        a,b = x_p.numerator,x_p.denominator
        for k in range(cutoff+1,0,-1):
            num[k] = b*num[k]+a*num[k-1]
        num[0] *= b
        den *= b
    return F(sum((-1)**k*num[k] for k in range(cutoff+1)),den), F(num[-1],den)


base = [uv(ps,12+2*j,{}) for j,ps in enumerate(boxes)]
j = box(r)
u_r,v_r = uv(boxes[j],12+2*j,{r:x[r]+1})
l_r,m_r = base[j][0]-u_r,v_r-base[j][1]
other = prod(u for i,(u,_) in enumerate(base) if i not in (0,1,j))
lam = 1+m_r/l_r-sum(s/u for i,(u,s) in enumerate(base) if i not in (0,1,j))


def brun(table):
    return prod(u for u,_ in table)-sum(
        s_i*prod(u for k,(u,_) in enumerate(table) if k != i)
        for i,(_,s_i) in enumerate(table))


def selected(pair0,pair1):
    table = base[:]
    table[:2] = [pair0,pair1]
    ordinary = brun(table)
    table[j] = (u_r,v_r)
    direct = ordinary-brun(table)
    u0,v0 = pair0
    u1,v1 = pair1
    assert direct == l_r*other*(lam*u0*u1-v0*u1-u0*v1)
    return direct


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
    r_zero = next(t for t in range(r) if t not in all_roots[r])
    conditions = [(r,r_zero)] + [(p,min(all_roots[p])) for p in sorted(selected_primes)]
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


def partial(n,degree):
    return sum((-1)**k*comb(n,k) for k in range(degree+1))


ell = 1+v.bit_length()
assert box(r) >= 2 and r in primes and 5*r*v**20 <= v**29
assert primes[:2] == [5,13] and 5 <= 2*(ell-1) < 65 and 5*r < ell**7
assert len(boxes[box(5)]) <= 12+2*box(5)
assert H**3 == X**2 and F(X,3) <= Z <= X
assert (X+H)*(X+H+24) < (3*X)**2 and F(H,9*X)>F(H,100*X)
for hits in product((0,1,4,6,7,19,20,21,26),repeat=3):
    upper = [partial(n,k) for n,k in zip(hits,(6,6,20))]
    gaps = [u-partial(n,k) for u,n,k in zip(upper,hits,(5,5,19))]
    lower = prod(upper)-sum(g*prod(u for i,u in enumerate(upper) if i != j)
                            for j,g in enumerate(gaps))
    assert lower <= int(not any(hits))
assert F(3,2)**6/factorial(6) < F(1,32)
assert F(4**20,factorial(20)) < F(1,1000)

f00 = selected(base[0],base[1])
assert f00 > 0
u0,rho0 = base[0][0],base[0][1]/base[0][0]
u1,rho1 = base[1][0],base[1][1]/base[1][0]
B = lam-rho0-rho1
assert B > 0

for phase,seed in ((73,(-12,-12,-4,-6)),(181,(-12,-24,4,6))):
    assert norm(seed)%216 == phase and seed[2]**2+seed[3]**2 == 52
    all_roots = {p:roots(seed,p) for p in watched}
    for h1 in (14,15):
        E0,E1 = set(top[:13]),set(next_box[:h1])
        m = in_window(seed,all_roots,E0|E1)
        a,b,c,d = m
        n = norm(m)
        assert a*d-b*c == 24 and n%216 == phase
        assert ((a+d)//2)**2+((b-c)//2)**2 == n+24
        assert Z+F(H,3) <= n <= Z+F(2*H,3) and incidence(m,r) == 0
        pairs = []
        for ps,cutoff,E in ((top,12,E0),(next_box,14,E1)):
            states = {p:incidence(m,p) for p in ps}
            assert {p for p,s in states.items() if s == 1} == E
            assert 2 not in states.values()
            pairs.append(uv(ps,cutoff,{p:w(p,s) for p,s in states.items()}))
        a0,b0 = pairs[0]
        a1,b1 = pairs[1]
        G0 = selected(pairs[0],base[1])/f00
        G1 = selected(base[0],pairs[1])/f00
        G01 = selected(*pairs)/f00
        correction = (b0-rho0*a0)*(b1-rho1*a1)/(u0*u1*B**2)
        assert G01 == G0*G1-correction
        assert G0 > 0 and G1 > 0
        assert G01 > 0 if h1 == 14 else G01 < 0
        print(f"phase={phase} incidences=(13,{h1}) boxes=({len(top)},{len(next_box)}) "
              f"no S2, r={r}: marginals +,+, joint {'+' if G01>0 else '-'}")

print("Exact coupled overflow, tensor correction, and literal endpoints verified.")

