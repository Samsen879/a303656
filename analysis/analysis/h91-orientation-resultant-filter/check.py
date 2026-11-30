from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
from runpy import run_path

base = Path(__file__).resolve().parent
orbit = base / "verify.py"
nine = base / "verify_nine.py"
assert sha256(orbit.read_bytes()).hexdigest() == "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"
assert sha256(nine.read_bytes()).hexdigest() == "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"
d = run_path(str(orbit))
R, M, K, T, pell = (d[k] for k in ("R", "M", "K", "T", "powring"))
w, J = 2552059, 6513005139480
q = lcm(800, 500, 1100, 2900, 131, w, 23**3, 4259**2)
assert pell(46*M*J*T, q) == (1, 0)
Z = pell(2*(R+M*K), q)[1]
assert (2*(500*Z**4+180*Z**2)+73) % 4259**2 == 4259*4017

def packet(z, u, w):
    n = 25*(z+u)**2+w*w
    t = 100*z*z+18-4*n
    lam, j = 1600*u*u, 100*u*u-4*w*w+18
    a, b = j*j-240+lam*w*w, 480*j-8*lam
    S, h, f = t*t+240, n*t-8, n*(15*n+t)-4
    assert lam*h-(a*t+b) == (t-2*j)*S
    assert n*n*S == h*h+16*f
    return n, S, h, f, 240*a*a+b*b

for r, expected in ((97683, (10051,2,17,15,3)),
                    (397, (8774,16,12,18,84))):
    u = 1276000*w*r
    n, S, h, f, delta = packet(Z, u, w)
    assert gcd(5*(Z+u), w) == 1 and n % 20 == 1 and f % 25 == 0
    assert tuple(f//25 % p for p in (8,5,11,29)) == (1,1,3,1)
    row = S % 23**3, h % 23, f % 23, delta % 23, 4*f % 131
    assert row == expected and pow(row[-1], 65, 131) == 1
    print(row)

n, S, h, f, delta = packet(12, 8, 11)
assert (61*215+80*282, 61*282-80*215) == (35675, 2)
assert n == 61**2+80**2 and f == 35675**2
assert S == 6886**2+25140**2 and gcd(S, delta**2) == 4
assert 624**2+3163**2 == 500*12**4+180*12**2+25
run_path(str(nine))
