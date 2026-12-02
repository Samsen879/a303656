from hashlib import sha256
from pathlib import Path
from runpy import run_path

assert sha256(Path("verify.py").read_bytes()).hexdigest() == (
    "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
)
s = run_path("verify.py")
R, M, K, T, pell = (s[x] for x in ("R", "M", "K", "T", "powring"))

def F(z, r):
    D = 362*r*r
    return D*(200*z*z + 36 + 11*D) - 16

def target(z):
    return 500*z**4 + 180*z*z + 25

m, j = 1441484000, 16759
assert pell(10*M*T, m) == (1, 0)
z = pell(2*(R + M*K), m)[1]
r, rem = divmod(20*z + j, 181)
assert rem == 0 and r % 10 == 9
v2, rem = divmod(F(z, r), 100)
assert rem == 0
assert [v2 % q for q in (8, 5, 11, 181)] == [1, 1, 3, 65]
assert all(pow(v2, (p-1)//2, p) == 1 for p in (5, 11, 181))
assert R > 100000*j**3  # The positive Pell coordinate Z exceeds R.

z = 115092
assert F(z, 1) == (10*3096809)**2
assert 249554927749**2 + 159539423112**2 == target(z)
