from itertools import product
from math import gcd, isqrt

def anchor(v):
    x, y, z = v
    M = x*x+y*y
    D = M+z*z
    assert D % 24 == 17 and x % 2 and y % 2 == z % 2 == 0
    assert gcd(x, y) == gcd(z, M) == 1
    R = 2*z*x*pow(y, -1, M) % M
    assert (R*R+4*D) % M == 0
    return D, M, R

def forms(K):
    def red(a, r):
        while True:
            r = (r+(a-1)//2) % a-(a-1)//2
            c, rem = divmod(r*r+K, a)
            assert rem == 0
            if a <= c:
                return a, abs(r) if a == c else r
            a, r = c, -r

    def mul(F, G):
        a, r = F
        b, s = G
        rows = ((a*b, 0), (a*s, a), (b*r, b), (r*s-K, r+s))
        d, x = a, a*s
        for u, v in rows[2:]:
            if v:
                e = gcd(d, v)
                i = pow(d//e, -1, abs(v)//e)
                x, d = i*x+((e-d*i)//v)*u, e
        A = gcd(*(u-(v//d)*x for u, v in rows))
        assert A % d == x % d == 0
        return red(A//d, x//d)

    return red, mul

def edges(v):
    x, y, z = v
    for s, t in product((1, -1), repeat=2):
        k, r = divmod(x+s*y+t*z, 3)
        if r == 0:
            yield (s, t), (x-2*k, y-2*k*s, z-2*k*t)

def check_edge(v, h, vp):
    x, y, z = v
    s, t = h
    D, M, R = anchor(v)
    _, N, U = anchor(vp)
    a, b = D-3*z*vp[2], -2*t*(s*x-y)
    assert a*a+D*b*b == 9*M*N
    assert (2*a-b*R) % M == (2*a-b*U) % N == 0
    e = 1 if (a+b) % 3 == 0 else -1
    red, mul = forms(4*D)
    p = red(3, -e)
    assert mul(red(M, R), red(N, U)) == mul(p, p)
    return e, (a, b)

def check_sibling(v):
    x, y, z = v
    D, M, R = anchor(v)
    _, N, U = anchor((x, z, y))
    assert (y*z)**2+D*x*x == M*N
    red, mul = forms(4*D)
    assert mul(red(M, R), red(N, U)) == red(4, 0)

def zmul(z, w, K=1):
    a, b = z
    c, d = w
    return a*c-K*b*d, a*d+b*c

def gp(z, n):
    w = (1, 0)
    for _ in range(n):
        w = zmul(w, z)
    return w

def recover(v, P, Y, u):
    D, M, _ = anchor(v)
    assert gcd(u, D) == 1 and P*P+4*D*Y*Y == M*u*u
    rho = P*pow(v[2]*u, -1, D) % D
    assert (rho*rho+1) % D == 0
    z, w = (D, 0), (rho, 1)
    while w != (0, 0):
        a, b = z
        c, d = w
        n = c*c+d*d
        q = ((2*(a*c+b*d)+n)//(2*n), (2*(b*c-a*d)+n)//(2*n))
        e, f = zmul(q, w)
        z, w = w, (a-e, b-f)
    assert z[0]**2+z[1]**2 == D and gcd(*z) == 1
    return sorted(map(abs, z))

def move(v, vp, P, Y, multiplier, u):
    D, M, _ = anchor(v)
    _, N, U = anchor(vp)
    a, b = zmul(multiplier, (P, -2*Y), D)
    assert a % M == b % (2*M) == 0
    P1, Y1 = a//M, b//(2*M)
    assert (P1-U*Y1) % N == 0
    return recover(vp, P1, Y1, u)

C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
assert rem == 0 and C.bit_length() == 832 and C % 48 == 17
M = C-2370**2
r = pow(2, (M-1)//4, M)
assert r*r % M == M-1
a, b = M, r
while b*b > M:
    a, b = b, a % b
v = (b, isqrt(M-b*b), 2370)
assert anchor(v)[0] == C
check_sibling(v)

red, _ = forms(4*C)
bounds = []
for p in (v, (v[0], v[2], v[1])):
    _, M, R = anchor(p)
    a, r = red(M, R)
    assert isqrt(a)**2 != a
    bounds.append(isqrt((r*r+4*C)//a-1))
print("excluded denominators", *bounds)

for h, vp in edges(v):
    e, _ = check_edge(v, h, vp)
    j, vpp = next((j, w) for j, w in edges(vp) if j != h)
    e2, _ = check_edge(vp, j, vpp)
    assert e2 == -e
    print("literal", h, e, j, e2)

f = 5**15*13**103
x, y = zmul(gp((2, 1), 30), gp((3, 2), 206))
if x % 2 == 0:
    x, y = y, x
v = (x, y, 4)
D, M, _ = anchor(v)
assert D.bit_length() == 832 and D % 48 == 17 and M == f*f
assert recover(v, M, 0, f) == [4, f]
check_sibling(v)
assert move(v, (x, 4, y), M, 0, (8*y, -2*x), 2*f) == [4, f]
for h, vp in edges(v):
    _, alpha = check_edge(v, h, vp)
    assert move(v, vp, M, 0, alpha, 3*f) == [4, f]
print("positive", D.bit_length(), "both reflected certificates recovered")

f = 17**14*41**66
y, z = zmul((2, 2), zmul(gp((4, 1), 28), gp((5, 4), 132)))
v = (27*f, y, z)
D, M, _ = anchor(v)
assert D.bit_length() == 832 and D % 48 == 17
assert D % 11 == 0 and D % 121 != 0 and pow(M, 5, 11) == 10
check_sibling(v)
print("negative", D.bit_length(), "v_11 = 1")

D, M, _ = anchor((27, 10, 2))
assert D == 833 == 7**2+28**2 and pow(M, 3, 7) == 6
