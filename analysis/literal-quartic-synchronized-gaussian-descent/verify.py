from math import gcd, isqrt

def norm(z):
    return z[0]**2 + z[1]**2

def bar(z):
    return z[0], -z[1]

def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c

def divrem(z, w):
    x, y = mul(z, bar(w))
    n = norm(w)
    q = ((2*x+n)//(2*n), (2*y+n)//(2*n))
    a, b = mul(q, w)
    return q, (z[0]-a, z[1]-b)

def exact(z, w):
    q, r = divrem(z, w)
    assert r == (0, 0)
    return q

def ggcd(z, w):
    while w != (0, 0):
        z, w = w, divrem(z, w)[1]
    return z

def lift(u, M, Y, B):
    r, s = u-1, u+1
    n, rem = divmod(Y*Y+r*r, M)
    d = Y*Y+s*s
    assert rem == 0 and n > 0 and n*d == B*B+4 and B % 2
    Z = B, 2
    alpha = ggcd(Z, (n, 0))
    beta = exact(Z, alpha)
    assert norm(alpha) == n and norm(beta) == d
    X = Y*Y+u*u+1
    gamma = exact((X, u*B), mul(bar(alpha), beta))
    assert norm(gamma) == M+u*u and gcd(*gamma) == gcd(X, B)
    assert mul(mul(gamma, bar(alpha)), bar(alpha)) == (B, u*n-2)
    assert mul(mul(gamma, beta), beta) == (M*B, u*d+2*M)
    flips = n//gcd(n, r*B+2*Y), d//gcd(d, s*B+2*Y)
    return beta, gamma, flips

for u, M, Y, B in ((44, 373, 4, 101), (2, 5, 2, 3), (4, 13, 2, 5)):
    beta, gamma, flips = lift(u, M, Y, B)
    print(u, gamma, flips)
    if u == 4:
        assert norm(ggcd(beta, gamma)) == 29
        assert norm(ggcd(bar(beta), gamma)) == 1

u, M, p = 2, 2053, 11
C = M+u*u
assert C == 44**2+11**2 and C % p**2 == 0 and C % p**3 != 0
assert all(M % d for d in range(2, isqrt(M)+1))
assert all((Y*Y+u*u+1)**2 % p != M*B*B % p
           for Y in range(p) for B in range(p))
print("norm control rejected at", p)

u = 2370
C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and gcd(C, u*(u*u+1)*(u*u-1)) == 1
print("literal gcds verified")

