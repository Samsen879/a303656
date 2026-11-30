from math import isqrt
from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[key] for key in ("R", "M", "pell"))
p, T, k = 823, 103, 42
q = p**3
assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p)+1))

def W(z):
    return 100*z**4 + 36*z*z + 5

u, z = pell(2*(R+M*k), q)
g, h = pell(2*M*T, q)
assert (u, z) == (289693072, 279103589)
assert (g, h) == (362371016, 342552352)
assert (g % p, h % p) == (1, 0)

dz = ((g-1)*z + u*h) // p
assert dz % p == 289
assert (400*z**3 + 72*z)*dz % p == 393
assert z % p**2 == 44041 and W(z) % p**2 == p*624
assert 3*z*pow(4*z*z+1, -1, p) % p == 55

j = -624*pow(393, -1, p) % p
assert j == 790 and k+T*j == 81412
_, z = pell(2*(R+M*(k+T*j)), q)
assert z == 537444935 and W(z) % q == p*p*107
A = 4*z*z+1
a = (3*z+p)*pow(A, -1, q) % q
H = p*522
assert (a, H) == (530316565, 429606)
assert (A*a*a - 6*z*a + 25*z*z+5) % q == H*H % q == 48090359
assert 2*A*522 % p != 0
print('k=42 blocks at depth 2; 822/823 index classes excluded; k=81412 locally lifts')
