import json
from hashlib import sha256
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
    value = 1
    for p, cap in blocks:
        code, digit = divmod(code, cap + 1)
        value *= p**digit
    assert code == 0
    return value

high = decode(136898 + (11525 << 18), menu[44:])
a = (2 * P * Q * high * decode(1209663, low[:20])
     * decode(6477, low[20:37]) * 3**5703)
b, rem = divmod(A, a)
assert rem == 0
d = decode(503365290, stock())
e, rem = divmod(S, d)
assert rem == 0

U, rem = divmod(a*a + b*b + d*d + e*e, 2)
assert rem == 0
n, H = 25 + U*U, 25 + B*B
assert H < n <= 2*H
assert (U % 64, U % 3, U % 2**32) == (27, 2, 1473732379)
assert 10000*n//H == 16983
assert psi(pow(b, -1, P), pow(b, -1, Q)) == 3236558643
assert (a % 841, (d*d + e*e) % 841, U % 841) == (30, 85, 579)

assert (b-a) % 2 == (e-d) % 2 == 0
x, y = (b-a)//2, (e-d)//2
assert U == B + 2*(x*x + y*y)
g1 = (2*(x*(x+a)-y*(y+d)), 2*(x*(y+d)+y*(x+a)))
g2 = (2*((x+a)*x-y*(y+d)), 2*((x+a)*(y+d)+y*x))
assert sum(z*z for z in g1) == U*U - B*B
assert sum(z*z for z in g2) == U*U - C*C

def valuation(v, p):
    assert v > 0
    k = 0
    while v % p == 0:
        k += 1
        v //= p
    return k

diffs = [U*U - 3**E for E in EXPONENTS]
vectors = [tuple(valuation(v, p) for v in diffs) for p in PRIMES]
rows = [p for j, (p, v) in enumerate(zip(PRIMES, vectors), 1)
        if v == tuple((i & j).bit_count() % 2 for i in range(1, 8))]
assert rows == [29, P, Q]
assert all(v % p for p in INERT for v in diffs)

digest = sha256(format(U, "x").encode()).hexdigest()
assert digest == "77909057608f0fc0f75ad9deac472bfb68ee0bf2778de4b13ad60232a83cab95"
print("VERIFIED", U % 2**32, rows, "42 inert checks", digest)
