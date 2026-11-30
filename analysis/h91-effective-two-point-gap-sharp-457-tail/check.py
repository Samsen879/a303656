from fractions import Fraction as Q
from hashlib import sha256
from math import factorial, isqrt, lcm
from pathlib import Path
from runpy import run_path
import sys

old, trace = sys.argv[1:]
for path, digest in [
    (old, "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"),
    (trace, "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"),
]:
    assert sha256(Path(path).read_bytes()).hexdigest() == digest
run_path(old, run_name="__main__")
v = run_path(trace)
R, M, pell = (v[k] for k in ("R", "M", "powring"))

W = 2*10**7
assert 2*R > 10**116 > 6*W+100
p = 457
assert all(p % d for d in range(2, isqrt(p)+1))
assert pow(-44, 228, p) == p-1 and 21**2+4**2 == p
for k, want in enumerate([(375,426,231), (354,405,143)]):
    y, z = pell(2*(R+M*k), p)
    assert (y*y-250*z*z) % p == 1
    assert (y,z,17*(100*z*z+18)%p) == want

ps = (3,7,11,19,23,31,4259)
for p, want in zip(ps, (1,4,1,4,4,25,1125)):
    q = p*p
    assert pell(M,q) == (1,0)
    z = pell(2*R,q)[1]
    x = 17*457**2
    f = (11*x*x+(100*z*z+18)*x-4) % p
    assert f == want and pow(f,(p-1)//2,p) == 1
    if p == 4259:
        assert (2*(500*z**4+180*z*z)+73) % q == p*4017

# Exact rational checks for 18 < log(beta) < 19 and the gap bounds.
ehi = sum(Q(1,factorial(j)) for j in range(7)) + Q(8,7*factorial(7))
assert ehi < Q(68,25) and Q(68,25)**18 < 2*39480499-1
assert sum(Q(19**j,factorial(j)) for j in range(50)) > 2*39480499
assert sum(Q(7**j,factorial(j)) for j in range(12)) > 457
assert 7*lcm(*(p-1 for p in ps)) < W
assert 29**2*17**3 < (210*10)**2 and 210*64 < 20000
assert 40000*(70*10**6)**3 < 2**100
assert 10-4*18+(6+2*18)*Q(7,5) == -Q(16,5)
print("PASS: frozen 9+47, e73, sharp 457 tail, and gap constants")
