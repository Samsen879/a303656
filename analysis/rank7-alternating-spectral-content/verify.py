from itertools import combinations, product
from math import gcd, isqrt, lcm

def mul(u, v, mod):
    a, b = u
    c, d = v
    x, y = a*c-2*b*d, a*d+b*c
    return (x % mod, y % mod) if mod else (x, y)

def power(u, k, mod=0):
    v = (1, 0)
    while k:
        if k & 1:
            v = mul(v, u, mod)
        u = mul(u, u, mod)
        k //= 2
    return v

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def run(v, h, k):
    D = dot(v, v)
    steps = 0
    while True:
        normal = h if steps % 2 == 0 else k
        q, rem = divmod(dot(v, normal), 3)
        if rem:
            return steps, v
        v = tuple(x-2*q*y for x, y in zip(v, normal))
        assert dot(v, v) == D
        steps += 1

C, rem = divmod(
    3**540+5**270+7986363-3**113-5**200, 441*39929
)
assert rem == 0 and gcd(C, 6) == 1 and C.bit_length() == 832
assert 3**525 <= 2*C < 3**526
E = lcm(*range(1, 263))
assert E.bit_length() == 371
assert gcd(C, power((-1, 2), E, C)[1]) == 1
print("literal certificate", 525, 262, E.bit_length(), 1)

M = C-2370**2
r = pow(2, (M-1)//4, M)
assert r*r % M == M-1
a, b = M, r
while b*b > M:
    a, b = b, a % b
v = (b, isqrt(M-b*b), 2370)
assert dot(v, v) == C and gcd(*v) == 1
H = list(product((1,), (1, -1), (1, -1)))
depths = [(run(v, h, k)[0], run(v, k, h)[0])
          for h, k in combinations(H, 2)]
assert depths == [(0, 0), (0, 2), (0, 1), (0, 1), (0, 1), (1, 4)]
print("literal witness", depths)

A, B = power((-1, 2), 7)
assert (A, B) == (1511, 2*13*43)
for p in (13, 43):
    assert all(p % j for j in range(2, isqrt(p)+1))
    inv = pow(9, -1, p)
    lam = (-7*inv % p, -4*inv % p)
    assert lam != (1, 0) and power(lam, 7, p) == (1, 0)

h, k = (1, 1, 1), (1, 1, -1)
for v, D, p in (((-38737, 0, -28316), 2302351025, 13),
                ((-21595, -21614, -31338), 1915579265, 43)):
    steps, w = run(v, h, k)
    assert steps == 14 and gcd(*v) == 1 and dot(v, v) == D
    q = gcd(D, v[1]-w[1], v[2]-w[2])
    assert q == gcd(D, B) == p and D % (p*p)
    print("control", p, steps, D, q)

assert 2302351025 == 38737**2+28316**2
assert 1915579265 % 43**2 == 43*11
