from fractions import Fraction as F
from math import isqrt

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def mul(a, b, q):
    x, y = a
    z, w = b
    return (x*z + 250*y*w) % q, (x*w + y*z) % q

def power(n, q):
    a, b = (1, 0), (39480499, 2496966)
    while n:
        if n & 1:
            a = mul(a, b, q)
        b = mul(b, b, q)
        n //= 2
    return a

def gate(j, k, q):
    z = power(2*(R + M*k), q)[1]
    return ((10*j-4)*z*z + j*j+j-1) % q

P = 41*103*17923
protected = (3, 7, 11, 19, 23, 31)
for p in protected:
    assert power(2*R, p*p) == power(2*M, p*p) == (1, 0)

for j, p, L, c in [(1,83,41,57), (2,17923,103*17923,14280),
                   (3,11,1,1), (4,19,1,1)]:
    assert p % 4 == 3 and all(p%d for d in range(2, isqrt(p)+1))
    assert P % L == 0 and power(4*M*L, p*p) == (1, 0)
    assert gate(j, 18, p*p) == p*c and 0 < c < p
print("common class", 18, P, "residues", 4731, 255940440, 11, 19)

assert [[r for r in range(41) if gate(j,r,83) == 0]
        for j in (1,2)] == [[16,18], [36,39]]

expected = {11:[(3,36),(7,84)], 19:[(4,42),(14,318)],
            31:[(12,198),(18,762)]}
survival = F(1)
for p in protected:
    roots = [r for r in range(p) if (r*r+r-1) % p == 0]
    lifts = [(r%p,r) for r in range(p*p) if (r*r+r-1) % (p*p) == 0]
    assert sorted(lifts) == expected.get(p, [])
    survival *= 1 - F(p*len(roots)-len(lifts), p*p)
assert 1-survival == F(12402116,41977441)
print("protected trace-index density", 1-survival)

q = 4259**2
assert power(M, q) == (1, 0)
z = power(2*R, q)[1]
assert (2*(500*z**4 + 180*z*z) + 73) % q == 4259*4017
