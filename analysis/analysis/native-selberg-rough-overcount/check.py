from fractions import Fraction as F
from math import gcd, prod

D = 10**4
s, t = 3**8 + 5**8, 3**16 + 5**8
h = t-s

def factor(n):
    assert n > 0
    out = {}
    p = 2
    while p*p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e:
            out[p] = e
        p += 1
    if n > 1:
        out[n] = 1
    return out

def g(p):
    return F(2-int(h % p == 0), p)

rows = {}
for d in range(1, D+1):
    f = factor(d)
    # Inert p >= 7, with the p=7 target coordinate already fixed.
    if all(p >= 11 and p % 4 == 3 and e == 1
           for p, e in f.items()):
        rows[d] = (
            (-1)**len(f),
            prod(g(p)/(1-g(p)) for p in f),
            prod(1/(1-g(p)) for p in f),
        )

G = sum(w for sign, w, lift in rows.values())

def lam(d):
    sign, weight, lift = rows[d]
    Gd = sum(w for j, (ns, w, u) in rows.items()
             if j*d <= D and gcd(j,d) == 1)
    return sign*lift*Gd/G

cases = (
    (6000000335, (),              (),           1000000),
    (6000118271, (359,1039),      (359,1039),      22760),
    (6000201431, (163,27367),     (163,),         181525),
    (6000277031, (67,103),        (67,103),        10932),
    (6000881831, (16339,72923),   (),            1000000),
)
for n, inert, marks, floor_weight in cases:
    assert 6*10**9 < n <= 8*10**9 and n % 1512 == 287
    assert gcd((n-s)*(n-t), 1512) == 1
    f, k = factor(n-s), factor(n-t)
    assert sum(p % 4 == 1 for ax in (f,k) for p in ax) == 5
    got = tuple(sorted(p for p in f.keys() | k.keys() if p%4 == 3))
    assert got == inert and all(p > 50 for p in got)
    assert tuple(p for p in got if p <= D) == marks
    if n == 6000277031:
        assert len(marks) == 2 and prod(marks) <= D
    if n == 6000118271:
        assert len(marks) == 2 and prod(marks) > D
    z = sum(lam(d) for d in rows if prod(marks) % d == 0)
    assert (10**6*z*z)//1 == floor_weight
    print(n, inert, marks, floor_weight)
