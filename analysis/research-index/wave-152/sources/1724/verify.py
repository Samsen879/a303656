from fractions import Fraction as Q
from hashlib import sha256
from math import gcd, isqrt, lcm
from pathlib import Path
from runpy import run_path

root = Path(__file__).resolve().parent
for name, digest in [
    ("verify_nine.py", "17cc0683829590fd8f9afe92e7ec4e6ba2f9ed12a6315cdd18be67e2da082e06"),
    ("verify_frozen.py", "ad67432f1dee4ed1bbe1188cfd202386528b22a8ee8adc5fe6e9f21f4c0fbbfd"),
]:
    path = root / name
    assert sha256(path.read_bytes()).hexdigest() == digest
    src = run_path(str(path))

def slope(B, A, C):
    g = gcd(A, C)
    r, s = A // g, C // g
    d, n = r*r + s*s, A*A + C*C
    L = isqrt(n*(100*B*B + 11*n))
    assert L*L == n*(100*B*B + 11*n)
    return g, r, s, d, n, L

for B, A, C, p in [(2297,12768,1710,3), (2297,12882,0,3),
                   (2297,11704,5054,7), (3061,16472,6106,71)]:
    g, r, s, d, n, L = slope(B, A, C)
    assert g % p == 0 and g % (p*p) and (10*B*d) % p
    assert all((11*y**4 + 18*y*y - 4) % p for y in range(p))

R, M, K, T, pell = (src[k] for k in ("R","M","K","T","powring"))
E = 2*(R + M*(K + 67434*T))
for i, p, c in src["rows"]:
    zp = pell(E, p*p)[1]
    assert ((10*i-4)*zp*zp + i*i+i-1) % (p*p) == p*c

B, A, C = 2297, 12768, 1710
g, r, s, d, n, L = slope(B, A, C)
X = 8023246991182750815275863657068321681197073409
W = 3610928766665609721354328038376828982176962114
det = abs(A*W-C*X)
den = 8*L**3
assert det and gcd(B, den) == 1
q = lcm(B*det, 3*B*den, B**5, B*961147000, 4259**2, B*7*31*43*13)
z = pell(E, q)[1]
assert z % B == 2144
assert (2*(500*z**4 + 180*z*z)+73) % 4259**2 == 4259*4017
j = (z-2144)//B
x, w = A*j+X, C*j+W
assert gcd(x,w) == 1 and x % 5 == 0 and (x*x+w*w) % 20 == 1

def source(w):
    N, n1 = x*x+w*w, 2*(A*x+C*w)
    e0, e1, e2 = 11*n+100*B*B, 11*n1+200*B*z, 100*z*z+18+11*N
    g1 = Q(n*e1+n1*e0, 2*L)
    G = (n*e2+n1*e1+N*e0-g1*g1)/(2*L)
    mu, J = r*x+s*w, r*w-s*x
    h, y, kappa = Q(n,L), Q(10*(B*g*mu-n*z),L), Q(B*J,g*d)
    V = h*(9+Q(11,2)*y*y-50*kappa*kappa)-10*y*z
    f = N*e2-4
    assert G == (N-y*y)/h+V
    assert f-G*G == 11*y**4+(100*z*z+18)*y*y-4-V*V
    return f,G,mu,J,y

f,G,mu,J,y = source(w)
assert G.denominator == 1 and f % 25 == G % 5 == 0
assert (f-G*G) % B**4 == 0
assert (mu%3,J%3,y%3,f%3,G%3,(f-G*G)%3) == (1,0,1,1,0,1)
_,H,_,J,_ = source(w+20)
assert J % 3 == 2 and H.denominator % 9 in (3,6)
print("four fixed slopes excluded; protected control passes 2297^4; v3(H)=-1")
