from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod

def norm(z):
    return z[0]**2 + z[1]**2

def ggcd(a, b):
    while b != (0, 0):
        x, y = a
        s, t = b
        n = norm(b)
        q = (2*(x*s+y*t)+n)//(2*n)
        r = (2*(y*s-x*t)+n)//(2*n)
        a, b = b, (x-q*s+r*t, y-q*t-r*s)
    return a

def comparison(C, u, a, b, h):
    M = C-u*u
    s = h*a*b
    ell, r = divmod(h*(a*a+M*b*b), 2)
    k, t = divmod(h*(M*b*b-a*a), 2)
    assert r == t == 0
    z = (s*u, ell)
    assert gcd(*z) == 1 and norm(z) == s*s*C+k*k
    eta = (a, -u*b)
    eta2 = (eta[0]**2-eta[1]**2, 2*eta[0]*eta[1])
    assert (2*z[0], 2*z[1]) == (-h*eta2[1], h*(eta2[0]+C*b*b))
    g = ggcd((C, 0), z)
    assert norm(g) == gcd(C, k*k)
    assert norm(g) == norm(ggcd((C, 0), eta2))
    return g, gcd(C, norm(eta))

g, seed = comparison(525, 2, 1, 1, 1)
assert (norm(g), seed) == (25, 5)
assert (525//norm(g)) % 9 == 3
for a, b, h in [(19,1,1), (10,1,2)]:
    g, seed = comparison(29, 4, a, b, h)
    assert norm(g) == seed == 29

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
u = 2370
M = C-u*u
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    "1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2"
)
g, seed = comparison(C, u, 3, 1, 1)
assert norm(g) == seed == 1

primes = (3, 5, 7, 79, 39929)
assert all(all(p%d for d in range(2, isqrt(p)+1)) for p in primes)
primitive = 0
for mask in product(range(3), repeat=len(primes)):
    a = prod(p for p,j in zip(primes,mask) if j == 1)
    b = prod(p for p,j in zip(primes,mask) if j == 2)
    assert gcd(C, a*a+u*u*b*b) == 1
    primitive += gcd(u*a*b, (a*a+M*b*b)//2) == 1
assert primitive == 125
print("literal primitive comparisons:", primitive, "captured support: none")
