from hashlib import sha256
from math import isqrt
from pathlib import Path
import sys

source = Path(sys.argv[1]).read_bytes()
assert sha256(source).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
)
ns = {}
exec(compile(source, sys.argv[1], "exec"), ns)
E, S, pell, mul, W = (ns[a] for a in ("E", "S", "pell", "mul", "W"))
assert pell(E//2, 25) == (1, 4) and pell(S//2, 25) == (1, 0)

left, count, packet = S, 0, []
for p in range(2, 17924):
    if left % p:
        continue
    assert all(p % j for j in range(2, isqrt(p)+1))
    e = 0
    while left % p == 0:
        left //= p
        e += 1
    count += 1
    if p % 4 != 3:
        continue
    step, state, power = pell(S, p), pell(E, p), (1, 0)
    for d in range(1, p+2):
        assert W(state[1]) % p
        state, power = mul(state, step, p), mul(power, step, p)
        if power == (1, 0):
            break
    assert power == (1, 0)
    packet.append((p, e, d))

assert left == 1 and count == 98
assert (len(packet), sum(d for _, _, d in packet)) == (74, 75)
assert sha256(repr(packet).encode()).hexdigest() == (
    "add442aedf4515965b5e9592bef5085fd2fbcbfdcfb9139e85065636aefe341d"
)

p, d, r = 1439, 719, 205
assert all(l % i for l in (p, d) for i in range(2, isqrt(l)+1))
assert pell(S, p) != (1, 0) and pell(S*d, p*p) == (1, 1188614)

def read(t, n):
    m = p**n
    return W(pell(E+S*t, m)[1]) % m

assert read(r, 2) == 276*p
assert (read(r+d, 2)-read(r, 2))//p % p == 516
assert 1010400 == r + 1405*d
assert read(1010400, 3) == 757*p*p
print("Protected checks, all inert step divisors, and frozen repair verified")
