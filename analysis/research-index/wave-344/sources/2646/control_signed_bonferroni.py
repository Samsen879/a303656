from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, floor, isqrt, prod

Z, scale = 2**26, 10**12
sieve = bytearray(Z//2)
for p in range(3, isqrt(Z)+1, 2):
    if not sieve[p//2]:
        i = p*p//2
        sieve[i::p] = b"\1"*((len(sieve)-1-i)//p+1)

count = reciprocal = 0
for i in range(3, Z//2, 2):
    if sieve[i]:
        continue
    count += 1
    p = 2*i+1
    if p > 35801:
        reciprocal += (scale+p-2)//(p-1)
assert (count, reciprocal) == (1979314, 270760259111)
assert F(reciprocal,scale)+F(19,1000) < F(3,10)
assert F(19,1000)*(1+F(1,Z)) < F(1,50)
assert 26*count+18 < 52000000
assert max(3**27225, 5**10000) < 2**44000

ell, D, T, Q = 290000000, 120000000, 22000000, 384928028
m, k, coef = 1500, 1500, 4520
r = 52000000+44000*(k+1)
assert 29*(k+1)+(k+2).bit_length() < 44000 and r < ell//2
assert 2**coef*F(m,50)**(k+1)/factorial(k+1) < F(1,2**1484)
rho = (4+T-D+Q-ell+1)//2
errors = (4+coef+44000+r-ell//2,
          2+coef+44000+r+D+T-ell,
          coef+44000+rho,
          26+25820+D+T-ell//2,
          25+25820+2*(D+T)-ell)
assert errors == (-26907476,-29907478,-1487464,-2974154,-5974155)
assert max(errors) < -10000

labs = [3**u+5**v for u,v in product(range(4),range(3))]
X, P = F(443,4), (19,23,31)
assert floor(2*X)-floor(X) == 111
assert labs.count(28) == 2 and max(labs) < X/2
row = next((u,v) for u,v in combinations(labs,2)
           if u != v and u%23 == v%23)
assert row == (6,52)

for labels in ((28,28), row):
    for n in range(floor(X)+1, floor(2*X)+1):
        hits = [any((n-h)%p == 0 for h in labels) for p in P]
        exact = int(not any(hits))
        partial = sum((-1)**j*sum(prod(z) for z in combinations(hits,j))
                      for j in range(3))
        assert abs(exact-partial) <= prod(hits)
    for shift in (2,28):
        for p in P:
            targets = {h%p for h in labels}
            count = sum((u*u+v*v+shift)%p in targets
                        for u,v in product(range(p),repeat=2))
            assert F(count,p*p) <= len(targets)*F(p+1,p*p)

print("PASS actual low-inert receipt, directed reserves, and repeated-label window controls")
