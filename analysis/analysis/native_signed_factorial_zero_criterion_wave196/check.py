from fractions import Fraction as F
from math import prod

def b2(n):
    assert n > 0
    p = 3
    while p*p <= n:
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        if p % 4 == 3 and v % 2:
            return 0
        p += 2
    return int(n % 4 != 3)

s, t = 3**8 + 5**8, 3**16 + 5**8
lo, hi = 61900000, 62000000
for r, expected, laplace in (
    (71,  [127, 229, 107], F(1073, 1852)),
    (179, [114, 242, 107], F(1047, 1852)),
):
    first = lo+1 + (r-lo-1) % 216
    h = [0, 0, 0]
    for n in range(first, hi+1, 216):
        w = b2(n-s) + b2(n-t)
        h[w] += 1
    assert h == expected
    T = sum(h)
    mean = F(h[1]+2*h[2], T)
    factorial2 = F(2*h[2], T)
    p = F(1, 2)
    direct = sum(F(v, T)*(1-p)**w for w, v in enumerate(h))
    signed = p*p*(factorial2-mean*mean)/2
    assert direct == laplace
    assert direct == 1-p*mean+(p*mean)**2/2+signed
    assert signed < 0

nodes = [n*n for n in range(6)]
weights = [-F(1, prod(x-y for y in nodes if y != x)) for x in nodes]
assert weights[0] > 0
assert all(sum(w*x**k for x, w in zip(nodes, weights)) == 0
           for k in range(5))
assert sum(w for w in weights if w > 0) == -sum(w for w in weights if w < 0)
print("both native signed identities and exact finite moment matching passed")