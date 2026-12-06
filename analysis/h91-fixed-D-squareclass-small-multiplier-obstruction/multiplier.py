from pathlib import Path
from hashlib import sha256
assert sha256(Path("verify.py").read_bytes()).hexdigest()=="ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
from runpy import run_path

v = run_path("verify.py")
R, M, pell = (v[k] for k in ("R", "M", "powring"))
p = 4259
q = p*p
assert pell(M, q) == (1, 0)
z2 = pell(2*R, q)[1]**2 % q
W = (100*z2*z2+36*z2+5) % q
assert z2 == 12312006 and (10*W+23) % q == p*4017
assert pow(W % p, (p-1)//2, p) == p-1

for h, count, bad, good, c in [
    (1, 2114, 5, 1, 11254051),
    (5, 2114, 3, 1, 2535745),
    (13, 2144, 1, 3, 4482001),
]:
    def rhs(r):
        x = h*r*r
        return 11*x*x+(100*z2+18)*x-4

    signs = [pow(rhs(r) % p, (p-1)//2, p) for r in range(p)]
    assert signs.count(1) == count and 0 not in signs
    assert signs[bad] == p-1 and (c*c-rhs(good)) % q == 0
