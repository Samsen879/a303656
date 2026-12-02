from math import gcd, prod

P = (7, 19, 31, 11, 71)
extra = (43, 127, 271)
M = 216 * prod(P + extra)
n = 1339546211
assert M == 1029341748021048
assert n % 216 == 179 and all(n % p == 3 for p in P)
assert tuple(n % p for p in extra) == (20, 122, 257)
for p in P + extra:
    assert pow(3, 630, p) == pow(5, 1890, p) == 1
assert pow(5, 1890, 216) == 1
assert (n - 3**10 - 5**8) % 4 == 1
assert gcd(n - 3**10 - 5**8, M) == 1
for c, u, v in ((10, 1036, 36579), (12, 1216, 36567), (16, 192, 36001)):
    t = n - 3**c - 5**8
    assert t == u*u + v*v and gcd(t, M) == 1
t = n - 3**14 - 5**8
assert t % 127 == 0 and t % 127**2 != 0
# A single live exponent class for the reduced, simpler modulus 216.
from math import isqrt
for c,L in ((10,(1339096537,)),(12,(5,267724829)),(16,(5,541,479153))):
    assert c%2==0 and c>=3 and 8%18==8
    t=n-3**c-5**8
    assert t==prod(L) and t%216==(n-3**10-5**8)%216
    assert all(q%4==1 and all(q%p for p in range(2,isqrt(q)+1)) for q in L)
print("three native norm hits; on the reduced cell, all are split-only in one live class")

