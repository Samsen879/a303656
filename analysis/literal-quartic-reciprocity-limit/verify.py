from fractions import Fraction as Q
from math import gcd, isqrt, lcm

def jac(a, n):
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign = -sign
        if a % 4 == n % 4 == 3:
            sign = -sign
        a, n = n % a, a
    return sign if n == 1 else 0

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

def val(n, p):
    assert n
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k

u = 2370
C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
M = C-u*u
assert rem == 0 and C % 4 == M % 4 == 1
assert gcd(C, u*(u*u+1)) == 1 and C % 1185 == M % 1185
assert jac(2*u, C) == jac(2*u, M) == 1
print("literal reciprocity", 1, 1)

u, a, C0, M0, Y0, B0 = 4, 17, 29, 13, 2, 5
X0 = Y0**2+a
assert X0**2-M0*B0**2 == 4*C0
assert Y0**2+(u-1)**2 == M0
assert Y0**2+(u+1)**2 == B0**2+4

p, q = 356999, 3000
C, M = p*p*C0, p*p*C0-u*u
assert prime(M0) and prime(p) and (p+1) % lcm(q, 4*a) == 0

# Pocklington certificate for the negative control's M.
F = 2309*193601
assert F*F > M and (M-1) % F == 0 and pow(2, M-1, M) == 1
for r in (2309, 193601):
    assert prime(r) and gcd(pow(2, (M-1)//r, M)-1, M) == 1

x, y = -5*p, -2*p
assert x*x+y*y == C and (x-5) % q == (y-2) % q == 0
assert C % q == C0 % q and M % q == M0 % q
for ell in (2, 3, 5):
    assert val(X0*X0-M*B0*B0-4*C, ell) > 2*val(2*M*B0, ell)
assert p % 4 == 3 and val(C, p) == 2 and jac(-a, p) == -1
assert jac(-a, C) == jac(-a, C0)

n = Q(2, u-y)
B, d = x*n, M*n+4*u
assert B*B+4 == n*d
assert (B/n)**2+(u-2/n)**2 == C
assert (M*B/d)**2+(u+2*M/d)**2 == C
print("matched", p, C, M, "passes 2,3,5; rejects at p")

