from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
import sys

src = Path(sys.argv[1]).read_bytes()
assert sha256(src).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
)
ns = {}
exec(compile(src, sys.argv[1], "exec"), ns)
E, S, pell, mul, W = (ns[k] for k in ("E", "S", "pell", "mul", "W"))
assert pell(E // 2, 25) == (1, 4) and pell(S // 2, 25) == (1, 0)
# The only denominators in the protected positive formulas are 25.
assert (9 + 16 * 1) % 25 == (-12 + 12 * 1) % 25 == 0

p, q, D, F = 65267, 20493839, 32633, 10246919
assert F == 157 * p and gcd(D, F * q) == 1
assert all(all(n % j for j in range(2, isqrt(n) + 1))
           for n in (p, q, D, 157))

def roots(a, p):
    assert p % 4 == 3
    z = pow(a % p, (p + 1) // 4, p)
    return {z, -z % p} if (z*z - a) % p == 0 else set()

def base_roots(p, d, factors):
    assert d == prod(factors) and pell(S*d, p) == (1, 0)
    assert all(pell(2*S*(d//f), p) != (1, 0) for f in factors)
    step = pell(2*S, p)
    a, b = pell(2*E, p)
    inv = a, -b % p
    width = isqrt(d) + 1
    state, babies = (1, 0), {}
    for j in range(width):
        babies[state] = j
        state = mul(state, step, p)
    jump = state[0], -state[1] % p
    out = set()
    for r in roots(-11, p):
        x = (-89 + 20*r) % p
        for z in roots((x*x - 1)*pow(250, -1, p), p):
            state = mul((x, z), inv, p)
            for i in range(width):
                if state in babies:
                    out.add((i*width + babies[state]) % d)
                    break
                state = mul(state, jump, p)
    return sorted(out)

def read(t, p, e):
    m = p**e
    return W(pell(E + S*t, m)[1]) % m

def levels(p, d, rs):
    out = [rs, [], [], [], []]
    for r in rs:
        a, b = read(r, p, 2), read(r+d, p, 2)
        assert a % p == b % p == 0
        inv = pow((b-a)//p, -1, p)
        j = 0
        for k in range(1, 5):
            v = read(r+d*j, p, k+1)
            assert v % p**k == 0
            j += p**(k-1) * (-(v//p**k)*inv % p)
            assert read(r+d*j, p, k+1) == 0
            out[k].append(r+d*j)
    return out

rp = base_roots(p, D, (D,))
rq = base_roots(q, F, (157, p))
assert rp == [8118, 24010] and rq == [2925984, 4478217]
P, Q = levels(p, D, rp), levels(q, F, rq)
assert {r % p for r in P[1]} == {43679, 50618}
assert {r % p for r in rq} == {40061, 54236}

def merge(r, s, d, f):
    return r + d*((s-r)*pow(d, -1, f) % f)

t = Q[1][0]
u = merge(t, rp[0], F*q*q, D)
assert (t, u) == (146563283902348, 16590685308084518545665493)
assert read(t, p, 1) == 36550 and read(u, p, 2) == 36335*p
assert read(t, q, 3) == read(u, q, 3) == 13841146*q*q

H = 10**18
def count(rs, m):
    return sum((H-1-r)//m - (-1-r)//m for r in rs)

cp, cq, cb = [], [], []
for k in range(5):
    d, f = D*p**k, F*q**k
    cp.append(count(P[k], d))
    cq.append(count(Q[k], f))
    cb.append(count([merge(r, s, D, f) for r in rp for s in Q[k]], D*f))
assert cp == [61287653602182, 939029733, 14388, 0, 0]
assert cq == [195180619658, 9524, 0, 0, 0]
assert cb == [11962162, 0, 0, 0, 0]
def odd(tails):
    return sum((-1)**k*n for k, n in enumerate(tails))
assert H - odd(cp) - odd(cq) + odd(cb) == 999938518116765191
a, b = Fraction(2, D), Fraction(2, F)
wp, wq = Fraction(p, p+1), Fraction(q, q+1)
assert 1-a*wp-b*wq+a*b*wq == Fraction(
    18635283603070306597349, 18636429405846950618760
)
print("Frozen controls, all-depth incompatibility, and window totals verified")
