from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, lcm, prod

W, D = (7,11,43,127,199), (19,163,271)
def order(p):
    assert p%4 == 3 and all(p%j for j in range(2,isqrt(p)+1))
    return next(k for k in range(1,p) if pow(5,k,p) == 1)

o = {p:order(p) for p in W+D}
assert all((o[p]%9 == 0) == (p in D) for p in o)
L = lcm(*(o[p] for p in W))
g = gcd(L,18)
counts = Counter()
for b in range(216):
    A = [(c,d) for c,d in product(range(2),range(18))
         if (b-3**c-5**d)%8 == 2-b%2
         and ((b-5**d)%3 or (b-5**d)%27 in (9,18))]
    counts[len(A)] += 1
    c,d = A[0]
    e = A[1][1] if len(A) == 2 else (d+6)%18
    assert (c,e) in A and (e-d)%18 in (6,12) and (e-d)%g == 0
    h = ((e-d)//g)*pow(18//g,-1,L//g) % (L//g)
    assert all((18*h+d-e)%o[p] == 0 for p in W)
    assert all((18*h+d-e)%o[p] != 0 for p in D)
assert counts == {2:72,9:144}

A,B = ({(3*pow(9,x,19)+pow(5,d,19))%19 for x in range(9)}
       for d in (5,17))
assert len(A) == len(B) == 9 and A&B == {0,3,12,17}
n = 2 + 216*((-2)*pow(216,-1,19)%19) + 216*19*10**30
assert n%216 == 2 and n%19 == 0
for c,d in ((29,23),(23,35)):
    r = n-3**c-5**d
    assert r > 0 and r%19 == 0
print(sorted(counts.items()), prod(F(p-2,p-1) for p in D), sorted(A&B))
