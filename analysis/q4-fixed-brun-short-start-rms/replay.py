from fractions import Fraction
from math import gcd

P = 216 * 65
L = 4 * P
N, M = 10**56, 50 * L

def lift(n, residue):
    return n + (residue - n) % M

C1, C2, T = lift(8*N, 7), lift(N**18, 7), lift(5*N, 1088817)
a = T*C1*C2 - 8
b, r = (a+C1)//2, (C2-C1)//2
X = 25*a*a
assert 13**2000 <= X < 17**2000 and a % 125 == 25
assert Fraction(6, 9) * Fraction(14, 25) == Fraction(28, 75)
ds = (1, 5, 13, 65)

def fibers(B, phase):
    q = a*a + B*B
    assert X < 32*q <= 2*X and gcd(a, B) == 1
    c0 = (-4*pow(B, -1, a)) % a
    e0 = (4+B*c0)//a
    assert a*e0 - B*c0 == 4
    aa, bb, cc, ee = (z % L for z in (a, B, c0, e0))
    out = {d: set() for d in ds}
    for t in range(L):
        c, e = cc+aa*t, ee+bb*t
        if c % 2 or e % 2:
            continue
        m = (36*(aa*aa+bb*bb) + c*c + e*e - 48)//4
        if m % 216 == phase:
            for d in ds:
                if m*(m+24) % d == 0:
                    out[d].add(t)
    for F in out.values():
        assert F == {t+k*P for t in F if t < P for k in range(4)}
    return out

for phase in (73, 181):
    rows = {j: fibers(b+j*r, phase) for j in (-1, 0, 1, 2)}
    counts = [520, 312, 160, 96]
    assert all([len(row[d]) for d in ds] == counts
               for row in rows.values())
    left, right = rows[0][65], rows[1][65]
    overlap = sum(t < P for t in left & right)
    assert overlap == 24
    assert sum((v-u) % P == 0 for u in left for v in right) == 384
    assert all(gcd(a, (j-i)*r) == 25
               for i,j in ((0,1), (-1,2), (0,2), (-1,1)))
    print(phase, counts, overlap)
