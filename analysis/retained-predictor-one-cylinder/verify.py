from fractions import Fraction as F
from math import isqrt, prod

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))

def order_certificate(a, p, factors):
    k = prod(factors)
    assert all(prime(r) for r in factors)
    assert pow(a, k, p) == 1
    assert all(pow(a, k // r, p) != 1 for r in set(factors))
    return k

p, q = 81944351, 78939491
assert all(prime(r) and r % 4 == 3 and 2**26 < r < 2**29
           for r in (p, q))
assert order_certificate(3, p, [61, 401]) == 24461
assert order_certificate(3, q, [5, 7, 61]) == 2135
k = order_certificate(5**18, p, [5, 5, 61, 67, 401])
assert k == 40972175

old = [r for r in range(7, 35802, 4) if prime(r)]
assert len(old) == 1913 and prod(F(r, r-1) for r in old) < F(5, 2)
assert F(270760259111, 10**12) + F(19, 1000) < F(3, 10)
R, P, gamma, C = F(204, 1000), F(1, 216), F(10, 7), F(25, 7)
assert F(203071536740874548, 10**18) + F(3, 2**1200) < R
c = F(q-1, q)
assert (R*gamma*C*c*c/(p*k))**2 * F(7,5)*P < F(5,10**9)**4
assert (3*gamma/(2*q))**2 * R*P < F(9,10**10)**2
