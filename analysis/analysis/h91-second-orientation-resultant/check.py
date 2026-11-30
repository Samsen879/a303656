from hashlib import sha256
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
orbit = base / "verify.py"
nine = base / "verify_nine.py"
assert sha256(orbit.read_bytes()).hexdigest() == "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(nine.read_bytes()).hexdigest() == "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
data = run_path(str(orbit))
R, M, K, T, pell = (data[k] for k in ("R", "M", "K", "T", "powring"))
p, w, J = 79, 2552059, 6513005139480
q = lcm(200, 125, 275, 725, 23, 131, w, p**3, 4259**2)
assert pell(2*M*J*T*p, q) == (1, 0)
z = pell(2*(R+M*K), q)[1]
assert (2*(500*z**4+180*z*z)+73) % 4259**2 == 4259*4017

def packet(z, u, w):
    n = 25*(z+u)**2+w*w
    t = 100*z*z+18-4*n
    lam, j = 1600*u*u, 100*u*u-4*w*w+18
    a = 2*j-t
    b, C = 15*a-lam, j*j+lam*w*w
    S = t*t+240
    W, H, f = C*C+16*a*b, n*C-8*a, n*(15*n+t)-4
    L, B = 16*lam*(C-120)-480*j*C, C*C*(240-C)
    delta = 240*B*B+16*lam*L*B+C*C*L*L
    assert a*t+lam*n == C and n*n*W == H*H+16*a*a*f
    assert 240*lam*H-C*W == L*a+B
    assert L*L*W-(L*a+B)*(240*L*a-16*lam*L-240*B) == delta
    assert W-240*S == (16*lam-960*j)*t+C*C+960*j*j-57600-32*lam*j
    return n, S, W, H, f, delta

for r, expected in ((7234610, (53,6241,38,6,74)),
                    (397, (8,321348,53,16,18))):
    u = 1276000*w*r
    n, S, W, H, f, delta = packet(z, u, w)
    assert gcd(5*(z+u), w) == 1 and n % 20 == 1 and f % 25 == 0
    assert tuple(f//25 % m for m in (8,5,11,29)) == (1,1,3,1)
    assert (S % 23, f % 23, f % 131) == (11,12,21)
    assert pow(12, 11, 23) == pow(21, 65, 131) == 1
    row = S % p, W % p**3, H % p, f % p, delta % p
    assert row == expected
    print(r, row)

_, S, W, H, f, delta = packet(6030, 8, 11)
prime = 23304109369549
assert S == 4*prime and prime % 4 == 1
assert all(prime % d for d in range(2, isqrt(prime)+1))
assert (W % p**3, H % p, delta % p) == (448404,9,23)
_, _, _, _, f, _ = packet(12, 8, 11)
assert f == 35675**2
assert (61*215+80*282, 61*282-80*215) == (35675,2)
assert 624**2+3163**2 == 500*12**4+180*12**2+25
run_path(str(nine))
