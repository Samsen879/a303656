from fractions import Fraction as F
from math import gcd, prod

lo, hi = 6000000000, 6002000000
s, t = 3**8 + 5**8, 3**16 + 5**8
h = t-s
M, a = 1512, 287
k = p = 443
z, D = 20000, 10000

def factor(n):
    assert n > 0
    out = {}
    d = 2
    while d*d <= n:
        while n % d == 0:
            n //= d
            out[d] = out.get(d, 0) + 1
        d += 1
    if n > 1:
        out[n] = 1
    return out

assert factor(p) == {p: 1} and p % 4 == 3
assert gcd(k, h*M) == gcd((a-s)*(a-t), M) == 1
b = (a-s)*pow(k, -1, M) % M
assert b == 599

good, switched = [], []
left = (lo-s-k*b)//(k*M)
right = (hi-s-k*b)//(k*M)
for j in range(left+1, right+1):
    P = b+M*j
    if factor(P) != {P: 1}:
        continue
    n = s+k*P
    assert lo < n <= hi and n % M == a
    assert P > D and P % 4 == 3
    f = factor(n-t)
    inert = [q for q, e in sorted(f.items()) if q % 4 == 3
             for _ in range(e)]
    if any(q <= z for q in inert):
        continue
    if not inert:
        assert factor(n-s) == {p: 1, P: 1}
        good.append((n, P))
        continue
    q1, q2 = inert
    m1 = (n-t)//(q1*q2)
    v = m1*q1
    q20 = (k*b-h)*pow(v, -1, k*M) % (k*M)
    P20 = (v*q20+h)//k
    ell = (q2-q20)//(k*M)
    assert q2 == q20+k*M*ell and P == P20+v*M*ell
    assert k*M*P20-v*M*q20 == M*h
    assert (lo-t-v*q20)//(v*k*M) < ell <= (hi-t-v*q20)//(v*k*M)
    switched.append((n, P, q1, q2, m1))

assert good == [(6001544087, 13546607)]
assert switched == [(6000204455, 13543583, 24979, 238471, 1)]

def g(q):
    return F(2-int(h % q == 0), q)

rows = {}
for d in range(1, D+1):
    f = factor(d)
    if all(q >= 11 and q % 4 == 3 and e == 1 for q,e in f.items()):
        rows[d] = prod(g(q)/(1-g(q)) for q in f)
G = sum(rows.values())
Gp = sum(w for d,w in rows.items() if d*p <= D and gcd(d,p) == 1)
W = (1-Gp/(G*(1-g(p))))**2
assert (10**6*W)//1 == 283637
print(good, switched, (10**6*W)//1)
