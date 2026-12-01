from math import isqrt

L = 2940465204810
pairs = ((431,43), (827,59), (2287,127))

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

def order_is_prime(b, m, q):
    return b % m != 1 and pow(b, q, m) == 1

for p, q in pairs:
    assert prime(p) and prime(q) and p % 4 == q % 4 == 3
    lam, omega = (pow(b, L, p) for b in (3, 5))
    assert all(order_is_prime(t, p, q) for t in (lam, omega))
    f, g = (pow(b, L, q*q) for b in (3, 5))
    assert all(order_is_prime(t, q*q, q) for t in (f, g))
    assert f % q == g % q == 1
    A = pow(3, 10, q) * ((f-1)//q) % q
    B = pow(5, 8, q) * ((g-1)//q) % q
    assert A and B
    gamma = -A * pow(B, -1, q) % q
    assert lam != pow(omega, gamma, p)
    assert all(pow(b, L*q, p*p) != 1 for b in (3, 5))

# A literal norm on the original address, with all six new reads units.
n = 1339546211
s = 3**10 + 5**8
assert n % 695533608 == 644012603
assert n-s == 1036**2 + 36579**2
assert all((n-s) % p and (n-s) % q for p, q in pairs)
from fractions import Fraction
rate = Fraction(42*58*126,1849*3481*16129)
assert Fraction(295664,10**11)<rate<Fraction(295666,10**11)
print("three forced omitted prime-square reads, exact zero floor",rate)
