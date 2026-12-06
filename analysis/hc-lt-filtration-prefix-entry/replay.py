from fractions import Fraction as F
from math import lcm

p = 19
step = lcm(42, p-1, 22, 10)

def beta19_sq(x):
    x %= p*p
    return F(1) if x == 0 else F(0) if x % p == 0 else F(p+1, p)

for r, d in ((10, 1), (14, 0)):
    cs = [1 + step*j for j in range(p)]
    rows = {q: [(pow(3,c,q)+pow(5,d,q)) % q for c in cs]
            for q in (49, 361, 23, 191)}
    assert len(set(rows[49])) == len(set(rows[23])) == 1
    assert len({h % p for h in rows[361]}) == 1
    assert len(set(rows[361])) == len(set(rows[191])) == p
    n19 = rows[361][0]
    b = [beta19_sq(n19-h) for h in rows[361]]
    assert sum(b)/p == F(1,p)
    for q, j in ((23,0), (191,0), (191,1)):
        nq = rows[q][j]
        w = [F(q+1,q) - (h == nq) for h in rows[q]]
        print(r, q, nq, n19, sum(x*y for x,y in zip(w,b))/sum(w))
