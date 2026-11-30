from pathlib import Path
from hashlib import sha256
assert sha256(Path("verify.py").read_bytes()).hexdigest()=="ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
from math import isqrt
from runpy import run_path

v = run_path("verify.py")
R, M, pell = (v[k] for k in ("R", "M", "powring"))

for p, step in [(19, 229), (31, 745), (4259, None)]:
    q = p*p
    assert pell(M, q) == (1, 0)
    z = pell(2*R, q)[1]
    if step is not None:
        assert z == 0 and pow(25, 9, q) == step
    else:
        assert (2*(500*z**4 + 180*z*z) + 73) % q == p*4017
        assert (100*z*z + 18) % p == 380

assert all(2129 % d for d in range(2, isqrt(2129)+1))
assert pow(25, 2129, 4259) == 1 and 25 != 1
assert pow(8, 2129, 4259) == 4258
assert (1773**2 - (11+380-4)) % 4259 == 0
assert (1927**2 - (11*8**2+380*8-4)) % 4259 == 0

def rhs(h, m, p, linear=18):
    x = h*pow(25, m, p) % p
    return (11*x*x + linear*x - 4) % p

def mask(h, p, period):
    squares = {j*j % p for j in range(p)}
    return {m for m in range(period) if rhs(h, m, p) in squares}

assert mask(13, 19, 9) == {1, 3, 7}
assert mask(13, 31, 3) == {2}
assert rhs(13, 3, 19) == 5 and rhs(13, 2, 31) == 25
A = [{m % 3 for m in mask(h, 19, 9)} for h in range(1, 19)]
B = [mask(h, 31, 3) for h in range(1, 31)]
assert all(A) and all(B)
assert sum(not (a & b) for a in A for b in B) == 54
assert [rhs(5, 1, p, b) for p, b in
        [(19, 18), (31, 18), (4259, 380)]] == [5, 25, 2162]
