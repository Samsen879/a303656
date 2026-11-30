from itertools import product
from math import gcd

H = list(product((1,), (1, -1), (1, -1)))

def direct(v, limit):
    w, prev = v, None
    for length in range(1, limit+1):
        opts = []
        for h in H:
            d = sum(x*y for x, y in zip(w, h))
            if h != prev and d % 3 == 0:
                opts.append((h, d//3))
        assert len(opts) == (2 if prev is None else 1)
        prev, d = opts[0]
        w = tuple(x-2*d*y for x, y in zip(w, prev))
        if w == v:
            return length
    return None

def bez(a, b):
    d = gcd(a, b)
    if b == 0:
        return d, 1, 0
    e = pow(a//d, -1, abs(b)//d)
    return d, e, (d-a*e)//b

def forms(D):
    K = 4*D
    # Store (a,r) for the form (a,2r,(r*r+K)/a).
    def reduce(a, r):
        while True:
            r = (r+(a-1)//2) % a-(a-1)//2
            c, rem = divmod(r*r+K, a)
            assert rem == 0
            if a <= c:
                return a, abs(r) if a == c else r
            a, r = c, -r

    def mul(f, g):
        a, r = f
        b, s = g
        # Product generators of (a,r+t)(b,s+t), in the basis (1,t).
        rows = ((a*b, 0), (a*s, a), (b*r, b), (r*s-K, r+s))
        d, x = a, a*s
        for u, v in rows[2:]:
            e, j, k = bez(d, v)
            x, d = j*x+k*u, e
        # Product lattice has basis (A,0),(x,d).
        A = gcd(*(u-(v//d)*x for u, v in rows))
        assert A % d == x % d == 0
        return reduce(A//d, x//d)

    return (1, 0), reduce(3, 1), mul

def order_upto(D, m):
    I, P, mul = forms(D)
    g = mul(P, P)
    baby, f = {}, I
    for j in range(m):
        if f in baby:
            return 2*(j-baby[f])
        baby[f] = j
        f = mul(f, g)
    h = f
    for i in range(1, m+1):
        if h in baby:
            return 2*(i*m-baby[h])
        if i < m:
            h = mul(h, f)
    return None

for v, expected in (
    ((2, 2, 27), 10), ((1, 4, 12), 16), ((8, 23, 0), 48),
    ((0, 8, 19), 24), ((1, 10, 18), 24),
):
    D = sum(x*x for x in v)
    assert gcd(*v) == 1
    assert direct(v, expected) == order_upto(D, 16) == expected
    print(D, expected)

assert 737 == 67*11 and 67 % 4 == 11 % 4 == 3
assert 161 % 49 == 14
assert 593 == 8**2+23**2 and 425 == 8**2+19**2

C, rem = divmod(
    3**540+5**270+7986363-3**113-5**200, 441*39929
)
assert rem == 0 and C.bit_length() == 832 and C % 24 == 17
m = 2**17
assert order_upto(C, m) is None
print("literal first return >", 2*m*m)
