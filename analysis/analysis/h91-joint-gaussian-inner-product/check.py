from hashlib import sha256
from math import gcd, isqrt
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

def norm(g):
    return sum(x*x for x in g)

def mul(g, h):
    a, b = g
    c, d = h
    return a*c-b*d, a*d+b*c

def packet(z, u, w):
    n = 25*(z+u)**2+w*w
    t = 100*z*z+18-4*n
    lam, j = 1600*u*u, 100*u*u-4*w*w+18
    a, C = 2*j-t, j*j+lam*w*w
    S, W = t*t+240, C*C+16*a*(15*a-lam)
    J, f = t*C+240*a-8*lam, n*(15*n+t)-4
    assert S*W-J*J == 16*lam*lam*f
    return n, lam, S, W, J, f

n, lam, S, W, J, f = packet(122, 66, 41)
assert n == 857*1033 and n % 20 == 1
assert all(all(p % d for d in range(2, isqrt(p)+1)) for p in (857,1033))
assert mul((29,4),(32,-3)) == (940,41) and gcd(940,41) == 1
assert mul((29,4),(32,3)) == (916,215)
P, Q = (-1607510,1276524), (-83449206356,176978529480)
assert (norm(P), norm(Q), gcd(*P), gcd(*Q)) == (S,W,2,4)
assert gcd(S,W) == 68 and lam % 17

def has_pi(h):
    x, y = h
    return (4*x+y) % 17 == (4*y-x) % 17 == 0

assert has_pi(P) and has_pi((Q[0],-Q[1])) and not has_pi(Q)
assert 3152556**2 < f < 3152557**2
assert f % 25 == 0 and f//25 % 8 == 1
assert all(pow(f//25 % p,p//2,p) == 1 for p in (5,11,29))
assert tuple(f % p for p in (23,79,131)) == (18,72,99)
assert all(pow(f % p,p//2,p) == 1 for p in (23,79,131))
print("counter", n, S, W, J, f)

_, _, S, W, J, f = packet(12,8,11)
P, Q = (6886,-25140), (-13116076,45763240)
assert norm(P) == S and norm(Q) == W
assert sum(x*y for x,y in zip(P,Q)) == J
assert mul((61,-80),(215,282)) == (35675,2) and f == 35675**2
assert 624**2+3163**2 == 500*12**4+180*12**2+25
print("positive", S, W, J, f)
