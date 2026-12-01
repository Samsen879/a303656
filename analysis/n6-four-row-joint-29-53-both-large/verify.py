import json
from hashlib import sha256
from itertools import product
from pathlib import Path

from rebuild import A, B, C, S, PRIMES, INERT, EXPONENTS
from plus_stock import stock
from phase_quotient import psi

P, Q = PRIMES[-2:]
raw = Path("chart_audit/menu.json").read_bytes()
assert sha256(raw).hexdigest() == (
    "f1775cb066a8ebd7f45f2f8e89829ea5ee84fd364ad800917219d00cc947b648"
)
menu = [(int(r["hex"], 16), r["e"]) for r in json.loads(raw)["menu"]]
low = [r for r in menu[:44] if r[0] not in (2, P, Q)]
assert len(low) == 41 and len(menu[44:]) == 32

def decode(code, blocks):
    n = 1
    for p, cap in blocks:
        code, digit = divmod(code, cap + 1)
        n *= p**digit
    assert code == 0
    return n

high = decode(136898 + (11525 << 18), menu[44:])
F = 2 * P * Q * high
G, rem = divmod(A, 16 * C * P * Q)
assert rem == 0
cQ = high * pow(8 * (G % Q) * pow(3, 22610, Q), -1, Q) % Q

def bit2(x):
    assert x % 2
    return int(x % 8 in (3, 5))

def legbit(x, p):
    v = pow(x, (p-1)//2, p)
    assert v in (1, p-1)
    return int(v == p-1)

assert bit2(3) == legbit(3, 29) == legbit(3, 53) == legbit(3, Q) == 1

def row_mod(U, p, j):
    m = p*p
    for i, E in enumerate(EXPONENTS, 1):
        v = (U*U - pow(3, E, m)) % m
        if not v or (v % p == 0) != bool((i & j).bit_count() % 2):
            return False
    return True

def mask(T, p, j):
    m = p*p
    assert A % p
    accepted = {2*u % m for u in range(m) if row_mod(u, p, j)}
    return {a for a in range(1, m) if a % p and
            (a*a + (A % m)**2 * pow(a, -2, m) + T) % m in accepted}

def labels(T, yQ):
    """Three-bit labels allowed by the small rows, Q root and dyadic head."""
    tw = bit2(F//2)
    masks = [mask(T, p, j) for p, j in ((29, 3), (53, 5))]
    signs = [{legbit(a, p) ^ legbit(F, p) ^ tw for a in xs}
             for p, xs in zip((29, 53), masks)]
    signs.append({legbit(yQ, Q) ^ legbit(cQ, Q) ^ tw})
    return masks, set(product(*signs))

def valuation(v, p):
    assert v > 0
    k = 0
    while v % p == 0:
        v //= p
        k += 1
    return k

def replay(i, j, k, code, expected):
    D = decode(i, low[:20]) * decode(j, low[20:37])
    a = F * D * 3**k
    b, rem = divmod(A, a)
    assert rem == 0
    d = decode(code, stock())
    e, rem = divmod(S, d)
    assert rem == 0
    T = d*d + e*e
    U, rem = divmod(a*a + b*b + T, 2)
    assert rem == 0 and (U % 64, U % 3) == (27, 2)
    n, H = 25+U*U, 25+B*B
    assert H < n <= 2*H

    assert (b-a) % 2 == (e-d) % 2 == 0
    x, y = (b-a)//2, (e-d)//2
    assert U == B + 2*(x*x + y*y)
    g1 = (2*(x*(x+a)-y*(y+d)), 2*(x*(y+d)+y*(x+a)))
    g2 = (2*((x+a)*x-y*(y+d)), 2*((x+a)*(y+d)+y*x))
    assert sum(z*z for z in g1) == U*U - B*B
    assert sum(z*z for z in g2) == U*U - C*C

    yQ = pow(b, -1, Q)
    masks, permitted = labels(T, yQ)
    signature = tuple(bit2(D) ^ legbit(D, p) for p in (29, 53, Q))
    assert signature in permitted
    assert all(a % (p*p) in xs for p, xs in zip((29, 53), masks))

    diffs = [U*U - 3**E for E in EXPONENTS]
    vectors = [tuple(valuation(z, p) for z in diffs) for p in PRIMES]
    rows = [p for r, (p, v) in enumerate(zip(PRIMES, vectors), 1)
            if v == tuple((r & i).bit_count() % 2 for i in range(1, 8))]
    assert rows == [29, 53, P, Q]
    bad = tuple((p, i) for p in INERT for i, v in enumerate(diffs, 1)
                if v % p == 0)
    result = (U % 2**32, 10000*n//H, psi(pow(b, -1, P), yQ), bad,
              sha256(format(U, "x").encode()).hexdigest())
    assert result == expected
    print(result, rows, "mask sizes", list(map(len, masks)),
          "valuation vectors", vectors)

replay(855328, 28483, 5543, 440108549,
       (3792066971, 15584, 503782631, ((31, 3), (31, 7)),
        "e35fd4362025a0a77367e7bc25308e826e8c82126ef6da4a9bac79184e5d9f00"))
replay(1245513, 69698, 5751, 464448353,
       (2076473627, 17876, 779799738, (),
        "0e37bc557911e046504a6e014b54397d224f171bbb93ce803513f483b116ae9a"))
