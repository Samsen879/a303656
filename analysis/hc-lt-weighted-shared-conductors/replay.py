from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm

p, q = 19, 31
T = lcm(42, p-1, q-1)
for r, d0 in ((10, 1), (14, 0)):
    hist = Counter()
    for c, d in product(range(1, T, 2), range(d0, T, 2)):
        def h(m):
            return (pow(3, c, m) + pow(5, d, m)) % m
        x = (3 + 5**d0 - h(49)) % 49
        w = 7 if x == 0 else 0 if x % 7 == 0 else 8
        hist[h(p), h(q)] += w
    D = sum(hist.values())
    P = [F(sum(hist[i,j] for j in range(q)), D) for i in range(p)]
    Q = [F(sum(hist[i,j] for i in range(p)), D) for j in range(q)]
    cp, cq = (sum(x*x for x in L) for L in (P,Q))
    c12 = F(sum(x*x for x in hist.values()), D*D)
    e1, e2 = cp/p-F(1,p*p), cq/q-F(1,q*q)
    e12 = c12/(p*q)-cp/(p*q*q)-cq/(p*p*q)+F(1,(p*q)**2)
    v = [F((p+1)*(q+1),p*q)-F(q+1,q)*P[i]-F(p+1,p)*Q[j]
         + F(hist[i,j],D) for i,j in product(range(p),range(q))]
    assert sum(v)/(p*q) == 1
    assert sum((x-1)**2 for x in v)/(p*q) == e1+e2+e12
    A = 1+F(1,p)
    actual = sum(1/(A-a) for a in P)/p
    cap = 1/A+1/(p*A*A)+(p-1/A-1/(A*A))*cp/p
    assert actual <= cap < (1-F(1,p))/A+1
    print(r, e1, e2, e12)

for r, d in ((10, 1), (14, 0)):
    def labels(q):
        return [(pow(3,1+6930*j,q)+pow(5,d,q)) % q for j in range(19)]
    z = labels(361)
    assert len(set(z)) == 19 and len({x % 19 for x in z}) == 1
    gains = []
    for q, j in ((23,0),(191,0),(191,1)):
        h = labels(q)
        w = [q+1-q*(x == h[j]) for x in h]
        gains.append(F(w[0],sum(w)))
    print(r, *gains)
