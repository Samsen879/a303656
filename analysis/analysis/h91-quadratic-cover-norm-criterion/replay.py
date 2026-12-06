from fractions import Fraction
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
E, S, pell, W = (ns[k] for k in ("E", "S", "pell", "W"))
assert pell(E//2, 25) == (1, 4) and pell(S//2, 25) == (1, 0)

def square_in_K(n):
    for d in (1, 10):
        v = Fraction(n, d)
        if (isqrt(v.numerator)**2 == v.numerator
                and isqrt(v.denominator)**2 == v.denominator):
            return True
    return False

a, b = 44**2 + 1100, 45**2 + 1100
assert (a, b) == (3036, 3125)
assert not any(map(square_in_K, (a, b, a*b)))

p = 5483
assert p % 4 == 3 and all(p % j for j in range(2, isqrt(p)+1))
x, z = pell(E+1790*S, p)
T = (x+1335*z) % p
assert 1335**2 % p == 250 and T == 1932
C = T**4+178*T*T+1
assert (C*C+17600*T**4) % p == 0
assert (2*C*(4*T**3+356*T)+70400*T**3) % p == 3084

assert pell(E, 5)[1] == 3 and pell(S, 5) == (1, 0)
assert (4*3**2+1) % 5 == 2
assert W(0) == 1**2+2**2
for z in (3, 8, 26089):
    assert W(z) == (10*z*z+1)**2+4*(4*z*z+1)
    assert not square_in_K(4*z*z+1)
print("Protected controls, constant square classes, and cover checks passed")
