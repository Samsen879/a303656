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
assert pell(E // 2, 25) == (1, 4)
assert pell(S // 2, 25) == (1, 0)

p, q, r = 5483, 14551883, 20298067
P = (p, q, r)
D = (2741, 1327*p, 617*p)
factors = ((2741,), (1327, p), (617, p))
assert all(n > 1 and all(n % j for j in range(2, isqrt(n)+1))
           for n in (*P, 2741, 1327, 617))
assert all(n % 4 == 3 for n in P)
assert gcd(D[0], D[1]*D[2]*q*r) == 1
assert gcd(D[1], D[2]) == p

def roots(a, ell):
    x = pow(a % ell, (ell+1)//4, ell)
    return {x, -x % ell} if (x*x-a) % ell == 0 else set()

def base_roots(ell, d, fs):
    assert d % 2 and d == prod(fs) and pell(S*d, ell) == (1, 0)
    assert all(pell(S*(d//f), ell) != (1, 0) for f in fs)
    a, b = pell(2*E, ell)
    start_inverse = a, -b % ell
    step = pell(2*S, ell)
    width = isqrt(d)+1
    table, state = {}, (1, 0)
    for j in range(width):
        table[state] = j
        state = mul(state, step, ell)
    jump = state[0], -state[1] % ell
    found = set()
    for s in roots(-11, ell):
        x = (-89+20*s) % ell
        for z in roots((x*x-1)*pow(250, -1, ell), ell):
            state = mul((x, z), start_inverse, ell)
            for i in range(width):
                if state in table:
                    found.add((i*width+table[state]) % d)
                    break
                state = mul(state, jump, ell)
    return sorted(found)

def read(t, ell, e):
    m = ell**e
    return W(pell(E+S*t, m)[1]) % m

R = [base_roots(ell, d, fs) for ell, d, fs in zip(P, D, factors)]
assert R == [[1790, 2695], [1605464, 5766729], [2449029, 2927352]]
lifts, slopes = [], []
for ell, d, rr in zip(P, D, R):
    ll, ss = [], []
    for b in rr:
        x, y = read(b, ell, 2), read(b+d, ell, 2)
        assert x % ell == y % ell == 0
        s = (y-x)//ell % ell
        t = b+d*(-(x//ell)*pow(s, -1, ell) % ell)
        assert read(t, ell, 2) == 0
        ll.append(t)
        ss.append(s)
    lifts.append(ll)
    slopes.append(ss)
assert slopes == [[4992, 491], [11384431, 3167452], [19635027, 663040]]
proj = [{t % p for t in group} for group in (lifts[0], R[1], R[2])]
assert proj == [{461, 2580}, {4096, 4428}, {3611, 4913}]
assert len(set.union(*proj)) == sum(map(len, proj))

def valuation(t, ell):
    e = 1
    while read(t, ell, e) == 0:
        e += 1
    return e-1

controls = (0, 10699913, 2181678795706549024213112,
            3056690062168357681466619)
assert [tuple(valuation(t, ell) for ell in P) for t in controls] == [
    (0, 0, 0), (2, 0, 0), (0, 2, 0), (0, 0, 2)
]
ap, aq, ar = [Fraction(2*ell, d*(ell+1)) for ell, d in zip(P, D)]
density = 1-ap-(1-Fraction(2, D[0]))*(aq+ar)
assert density == Fraction(69158399219233756839258623243,
                           69208948957387912102907186682)
print("Three-prime support and parity density verified", density)
