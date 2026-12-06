from fractions import Fraction as F
from math import gcd, isqrt

N, scale = 2**18, 2**40
spf = list(range(N))
for p in range(2, isqrt(N-1)+1):
    if spf[p] == p:
        for n in range(p*p, N, p):
            if spf[n] == n:
                spf[n] = p

total = 0
for p in range(2, N):
    if spf[p] != p or p == 3:
        continue
    d = order = p-1
    while d > 1:
        q = spf[d]
        while order % q == 0 and pow(3**8, order//q, p) == 1:
            order //= q
        while d % q == 0:
            d //= q
    assert pow(3**8, order, p) == 1
    total += (scale+p*order-1)//(p*order)

assert total == 984279177382
assert F(total, scale)+F(1, 3)+F(15, 64) < F(3, 2)
assert F(5, 4)**3 < 2
assert 36*600**2 < 2**25

eps = F(1, 2**100)
assert 2**85 * eps < F(1, 128)
assert eps / 2**25 * (eps/32)**2 / 2 == F(1, 2**336)
assert F(1, 2**336) / 2**40 == F(1, 2**376)

s, t = 3**8+5**8, 3**16+5**8
h = t-s
M, a, k = 1512, 287, 443
lo, hi = 6000000000, 6002000000
b = (a-s)*pow(k, -1, M) % M
assert b == 599 and gcd(k, h*M) == 1

def prime(p):
    return p > 1 and all(p%d for d in range(2, isqrt(p)+1))

ng, Pg = 6001544087, 13546607
assert lo < ng <= hi and ng % M == a
assert ng-s == k*Pg and ng-t == 61*9013*10837
assert all(prime(p) and p%4 == 1 for p in (61,9013,10837))
assert prime(k) and prime(Pg) and k%4 == Pg%4 == 3

nb, P, q1, q2 = 6000204455, 13543583, 24979, 238471
assert lo < nb <= hi and nb % M == a
assert nb-s == k*P and nb-t == q1*q2
assert all(prime(p) and p%4 == 3 for p in (P,q1,q2))
q0 = (k*b-h)*pow(q1, -1, k*M) % (k*M)
P0 = (q1*q0+h)//k
j = (q2-q0)//(k*M)
assert q2 == q0+k*M*j and P == P0+q1*M*j
assert k*M*P0-q1*M*q0 == M*h
assert (lo-t-q1*q0)//(q1*k*M) < j <= (hi-t-q1*q0)//(q1*k*M)

for ell, expected in ((2,0),(3,0),(7,0),(5,1),(41,1),
                      (443,1),(24979,1),(11,2)):
    roots = sum((q0+k*M*j)*(P0+q1*M*j) % ell == 0
                for j in range(ell))
    assert roots == expected

print(total, ng, nb, "decrements 2^-336 additive, 2^-376 relative")
