from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt

C, rem = divmod(3**540 + 5**270 + 7986363 - 3**113 - 5**200,
                441 * 39929)
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
a, b = 3**270, 5**135
W = a*a + b*b
assert gcd(a, b) == gcd(W, C) == 1 and a != b and W < 2**856

Y, H, J = 2**400, 2**194, 2**193
assert 2*Y < isqrt(C)
assert 428*H*(H+1) + 856*J*(J+1) < 800*2**388
assert H*J//2 == 2**386
assert 3*301 < 2**10 and 3*2**388 - 2**17 > 2**389

K = Fraction(1)
for p in range(2, 512):
    if any(p % q == 0 for q in range(2, isqrt(p)+1)):
        continue
    j = 0
    while (j+2)**9 > p*(j+1)**9:
        j += 1
    K *= Fraction((j+1)**9, p**j)
assert K < 2**209 and 833 + 209 < 9*116

def power(z, n, p):
    def mul(x, y):
        return ((x[0]*y[0]-x[1]*y[1]) % p,
                (x[0]*y[1]+x[1]*y[0]) % p)
    out = (1, 0)
    while n:
        if n & 1:
            out = mul(out, z)
        z = mul(z, z)
        n //= 2
    return out

p = 23
assert all(p % q for q in range(2, isqrt(p)+1))
z, zbar = (a % p, b % p), (a % p, -b % p)
v = pow(W, -1, p)
rho = ((a*a-b*b)*v % p, 2*a*b*v % p)
assert power(rho, 24, p) == (1, 0)
assert all(power(rho, j, p) != (1, 0) for j in (8, 12))
assert pow(W, 22, p) == 1 and all(pow(W, j, p) != 1 for j in (2, 11))
assert power(z, 528, p) == (1, 0)
assert all(power(z, 528//q, p) != (1, 0) for q in (2, 3, 11))

for N in (23*19, 5*23**2):
    m = N//p
    offsets = (0, 1, 24, 528)
    assert [power(rho, N+m+j, p) == (1, 0) for j in offsets] == [
        True, False, True, True
    ]
    assert [power(z, N, p) == power(zbar, m+j, p) for j in offsets] == [
        True, False, False, True
    ]
assert 5*23**2 == 23**2 + 46**2
print("PASS")
