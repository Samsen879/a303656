from fractions import Fraction as F
from math import isqrt, prod

R, t, h = 77, 3203, 154
P = [p for p in range(4, 400) if p % 4 == 3
     and all(p % j for j in range(2, isqrt(p)+1))]
assert t % 4 == 3 and all(t % j for j in range(2, isqrt(t)+1))
w = {1: F(1)}
for p in P:
    w.update({p*d: z/(p-1) for d,z in w.items() if p*d <= R})

V = sum(w.values())

def H(d, k):
    return prod(1-r*(k % r == 0) for r in P if d % r == 0)

def B(k):
    return prod((1+F(3,r-1))*(4 if h % r == 0 else 1)
                for r in P if k % r == 0)

for X in (246554, 493108):
    for p in (7, 11):
        shell = {d:z for d,z in w.items() if d*p > R and d % p}
        ns = range((X+h)//(t*p)+1, (2*X+h)//(t*p)+1)
        assert (154//p in ns) == (X == 246554)
        total = F(0)
        for n in ns:
            A = sum(z*H(d,p*n) for d,z in w.items())/V
            assert A == sum(z*H(d,n) for d,z in shell.items())/V
            total += B(p*n)*A*A

        good = sum(z*H(d,154) for d,z in w.items())/V
        bad = sum(z*H(d,154) for d,z in w.items()
                  if d*p >= R and d % p)/V
        assert good == F(2094560, 13958489)
        assert bad == F(-7150060, 13958489)
        print(X, p, len(ns), total)

