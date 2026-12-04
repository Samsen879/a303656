"""Exact whole-box Gap-24 replay. Uses only the Python standard library."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, isqrt, prod

v, r = 2**15, 109
X, H = v**128, 2**1280
Z = F(X, 3) + F(7, 10)
STEP = 216
PAIRS = tuple(product((-1, 1), repeat=2))


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def box(p):
    index = 0
    while p*p <= v:
        index += 1
        p *= p
    return index


primes = [p for p in range(5, v + 1, 4) if is_prime(p)]
boxes = [[p for p in primes if box(p) == j] for j in range(max(map(box, primes)) + 1)]
top = boxes[0]
x = {p: F(2, p) for p in primes}


def uv(ps, cutoff, changes):
    numerator = [1] + [0]*(cutoff+1)
    denominator = 1
    for p in ps:
        x_p = changes.get(p, x[p])
        a, b = x_p.numerator, x_p.denominator
        for k in range(cutoff+1, 0, -1):
            numerator[k] = b*numerator[k] + a*numerator[k-1]
        numerator[0] *= b
        denominator *= b
    return (F(sum((-1)**k*numerator[k] for k in range(cutoff+1)), denominator),
            F(numerator[cutoff+1], denominator))


background = [uv(ps, 12+2*j, {}) for j, ps in enumerate(boxes)]
j = box(r)
r_shift = {r: x[r]+1}
ur, vr = uv(boxes[j], 12+2*j, r_shift)
l_r, m_r = background[j][0]-ur, vr-background[j][1]
p_other = prod(u for i, (u, _) in enumerate(background) if i not in (0, j))
lam = 1+F(m_r, l_r)-sum(v_i/u_i for i, (u_i, v_i) in enumerate(background) if i not in (0, j))


def brun(table):
    return prod(u for u, _ in table)-sum(
        v_i*prod(u for j, (u, _) in enumerate(table) if j != i)
        for i, (_, v_i) in enumerate(table))


def check_identity(changes):
    top_values = uv(top, 12, changes)
    table = background[:]
    table[0] = top_values
    ordinary = brun(table)
    table[j] = (ur, vr)
    exact = ordinary-brun(table)
    assert exact == l_r*p_other*(lam*top_values[0]-top_values[1])
    return exact


def mat(seed, t):
    a, b, c, d = seed
    return a+STEP*t*c, b+STEP*t*d, c, d


def norm(matrix):
    a, b, c, d = matrix
    assert (a-d) % 2 == (b+c) % 2 == 0
    return ((a-d)//2)**2+((b+c)//2)**2


imag = {p: next(i for i in range(p) if (i*i+1) % p == 0) for p in [r, *top]}


def incidence(matrix, p):
    a, b, c, d = matrix
    i = imag[p]
    return sum((c+s*f*b+i*(s*d-f*a)) % p == 0 for s, f in PAIRS)


def roots(seed, p):
    a, b, c, d = seed
    i = imag[p]
    ans = {(-(c+s*f*b+i*(s*d-f*a))*pow(STEP*f*(s*d-i*c),-1,p))%p
           for s, f in PAIRS}
    assert len(ans) == 4
    assert all(incidence(mat(seed, t),p) == 1 for t in ans)
    return ans


def forced_start(seed, all_roots, active):
    base, mod = 0, 1
    rr = next(t for t in range(r) if t not in all_roots[r])
    for p, value in [(r, rr), *((p,min(all_roots[p])) for p in active)]:
        base += mod*((value-base)*pow(mod,-1,p)%p)
        mod *= p
    a, b, c, d = seed
    a2 = (STEP//2)**2*(c*c+d*d)
    a1 = (STEP//2)*(c*(a-d)+d*(b+c))
    low, high = Z+F(H,3), Z+F(2*H,3)
    target = low.__ceil__()
    t0 = (isqrt(a1*a1+4*a2*(target-norm(seed)))-a1)//(2*a2)
    t = t0+(base-t0)%mod
    banned = [(p, all_roots[p]) for p in top if p not in active]
    while True:
        matrix = mat(seed,t)
        m = norm(matrix)
        assert m <= high
        if m >= low and all(t%p not in bad for p, bad in banned):
            return matrix
        t += mod


def w(p, state):
    y = F(p+1,2*p-1)
    k_plus = F((p-2)*state,p-1)-F(4*(p-2),p*p-1)
    return x[p]+y*k_plus


ell = 1+v.bit_length()
assert ell*(1+ell.bit_length()) <= r <= ell**6//2 and j > 0
assert primes[:2] == [5,13] and 5 <= 2*(ell-1) < 65
assert len(boxes[box(5)]) <= 12+2*box(5) and 5*r*v**13 <= v**29
assert H**3 == X**2 and F(X,3) <= Z <= X
assert (X+H)*(X+H+24) < (3*X)**2 and F(H,9*X)>F(H,100*X)
assert F(3,2)**6/factorial(6) < F(1,32)
assert F(4**20,factorial(20)) < F(1,1000)
assert 1-F(1,4)-F(3,20)-2*F(1,4)*F(3,20) > F(1,2)


def bonferroni(hits, order):
    return sum((-1)**k*comb(hits,k) for k in range(order+1))


for top_hits, low_hits in product(range(30), repeat=2):
    t_low, t_up = (bonferroni(top_hits,k) for k in (5,6))
    r_low, r_up = (bonferroni(low_hits,k) for k in (19,20))
    lower = t_low*r_up+t_up*r_low-t_up*r_up
    assert lower <= int(top_hits == low_hits == 0)
assert sum(F((-1)**k*comb(14,k),2**k) for k in range(13)) == F(14,2**13)
assert sum(F((-1)**k*comb(14,k),2**k) for k in range(14)) == 0
background_f = check_identity({})
assert background_f > 0

for phase, seed in ((73,(-12,-12,-4,-6)), (181,(-12,-24,4,6))):
    assert norm(seed) % 216 == phase
    assert seed[2]**2+seed[3]**2 == 52
    all_roots = {p: roots(seed,p) for p in (r,*top)}
    for h in (13,14):
        active = set(top[:h])
        matrix = forced_start(seed,all_roots,active)
        a,b,c,d = matrix
        m = norm(matrix)
        assert a*d-b*c == 24 and m%216 == phase
        assert ((a+d)//2)**2+((b-c)//2)**2 == m+24
        assert Z+F(H,3) <= m <= Z+F(2*H,3)
        states = {p: incidence(matrix,p) for p in top}
        assert {p for p, state in states.items() if state == 1} == active
        assert 2 not in states.values() and incidence(matrix,r) == 0
        local = check_identity({p: w(p,state) for p,state in states.items()})
        assert local>0 if h==13 else local<0
        sign = "+" if local>0 else "-"
        print(f"phase={phase} top={len(top)} S1={h} S2=0 r={r} S_r=0: sign {sign}")

print("Original whole-box overflow and both literal endpoint distances verified.")

