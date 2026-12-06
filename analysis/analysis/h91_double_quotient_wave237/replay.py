from hashlib import sha256
from math import isqrt
from pathlib import Path
import sys

src = Path(sys.argv[1]).read_bytes()
assert sha256(src).hexdigest() == (
    "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
)
ns = {}
exec(compile(src, sys.argv[1], "exec"), ns)
E, S, pell, W = (ns[j] for j in ("E", "S", "pell", "W"))
assert pell(E, 10)[1] == 8 and pell(S, 10) == (1, 0)
assert pell(E//2, 25) == (1, 4) and pell(S//2, 25) == (1, 0)

B = 25*11**5

def G(s):
    return 4*s**4 + 198*s*s - 1331

def divisors(n):
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            yield d
            if d*d != n:
                yield n//d

def decode(s, e):
    k, rem = divmod(25*e*e-11, s)
    if rem or k < 22 or k % 4 != 2 or k % 25 not in (3, 22):
        return None
    c = (k*k-9)//5
    M = (c*c-5)//4
    if e*e > M:
        return None
    z, rem = divmod(k**3//4-9*k//2+s, 50*e)
    return k, c, M, z, rem

assert 2255 % 11 == 0 and 25*11**2-11 == 22*137
assert G(137) % 11 == 3
assert 11*(B+1) < 7000**2 and 25*42000**2 < 8**12

short_s = []
for s in range(1, 201):
    if s % 50 in (13, 37):
        for e in divisors(G(s)):
            row = decode(s, e)
            if row is not None:
                short_s.append((s, e, row[0], row[4]))
assert short_s == [(37, 25, 422, 1000)]

short_h = []
for h in range(1, 101):
    for s in divisors(abs(11*(B-h*h))):
        if s % 50 not in (13, 37) or G(s) % h:
            continue
        e = G(s)//h
        row = decode(s, e)
        if row is None or row[4] or row[3] <= 0:
            continue
        k, c, M, z, _ = row
        assert M % e == 0 and e+M//e == 2*k*z
        y = M//e-e
        assert W(z) == (10*z*z-c)**2 + y*y
        short_h.append((h, s, e, k, z))
assert [row[:4] for row in short_h] == [
    (25, 80513, 6723323725049111855, 14035957519844082764523409798511278)
]
z = short_h[0][4]
assert z % 10 == 6 and isqrt(250*z*z+1)**2 != 250*z*z+1
print("Protected controls and both bounded quotient searches verified")
