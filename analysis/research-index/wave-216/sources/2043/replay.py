from hashlib import sha256
from math import isqrt, prod
from pathlib import Path
import sys

src = Path(sys.argv[1]).read_bytes()
assert sha256(src).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
)
ns = {}
exec(compile(src, sys.argv[1], "exec"), ns)
E, S, pell, mul, W = (ns[k] for k in ("E", "S", "pell", "mul", "W"))
assert pell(E//2, 25) == (1, 4) and pell(S//2, 25) == (1, 0)

rows = [
    (5483, (2741,), [1790, 2695], [2580, 461]),
    (14551883, (1327, 5483), [1605464, 5766729], [9685495, 10704570]),
    (20298067, (617, 5483), [2449029, 2927352], [9494677, 13284566]),
    (65267, (32633,), [8118, 24010], [50618, 43679]),
    (20493839, (157, 65267), [2925984, 4478217], [16268245, 12428520]),
]

def prime(p):
    return p > 1 and all(p % j for j in range(2, isqrt(p)+1))

def roots(a, p):
    x = pow(a % p, (p+1)//4, p)
    return {x, -x % p} if (x*x-a) % p == 0 else set()

def read(t, p, e):
    m = p**e
    return W(pell(E+S*t, m)[1]) % m

for p, factors, expected, projected in rows:
    assert prime(p) and p % 4 == 3 and all(map(prime, factors))
    d = prod(factors)
    assert d % 2 and d % p and pell(S*d, p) == (1, 0)
    assert all(pell(S*(d//f), p) != (1, 0) for f in factors)
    assert all(b % f for b in expected for f in factors)

    # 625 W = (X_n^2+44)^2+1100, so test these doubled traces.
    a, b = pell(2*E, p)
    inv = a, -b % p
    step, state = pell(2*S, p), (1, 0)
    width, table = isqrt(d)+1, {}
    for j in range(width):
        table[state] = j
        state = mul(state, step, p)
    jump = state[0], -state[1] % p
    found = set()
    for s in roots(-11, p):
        x = (-89+20*s) % p
        for z in roots((x*x-1)*pow(250, -1, p), p):
            state = mul((x, z), inv, p)
            for j in range(width):
                if state in table:
                    found.add((j*width+table[state]) % d)
                    break
                state = mul(state, jump, p)
    assert sorted(found) == expected

    lifts = []
    for b in expected:
        x, y = read(b, p, 2), read(b+d, p, 2)
        assert x % p == y % p == 0
        t = b+d*(-(x//p)*pow((y-x)//p, -1, p) % p)
        assert read(t, p, 2) == 0
        lifts.append(t % p)
    assert lifts == projected and len(set(lifts)) == 2

screens = [(2741, rows[0][2]), (5483, rows[1][2]+rows[2][2]),
           (32633, rows[3][2]), (157, rows[4][2])]
assert all(pow((b-489) % p, (p-1)//2, p) == p-1
           for p, bs in screens for b in bs)
assert prod(p for p, _ in screens) == 76998796081043
assert prime(1439) and 1439 % 4 == 3
assert read(489+160**2, 1439, 2) == 145*1439

p, T = 5483, 1932
x, z = pell(E+1790*S, p)
assert 1335**2 % p == 250 and (x+1335*z) % p == T
C = T**4+178*T*T+1
assert (C*C+17600*T**4) % p == 0
assert (2*C*(4*T**3+356*T)+70400*T**3) % p == 3084
print("Progression criterion, quadratic escape, and norm obstruction verified")
