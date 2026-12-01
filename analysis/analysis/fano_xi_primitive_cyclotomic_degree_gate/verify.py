from functools import lru_cache
from math import gcd, prod, isqrt

m0, B = 8721, 1024
T = 3**(4*m0)

def F(t, s):
    return 185*(t*t+1) + s*306*t

def exact(x, y):
    q, r = divmod(x, y)
    assert not r
    return q

N = (exact(F(T, 1), 26**2*17), exact(F(T, -1), 8**2*17))
known = (2956614893, 353*1093*3557)
C = tuple(exact(n, b) for n, b in zip(N, known))
assert gcd(*C) == 1
assert all(gcd(c, 2*3*5*13*17*29*37*5501) == 1 for c in C)
assert [c % 8 for c in C] == [5, 5]

divs = [d for d in range(1, m0+1) if m0 % d == 0]
gaps = sorted(set(range(1, 28)) | set(divs))
clocks = {abs(d+2*s*m0) for d in gaps for s in (-1, 0, 1)}
assert 0 not in clocks
for c in C:
    for e in clocks:
        assert gcd(c, pow(3, 8*e, c)-1) == 1

prefix = (2, 3, 5, 7, 11, 13, 17)
assert prod(prefix) < 2*B*B < prod(prefix)*19
K = B*prod(prefix)//prod(p-1 for p in prefix)
phi = list(range(K+1))
mu = [1]*(K+1)
ps = []
for p in range(2, K+1):
    if phi[p] != p:
        continue
    ps.append(p)
    for j in range(p, K+1, p):
        phi[j] -= phi[j]//p
        mu[j] = -mu[j]
    for j in range(p*p, K+1, p*p):
        mu[j] = 0
assert tuple(ps[:8]) == prefix+(19,)
indices = [k for k in range(2, K+1) if phi[k] <= B]

M, D = 8*185, 3*29*5501

def chi(q):
    a = next(a for a in range(4) if pow(3, a, 5) == q % 5)
    b = next(b for b in range(4) if pow(6, b, 37) == pow(q, 9, 37))
    return (a+b) % 4

def rho(q):
    assert gcd(q, D) == 1
    return prod(1 if pow(q, (p-1)//2, p) == 1 else -1
                for p in (3, 29, 5501))

classes = [
    {q for q in range(1, M, 4) if gcd(q, 185) == 1
     and chi(q) == (2*((q-1)//4) if i == 0 else 0) % 4}
    for i in (0, 1)
]

def order_T(k, i):
    if i == 1 or k % 4 == 0:
        return k
    return 2*k if k % 2 else k//2

def orders(k, i):
    j = order_T(k, i)
    return [a for d in divs if gcd(a := j*d, m0) == d
            and all(e % (a//gcd(a, 2)) for e in clocks)]

def menus(i):
    support, negative, negative5 = set(), set(), set()
    for k in indices:
        for a in orders(k, i):
            modulus = gcd(4*a, M)
            allowed = [q for q in classes[i] if (q-1) % modulus == 0]
            if allowed:
                support.add(k)
                if a % D:
                    negative.add(k)
                    if any(q % 8 == 5 for q in allowed):
                        negative5.add(k)
    return support, negative, negative5

menus_by_block = [menus(i) for i in (0, 1)]
imag = [0]
a, b = 1, 0
for k in range(1, K+1):
    a, b = 13*a-4*b, 4*a+13*b
    assert b
    imag.append(b)

@lru_cache(None)
def cyclo(k):
    ds = {d for j in range(1, isqrt(k)+1) if k % j == 0
          for d in (j, k//j)}
    return exact(prod(imag[d] for d in ds if mu[k//d] == 1),
                 prod(imag[d] for d in ds if mu[k//d] == -1))

def prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))

def order(x, p):
    n = rest = p-1
    for d in range(2, isqrt(n)+1):
        if rest % d == 0:
            while rest % d == 0:
                rest //= d
            while n % d == 0 and pow(x, n//d, p) == 1:
                n //= d
    if rest > 1:
        while n % rest == 0 and pow(x, n//rest, p) == 1:
            n //= rest
    return n

assert (K, len(indices), len(clocks)) == (5672, 2002, 110)
print("degrees", B, "index bound", K, "indices", len(indices),
      "clocks", len(clocks))
for i, (support, negative, negative5) in enumerate(menus_by_block):
    assert support == {k for k in indices if orders(k, i)} == negative
    assert (len(support), len(negative5)) == (1999, (659, 664)[i])
    hits = [(k, g) for k in sorted(support) if (g := gcd(C[i], cyclo(k))) > 1]
    print("block", i+1, len(support), len(negative), len(negative5), "hits", hits)
    assert not hits

for k, p in ((7, 1093), (88, 353), (889, 3557)):
    assert prime(p) and order(T % p, p) == k
    assert gcd(N[1], cyclo(k)) == p and gcd(C[1], cyclo(k)) == 1
    assert rho(p) == 1 and chi(p) == 0
    print("primitive control", k, phi[k], p)

p = 2956614893
assert prime(p)
k = order(-T % p, p)
assert k == 1478307446 and N[0] % p == 0 and C[0] % p != 0
assert rho(p) == 1 and chi(p) == 2*((p-1)//4) % 4
large_primes = (2, 7, 11, 1049, 9151)
assert prod(large_primes) == k and all(map(prime, large_primes))
print("large-degree control", k, prod(q-1 for q in large_primes), p)
print("max primitive value bits",
      max(abs(cyclo(k)).bit_length()
          for k in set.union(*(s for s, _, _ in menus_by_block))))
