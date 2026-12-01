from math import gcd, isqrt, prod

L, n = 2940465204810, 1339546211
s = 3**10 + 5**8
assert n-s == 1036**2 + 36579**2

p = 20771
assert p % 4 == 3 and all(p % d for d in range(2,isqrt(p)+1))
assert L % p
assert pow(3,p-1,p*p) != 1
assert pow(5,p-1,p*p) == 1 and pow(5,p-1,p**3) != 1

p = 23
E = 22 * 9 * (43*59*127)**2
step = E*p
visible = (379,271,1567,163,811,431,827,2287)
assert all(pow(b,L*step,q) == 1 for b in (3,5) for q in visible)
assert all(pow(b,L*step,q**3) == 1
           for b in (3,5) for q in (43,59,127))
assert [pow(b,L*step,p**3) for b in (3,5)] == [4233,6349]
assert all(pow(b,L*step,p*p) == 1 for b in (3,5))

# Keep the original target reads and impose one physical valuation-one class.
M = 216 * prod((7,19,31,11,71) + visible) * (43*59*127)**3
bad = n + M*((s+p-n)*pow(M,-1,p*p) % (p*p))
assert bad % M == n % M and (bad-s) % (p*p) == p
assert gcd(n-s, M) == 1

# A deeper private digit still varies, while the valuation-one read persists.
s1mod = (pow(3,10+L*step,p**3) + 5**8) % (p**3)
assert s1mod != s % (p**3) and (bad-s1mod) % (p*p) == p
