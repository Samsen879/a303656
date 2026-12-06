from fractions import Fraction as F
from math import gcd, isqrt
from runpy import run_path

v = run_path("base_plane_verify.py")
R, M, pell = (v[x] for x in ("R", "M", "pell"))

def W(z):
    return 100*z**4 + 36*z*z + 5

def orbit(p):
    base = (u, z) = pell(2*R, p)
    g, h = pell(2*M, p)
    roots = []
    for k in range(p+1):
        if W(z) % p == 0:
            roots.append(k)
        u, z = (u*g+250*z*h) % p, (u*h+z*g) % p
        if (u, z) == base:
            return k+1, roots
    raise AssertionError(p)

def first_lifts(p, T, roots):
    g, h = pell(2*M*T, p*p)
    assert (g % p, h % p) == (1, 0)
    out = []
    for k in roots:
        u, z = pell(2*(R+M*k), p*p)
        carry = W(z) % (p*p) // p
        dz = ((g-1)*z+u*h)//p
        D = (400*z**3+72*z)*dz % p
        j = -carry*pow(D, -1, p) % p
        lift = k+T*j
        assert W(pell(2*(R+M*lift), p*p)[1]) % (p*p) == 0
        out.append(lift % p)
    return out

p, q, T = 839, 45307, 419
S, V = [36, 55], [408, 438]
assert orbit(p) == (T, S) and orbit(q) == (p, V)
C = first_lifts(p, T, S)
assert C == [428, 418]
assert first_lifts(q, p, V) == [27569, 27626]

B = T*p*q
touching = []
for r in range(3, q+1, 4):
    if gcd(r*(r-1)*(r+1), B) == 1:
        continue
    if any(r % d == 0 for d in range(2, isqrt(r)+1)):
        continue
    order, roots = orbit(r)
    if roots and gcd(r*order, B) > 1:
        touching.append((r, order))
assert touching == [(p, T), (q, p)]

joint = sum(
    (1-F(2,T) + F(C.count(t)*p,T*(p+1))) *
    (F(1,q+1) if t in V else 1)
    for t in range(p)
)/p
naive = (1-F(2*p,T*(p+1)))*(1-F(2*q,p*(q+1)))
assert joint == F(1660459213783, 1672400060940)
assert joint-naive == F(45307, 3344800121880)
print(joint, joint-naive)
