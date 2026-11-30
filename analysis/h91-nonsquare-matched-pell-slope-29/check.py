from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
from runpy import run_path

assert sha256(Path("verify.py").read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
s = run_path("verify.py")
R, M, K, T, pell = (s[x] for x in ("R", "M", "K", "T", "powring"))

def F(z, r):
    D = 58*r*r
    return D*(200*z*z + 36 + 11*D) - 16

q, j = 37004000, 377
assert pell(10*M*T, q) == (1, 0)
z = pell(2*(R+M*K), q)[1]
r, rem = divmod(10*z+j, 29)
assert rem == 0 and r%10 == 3
v2, rem = divmod(F(z, r), 100)
assert rem == 0 and [v2%m for m in (8,5,11,29)] == [1,1,9,1]
assert R > 11000000000*(1+j)**5
print("native residues", [v2%m for m in (8,5,11,29)])

# Exact integer Pell controls, separate from the protected suborbit.
Y, z = 1, 0
for _ in range(8):
    Y, z = 39480499*Y+250*2496966*z, 2496966*Y+39480499*z
assert Y*Y-250*z*z == 1
for j in (-167, 7):
    r, rem = divmod(10*z+j, 29)
    assert rem == 0 and r%10 in (3,7)
    assert z >= 11000000000*(1+abs(j))**5
    s0 = Q(400*z*z+51*j*z,29)+Q(1199*j*j,23200)+Q(9,10)
    v = Q(550*j*j,80000)+Q(9,20)
    assert F(z,r) == 10*s0*s0+4*v*j*(10*z+j)-40*v*v-16
    assert isqrt(F(z,r))**2 != F(z,r)
    print("finite Pell control", j)
