from math import gcd, isqrt

def mul(z, w):
    a, b = z
    c, d = w
    return a*c-b*d, a*d+b*c

def bar(z):
    return z[0], -z[1]

def norm(z):
    return sum(x*x for x in z)

def div(z, w):
    q = mul(z, bar(w))
    m = norm(w)
    if any(x % m for x in q):
        return None
    return tuple(x//m for x in q)

def roots(a, b, c):
    assert a
    d = b*b-4*a*c
    if d >= 0:
        s = isqrt(d)
        if s*s == d:
            for x in {-b+s, -b-s}:
                if x % (2*a) == 0:
                    yield x//(2*a)

def recover(u, pi, eta):
    r, s = u-1, u+1
    M, T = norm(pi), norm(eta)
    a, b = mul(bar(pi), mul(bar(eta), bar(eta)))
    h = 2*M*T
    hits = set()
    for e in (-1, 1):
        k = s+e*r
        for j in (-h, h):
            equations = (
                (-e*a, -b*k, a*r*s-j),
                (-e*b,  a*k, b*r*s-j),
            )
            for equation in equations:
                for y in roots(*equation):
                    if y % 2 or gcd(y, r*s) != 1:
                        continue
                    g = div((r, y), pi)
                    if g is None:
                        continue
                    q = div(mul(g, (s, e*y)), eta)
                    if q is None:
                        continue
                    x, z = mul(q, bar(eta))
                    if abs(x) == 2 or abs(z) == 2:
                        B = abs(z) if abs(x) == 2 else abs(x)
                        assert B*B+4 == norm(g)*(s*s+y*y)
                        hits.add((y, B))
    return hits

u = 2370
C, rem = divmod(3**540+5**270+7986363-3**113-5**200, 441*39929)
M = C-u*u
assert rem == 0 and M.bit_length() == 832
i = pow(2, (M-1)//4, M)
assert (i*i+1) % M == 0
v = (u-1)*i % M
L = min(v, M-v)
Q = isqrt(M)+1
assert L*L > (1 << 402)*(Q*(2*u*L+(u-1)*(u+1))+2*M)
print(L.bit_length(), "flip norm > 2^402")

assert not recover(44, (7, 18), (1, 0))
assert recover(44, (7, 18), (3, -2)) == {(4, 101)}
assert 5*2041-4 == 101**2
assert 373+44**2 == 47**2+10**2
print(sorted(recover(44, (7, 18), (3, -2))))

