from fractions import Fraction as F
from math import gcd, lcm

X, Q, a, d, e = 2**17, 48, 10, 63, 441

def score(ns, h, k, q):
    groups = {}
    for n in ns:
        groups.setdefault(n % q, []).append(n)
    out = F(0)
    for I in groups.values():
        D = sum((n-h) % d == 0 for n in I)
        E = sum((n-k) % e == 0 for n in I)
        J = sum((n-h) % d == 0 and (n-k) % e == 0 for n in I)
        out += J - F(D*E, len(I))
    return out / len(ns)

for cp, dp in ((8,2), (4,2)):
    h, k = 3**2+5**2, 3**cp+5**dp
    assert max(h,k) <= X//2 and h != k
    assert all(z % 16 in (0,2,8,10) for z in (h,k))
    v = [m//gcd(m,Q) for m in (d,e)]
    assert (*v,gcd(*v)) == (21,147,21)
    assert (h-k)%9 == 0

    real = list(range(X+(a-X)%Q,2*X+1,Q))
    periodic, actual = [], []
    for B in (1,3,21):
        full = [a+Q*j for j in range(lcm(B,*v))]
        periodic.append(score(full,h,k,Q*B))
        actual.append(score(real,h,k,Q*B))
    assert periodic[0]-periodic[1] == F(2,21*147)
    assert periodic[2] == actual[2] == 0
    print(h,k, *map(str,periodic), "|", *map(str,actual))
