from math import isqrt

E = 78013467420525 - 348075
M = 4 * 84**2 * 2**(2 * 18981)
Lmax = M*M + 3*M
P = 153000
Q, R, W = 1 << P, 1 << 76000, P + 160
assert 2*M + Lmax < R and 129 + 4*Lmax < R
assert E > P + 76000 and E > 5

def ceil(a, b):
    return -(-a // b)

def normalize(a, b, e):
    j = max(0, b.bit_length() - W)
    return a >> j, -((-b) >> j), e + j

def product(x, y):
    return normalize(x[0]*y[0], x[1]*y[1], x[2]+y[2])

def power(a, n, identity, mul):
    y = identity
    while n:
        if n & 1:
            y = mul(y, a)
        n >>= 1
        if n:
            a = mul(a, a)
    return y

def quadratic_product(x, y, D):
    a, b = x
    c, d = y
    return a*c + D*b*d, a*d + b*c

r = power((5, 5, 0), E, (1, 1, 0), product)

for D, a, b, m, ell in (
    (2, 3, 2, 71228496880316, 30081),
    (3, 2, 1, 95339290557440, 40263),
):
    assert a*a - D*b*b == 1
    j = isqrt(D << (2*W))
    eps = normalize((a << W)+b*j, (a << W)+b*(j+1), -W)
    v = power(eps, m, (1, 1, 0), product)
    shift = P + r[2] - v[2]
    assert 0 <= shift <= 2*W
    t = ((2*D*r[0]) << shift) // v[1]
    top = ceil((2*D*r[1]) << shift, v[0])
    assert Q//2 <= t and top <= 128*Q and top-t == 1

    s = isqrt(D*Q*Q)
    a, b = power((a, b), ell, (1, 0),
                 lambda x, y: quadratic_product(x, y, D))
    vx, vy = b, s*b-Q*a
    wx, wy = a, s*a-Q*D*b
    assert vx*wy-vy*wx == Q
    centers = (-wx*t, vx*t)
    radii = (abs(wy)*R + abs(wx)*(R+4),
             abs(vy)*R + abs(vx)*(R+4))
    hits = [ceil(c-d, Q) <= (c+d)//Q for c, d in zip(centers, radii)]
    print(D, top-t, [16*(c % Q)//Q for c in centers], hits)
    assert hits == [False, False]

# Positive scalar controls with A=-1, r=25, and B=2h.
for D, h, u, inverse in ((2, 12, 43, (3, -2)), (3, -17, 32, (2, -1))):
    assert u*u == D*25**2 + 2*h*25 - 1
    p, q = quadratic_product((25*D+h, u), inverse, D)
    assert p*p-D*q*q == h*h+D
    print("positive", D, p, q)
