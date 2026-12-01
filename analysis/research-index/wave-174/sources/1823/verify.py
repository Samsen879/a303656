from itertools import product
from math import gcd, isqrt

H = (3**16 - 3**8)//4
a = 1729

def phi(q):
    return sum(gcd(k, q) == 1 for k in range(q))

for d, expected in ((65, 1404), (55, 1296), (247, 1482)):
    m, g = 216*d, gcd(a, d)
    q = a*g
    assert gcd(m, q) == g and gcd(H, q) == 1
    c = H - 2*a
    y0 = c % m
    count = 0
    for j in range(a):
        b = 1 + m*j
        if gcd(b, q) == 1:
            y = c*pow(b, -1, q) % q
            count += (y-y0) % g == 0
    assert count == expected and count*phi(g) == phi(a)*g
    assert all(gcd(k, q) <= g*gcd(k, a) for k in range(q))
    print("address", d, g, q, count)

def primes(n):
    sieve = bytearray(b"\1")*(n+1)
    sieve[:2] = b"\0\0"
    for p in range(2, isqrt(n)+1):
        if sieve[p]:
            sieve[p*p:n+1:p] = b"\0"*(((n-p*p)//p)+1)
    return [p for p in range(2, n+1) if sieve[p]]

PS = primes(10**6)

def factors(n):
    assert 0 < n < 10**12
    for p in PS:
        if p*p > n:
            break
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            yield p, e
    if n > 1:
        yield n, 1

def kappa_omega(n):
    assert n % 2
    fs = list(factors(n))
    return len(fs) if all(p % 4 == 1 for p,e in fs) else None

lo = 6*10**11
hi = lo + 216*256
S = [3**c+5**d for c,d in product((8,10,12), (2,8))]
T = [3**c+5**d for c,d in product((14,16,18), (4,6))]
assert len(set(S+T)) == 12

for r, expected in (
    (71, ((1257,10475,227), (1071,7883,222))),
    (179, ((1232,9662,225), (1066,7410,219))),
):
    ns = list(range(lo+1+(r-lo-1)%216, hi+1, 216))
    vals = [[kappa_omega(n-s) for n in ns] for s in S+T]
    masks = [sum(1 << j for j,k in enumerate(row) if k is not None)
             for row in vals]
    pairs = list(product(range(6), range(6,12)))
    edges = [masks[i] & masks[k] for i,k in pairs]
    low = [sum(1 << j for j,(u,v) in enumerate(zip(vals[i], vals[k]))
               if u is not None and v is not None and 2 <= u+v <= 5)
           for i,k in pairs]

    def moments(ms):
        by_n = [sum((u >> j) & 1 for u in ms) for j in range(len(ns))]
        out = sum(by_n), sum(x*x for x in by_n), sum(x > 0 for x in by_n)
        assert out[:2] == (
            sum(u.bit_count() for u in ms),
            sum((u&v).bit_count() for u,v in product(ms, repeat=2)),
        )
        return out

    result = moments(edges), moments(low)
    assert result == expected
    print("moments", r, len(ns), result)

def r2(n):
    w = 4
    for p,e in factors(n):
        if p % 4 == 3 and e % 2:
            return 0
        if p % 4 == 1:
            w *= e+1
    return w

for (c,d,C,D), n, v, want in (
    ((8,8,16,8), 600000032519, 0, (16,32)),
    ((4,2,4,8), 600000030575, 1, (16,0)),
    ((4,4,8,2), 600000058223, 2, (8,16)),
):
    s,t = 3**c+5**d, 3**C+5**D
    h = t-s
    assert h%7**v == 0 and h%7**(v+1) != 0
    assert lo < n <= 8*10**11 and n%216 == 71 and (n-s)%49 == 0
    assert (r2(n-s), r2(n-t)) == want
    assert r2((n-s)//49) == want[0]
    if v == 2:
        assert r2((n-t)//49) == want[1]
    print("tail", v, n, want)
