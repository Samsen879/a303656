from pathlib import Path
from hashlib import sha256
assert sha256(Path("verify.py").read_bytes()).hexdigest() == "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
from math import gcd, isqrt
from runpy import run_path

s = run_path("verify.py")
R, M, P = (s[n] for n in ("R", "M", "powring"))
p, period = 5483, 2741
assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))
assert pow(10, (p-1)//2, p) == 1

def W(k, q):
    z = P(2*(R+M*k), q)[1]
    return (100*z**4 + 36*z*z + 5) % q

step = P(2*M*period, p*p)
assert step == (1, 3158208)
start = (a, b) = P(2*R, p)
g, h = P(2*M, p)
roots = []
for j in range(period):
    if (100*b**4 + 36*b*b + 5) % p == 0:
        roots.append(j)
    a, b = (a*g+250*b*h) % p, (a*h+b*g) % p
    assert ((a, b) == start) == (j == period-1)
assert roots == [2, 2610]
assert all(gcd(period*p, r) == 1 for r in s["bans"])

for name, stride, rows in [
    ("K", "T", [(2,2695,4895,491,4468), (2610,1790,2806,4992,3903)]),
    ("K0", "A", [(2,274,2678,152,1786), (2610,2671,4936,5331,3784)]),
]:
    c, m = s[name], s[stride]
    assert gcd(m, period*p) == 1
    for r, u, b, d, bad in rows:
        k = c+m*u
        assert k % period == r
        assert W(k, p*p) == p*b
        assert W(k+m*period, p*p) == p*((b+d) % p)
        assert (-b*pow(d, -1, p)) % p == bad

for u, q, unit in [(274,p*p,p*2678), (4895700,p**3,p*p*4491)]:
    assert all(u % r != d for r, d in s["bans"].items())
    k = s["K0"] + s["A"]*u
    assert W(k, q) == unit
    assert (10*W(k, 4259**2)+23) % 4259**2 == 4259*4017
    assert W(k, 4259) == 2979
assert pow(2979, 2129, 4259) == 4258
