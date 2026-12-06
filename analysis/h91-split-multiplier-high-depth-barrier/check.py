from fractions import Fraction as F
from hashlib import sha256
from math import factorial, isqrt, lcm
from pathlib import Path
from runpy import run_path
import sys

old, trace = sys.argv[1:]
digests = (
    "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06",
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd",
)
for path, digest in zip((old, trace), digests):
    assert sha256(Path(path).read_bytes()).hexdigest() == digest

run_path(old, run_name="__main__")
v = run_path(trace)
R, M, pell = (v[k] for k in ("R", "M", "powring"))
assert 2*R > 10**116

# Conservative Matveev factor and the old h=17 cutoff margin.
assert F(27,2)*30**6*54*16*3 < 10**16
assert F(16,10)*10**19*5*F(2,10**22)*53 == F(106,125)
assert 33**2-17*8**2 == 1
e_hi = sum(F(1,factorial(j)) for j in range(7)) + F(8,7*factorial(7))
assert e_hi < F(68,25)
assert F(68,25)**18 < 2*39480499-1
assert sum(F(19**j,factorial(j)) for j in range(50)) > 2*39480499

h, r = 17, 457
assert all(r % d for d in range(2, isqrt(r)+1))
assert 21**2 + 4**2 == r
primes = (3,7,11,19,23,31,4259)
assert lcm(*(p-1 for p in primes)) == 2107710
for p, want in zip(primes, (1,4,1,4,4,25,1125)):
    q = p*p
    assert pell(M,q) == (1,0)
    z = pell(2*R,q)[1]
    x = h*r*r
    f = (11*x*x+(100*z*z+18)*x-4) % p
    assert f == want and pow(f,(p-1)//2,p) == 1
    if p == 4259:
        assert (2*(500*z**4+180*z*z)+73) % q == p*4017

def lift(root, target, p, digits):
    for j in range(1,digits):
        modulus = p**j
        assert (target-root*root) % modulus == 0
        digit = ((target-root*root)//modulus)*pow(2*root,-1,p) % p
        root += modulus*digit
    return root

p = r
q = r**6
root = 2*21*pow(4,-1,p) % p
sigma = lift(root,-4,p,6)
for k, want in enumerate([
    (166587,28259524777,2522364458357005),
    (166587,37398548168,1508475400281151),
]):
    z = pell(2*(R+M*k),q)[1]
    B, A = h*(100*z*z+18), 11*h*h
    target = (-4+B*r*r+A*r**4) % q
    c = lift(root,target,p,6)
    correction = (1-B*r*r*pow(8,-1,q)
                    -(A*pow(8,-1,q)+B*B*pow(128,-1,q))*r**4)
    assert c*c % q == target and sigma*correction % q == c
    assert (c%r**2,c%r**4,c) == want
print("PASS: 9+47, e73, seven gates, and native r^2/r^4/r^6")
