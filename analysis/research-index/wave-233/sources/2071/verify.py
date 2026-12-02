from math import gcd, lcm, prod

P = (7, 19, 31, 11, 71)
H = (23, 43, 47, 59, 67, 79, 83, 103, 107, 127, 271)
T = (151, 163)
S = H + T
M = 216 * prod(P)
a = 644012603
menu = [(4 + 2*j, 8) for j in range(11)] + [(8, 26), (24, 26), (210, 26)]
shifts = [3**c + 5**d for c, d in menu]

assert a % 216 == 179 and all(a % p == 3 for p in P)
assert all(c % 2 == 0 and d % 18 == 8 for c, d in menu)
assert all(gcd(a-s, M) == 1 and (a-s) % 4 == 1 for s in shifts)
assert all(len({s % p for s in shifts}) == 14 for p in S)

def order(b, p):
    return next(j for j in range(1, p) if pow(b, j, p) == 1)

L = lcm(630, *(order(3, p) for p in H))
assert L == 2219785798230
assert [order(pow(3, L, p), p) for p in T] == [5, 9]

# A single physical address rejects the first thirteen at valuation one.
bad, modulus = a, M
for p, s in zip(S, shifts):
    q = p*p
    bad += modulus * ((s+p-bad) * pow(modulus, -1, q) % q)
    modulus *= q
assert all((bad-s) % (p*p) == p for p, s in zip(S, shifts))
assert all((bad-shifts[-1]) % p for p in S)

# Positive norm controls on one original address with all thirteen unit reads.
n = 1339546211
assert n % M == a
for c, u, v in ((10, 1036, 36579), (12, 1216, 36567), (16, 192, 36001)):
    remainder = n - 3**c - 5**8
    assert remainder == u*u + v*v
    assert gcd(remainder, M * prod(S)) == 1
assert all(pow(3,630,p)==pow(5,90,p)==1 for p in P)
assert pow(5,90,216)==1 and pow(3,630,8)==1
for q in S:
    for e in (1,2,3):
        a3=lcm(630,*(order(3,p) for p in S))*prod(p**(e-1) for p in S)
        a5=lcm(90,*(order(5,p) for p in S))*prod(p**(e-1) for p in S)
        assert pow(3,a3,q**e)==pow(5,a5,q**e)==1
print("native panel, sharp CRT obstruction, and occupancy controls verified")
