from fractions import Fraction
from hashlib import sha256
from math import ceil, floor, gcd, isqrt
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
orbit = base / "verify.py"
nine = base / "verify_nine.py"
assert sha256(orbit.read_bytes()).hexdigest() == "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(nine.read_bytes()).hexdigest() == "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
v = run_path(str(orbit))
R, M, K, T, pell = (v[k] for k in ("R", "M", "K", "T", "powring"))
q = 4259**2
assert pell(2*M*T, q) == (1, 0)
z = pell(2*(R+M*K), q)[1]
assert (2*(500*z**4+180*z**2)+73) % q == 4259*4017
run_path(str(nine))

def packet(z, u, w):
    n = 25*(z+u)**2+w*w
    e = 100*z*z+18+11*n
    t = e-15*n
    lam, j = 1600*u*u, 100*u*u-4*w*w+18
    a, C = 2*j-t, j*j+lam*w*w
    return n, e, lam, t*t+240, C*C+16*a*(15*a-lam), t*C+240*a-8*lam

def read(x, y, J, lam):
    m = x*x+y*y
    return m, -J*y*pow(4*lam*x, -1, m) % m

def join(A, B):
    m, x = A
    n, y = B
    inv = pow(m, -1, n)
    return m*n, [s+m*((t-s)*inv % n)
                 for s in (x, -x % m) for t in (y, -y % n)]

def hits(data, lower, upper):
    m, residues = data
    return sorted({c for r in residues
                   for c in range(lower+(r-lower) % m, upper+1, m)})

def interval(n, e, r):
    a, b = r*n, e/r
    return ceil(min(a,b)-2), floor((a+b)/2)

n, e, lam, S, W, J = packet(122,66,41)
for p in (17,857,1033,9413):
    assert all(p%d for d in range(2,isqrt(p)+1))
assert n == 857*1033 and gcd(S,W) == 68 and lam % 17
assert S%17 == W%17 == S%9413 == 0
assert S%289 and W%289 and S%9413**2
assert S == 1607510**2+1276524**2 and gcd(1607510,1276524) == 2
assert W == 83449206356**2+176978529480**2 and gcd(83449206356,176978529480) == 4
bounds = interval(n,e,Fraction(15,4))
other = read(97,2,J,lam)
low = hits(join(read(4,1,J,lam),other), *bounds)
high = hits(join(read(15,8,J,lam),other), *bounds)
assert low == [2996402,3024641,3056157,3084396,3156423] and not high
print("negative", bounds, low, high)

n, e, lam, S, W, J = packet(12,8,11)
for p in (5273,101):
    assert all(p%d for d in range(2,isqrt(p)+1))
assert S%5273 == W%101 == 0 and S%5273**2 and W%101**2
bounds = interval(n,e,Fraction(7,2))
positive = hits(join(read(67,28,J,lam),read(10,1,J,lam)), *bounds)
assert positive == [35675]
assert n == 61**2+80**2 and e == 215**2+282**2
assert (61*215+80*282,61*282-80*215) == (35675,2)
assert 624**2+3163**2 == 500*12**4+180*12**2+25
print("positive", bounds, positive)
