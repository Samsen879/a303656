from math import gcd, prod

u = 2370
C, rem = divmod(3**540 + 5**270 + 7986363 - 3**113 - 5**200, 441*39929)
M = C - u*u
r, s = u-1, u+1
assert rem == 0 and gcd(C, u) == 1
assert M.bit_length() == 832 and M % 24 == 5
assert r*s == 23*103*2371
assert all(pow(a, (M-1)//2, M) == M-1 for a in (4*u, 13, 29))
assert (C % 13, C % 29) == (9, 23)

def norm(z):
    a, b = z
    return a*a + b*b

def divrem(z, w):
    a, b = z
    c, d = w
    m = norm(w)
    x = (2*(a*c+b*d)+m)//(2*m)
    y = (2*(b*c-a*d)+m)//(2*m)
    return (x, y), (a-x*c+y*d, b-x*d-y*c)

def ggcd(z, w):
    while w != (0, 0):
        z, w = w, divrem(z, w)[1]
    return z

def lift(y, p, x, target):
    e, rem = divmod(target-x*x-y*y, p)
    assert rem == 0
    return y+p*(e*pow(2*y, -1, p) % p)

def crt(rows):
    m = prod(q for a, q in rows)
    return sum(a*(m//q)*pow(m//q, -1, q) for a, q in rows) % m

iM = pow(2, (M-1)//4, M)
assert (iM*iM+1) % M == 0
pi = ggcd((M, 0), (iM, -1))
assert norm(pi) == M and (pi[0]+iM*pi[1]) % M == 0
i13, i29 = 5, 12
assert i13*i13 % 13 == 12 and i29*i29 % 29 == 28
rows = [
    (lift(r*iM % M, M, r, M*(5*pow(4*u, -1, M) % M)), M*M),
    (lift(s*i13 % 13, 13, s, 13), 13**2),
    (lift(r*i29 % 29, 29, r, 29*M), 29**2),
    (0, 250), (1, 103), (1, 2371),
]
for y23, expected in ((2, 17), (3, 16)):
    y = crt(rows + [(y23, 23)])
    g, rem = divrem((r, y), pi)
    h = s, y
    assert rem == (0, 0) and gcd(y, r*s) == 1
    n, d = norm(g), norm(h)
    assert gcd(*g) == gcd(*h) == 1 and n % 2 == d % 2 == 1
    assert d-M*n == 4*u
    assert d % 169 == 13 and n % 841 == 29
    assert (h[0]+i13*h[1]) % 13 == 0 and n % 13 != 0
    assert (g[0]+i29*g[1]) % 29 == 0 and d % 29 != 0
    assert (h[0]-i13*h[1]) % 13 and (g[0]-i29*g[1]) % 29
    assert gcd(n*d, 23*103*2371) == 1
    f = n*d-4
    assert (f%8, f%3, f%125, f%13, f%29, f%M) == (1, 1, 25, 9, 25, 1)
    assert f % 23 == expected
    print(y23, y.bit_length(), n.bit_length(), d.bit_length(), n%25, f%23,
          pow(f, 11, 23))

assert 9 == 3**2 and 5 == 9-2**2
assert 13 == 3**2+2**2 and 1*13-4 == 3**2 and 13-5 == 4*2
assert pow(13, 2, 5) == 4
print("scalar positive", (9, 5, 1, 13, 3))

