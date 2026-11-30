from fractions import Fraction as F
from math import gcd, isqrt, prod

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

# Each tuple lists (root address, value/p, step difference/p) mod p.
rows = [
    (1, 83, 41, [(16,66,0), (18,57,0)]),
    (2, 83, 41, [(36,79,0), (39,8,0)]),
    (1, 198851, 73, [(53,143381,114030)]),
    (1, 160019, 127, [(38,156121,71555), (52,65208,88464)]),
    (1, 1783, 223, [(110,371,1573), (119,1685,210)]),
    (2, 17923, 103, [(18,14280,11823)]),
    (2, 18127, 103, [(23,10636,11312), (96,11736,6815)]),
]
for j, p, L, roots in rows:
    assert p % 4 == 3 and all(p%d for d in range(2, isqrt(p)+1))
    assert all(L%d for d in range(2, isqrt(L)+1))
    assert power(4*M*L, p) == (1, 0) and power(4*M, p) != (1, 0)
    assert [r for r in range(L) if gate(j, r, p) == 0] == [
        r for r, _, _ in roots
    ]
    assert gate(j, 0, p) != 0
    assert (power(4*M*L, p*p) == (1, 0)) == (p == 83)
    for r, c, d in roots:
        assert gate(j, r, p*p) == p*c
        assert gate(j, r+L, p*p) == p*((c+d) % p)
        assert c and (bool(d) == (p != 83))

period = 41*103*17923
for j, p, c in [(1, 83, 57), (2, 17923, 14280)]:
    assert power(4*M*period, p*p) == (1, 0)
    assert gate(j, 18, p*p) == p*c
print("joint class", 18, period, "residues", 83*57, 17923*14280)

blocks = [41, 73*198851, 127*160019, 223*1783, 103*17923*18127]
assert all(gcd(a,b) == 1 for i,a in enumerate(blocks) for b in blocks[:i])
def addresses(row):
    return {r for r, _, _ in row[3]}
assert addresses(rows[0]).isdisjoint(addresses(rows[1]))
assert addresses(rows[-2]).isdisjoint(addresses(rows[-1]))

def mass(row):
    _, p, L, roots = row
    return F(len(roots)*(p-1), L*p)

x = 1 - prod(1-mass(row) for row in rows[2:5])
y = sum(mass(row) for row in rows[5:])
density = F(2,41)*(x+y) + F(37,41)*x*y
print("joint valuation-one density", density)
print("common avoiding period", 41*73*127*223*103)

q = 4259**2
assert power(M, q) == (1, 0)
z = power(2*R, q)[1]
assert (2*(500*z**4 + 180*z*z) + 73) % q == 4259*4017
