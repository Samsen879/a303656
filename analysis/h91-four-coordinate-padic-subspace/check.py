from hashlib import sha256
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
assert 2*R > 10**116
assert 212*60**3 < 5*10**7

h, r = 17, 13*113
x = h*r*r
assert 2*x == 73370674
def scalar(z):
    return 11*x*x + (100*z*z+18)*x - 4

for p, want in zip((3,7,11,19,23,31,4259), (1,2,1,16,4,20,904)):
    q = p*p
    assert pell(M, q) == (1,0)
    z = pell(2*R, q)[1]
    assert scalar(z) % p == want
    assert pow(want, (p-1)//2, p) == 1
    if p == 4259:
        assert (2*(500*z**4+180*z*z)+73) % q == p*4017

for p, want in [(13,[29,140]), (113,[3420,9349])]:
    q = p*p
    assert [c for c in range(q) if (c*c+4)%q == 0] == want
    for k in (0,1):
        z = pell(2*(R+M*k), q)[1]
        assert scalar(z) % q == q-4

print("PASS: frozen 9+47, e73, seven gates, and two-prime support")
