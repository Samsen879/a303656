from math import gcd

R = 325711910198085528830610062016471656069548792375596036800256126308953374926215221730060151779947206951341890575036256
M = 1094676699539239024746596407024893750462971190055258714090303594983547356450906265233693200632403762672822004586418400

def pell(n, q):
    def mul(a, b):
        y, w = a
        x, v = b
        return (y*x+250*w*v) % q, (y*v+w*x) % q
    a, b = (1, 0), (39480499, 2496966)
    while n:
        if n & 1:
            a = mul(a, b)
        b = mul(b, b)
        n //= 2
    return a

for q in (4, 11):
    assert pell(R, q) == pell(M, q) == (1, 0)
q = 4259**2
assert pell(M, q) == (1, 0)
y, w = pell(R, q)
z = 2*y*w % q
assert (2*(500*z**4+180*z*z)+73) % q == 4259*4017
assert [j for j in range(8)
        if (j*(1-j)+11) % 8 in (0, 1, 4)] == [2, 7]

# Exact Pell control at exponent zero. It attains D = 14.
assert 2+7 == 9 and 5**2-14 == 11
assert 5**2+10**2 == 5*25

# A genuine raw norm with an inert common gap factor, off the Pell conic.
z, x, h = 924, 40827253, -6234377
X = 50*z*z+9
e, o = (X-x)//2, (X+x)//2
assert z % 44 == 0 and (e, o) == (930778, 41758031)
assert h*h == e*o+11 and gcd(e, o) == 43
assert 500*z**4+180*z*z+25 == 18824652**2+3177949**2
assert (1+250*z*z) % 43 == 42 and pow(42, 21, 43) == 42
print("e73 verified; D=14 control; inert gcd 43 rejected by Pell")

