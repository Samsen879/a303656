from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, lcm, prod

def prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))

def order(base, p, factors):
    k = prod(factors)
    assert all(prime(r) for r in factors) and pow(base,k,p) == 1
    assert all(pow(base,k//r,p) != 1 for r in set(factors))
    return k

rows = [
    (151631087, [23789], [3187,23789]),
    (326751167, [23743], [7,983,23743]),
    (517342451, [23677], [5,5,19,23,23677]),
    (81944351, [61,401], [5,5,61,67,401]),
    (78939491, [5,7,61], [7,7,19,61]),
]
ps = [p for p,_,_ in rows]
a, b = {}, {}
for p, f3, f5 in rows:
    assert prime(p) and p%4 == 3 and 2**26 < p < 2**29
    a[p], b[p] = order(3,p,f3), order(5**18,p,f5)
    assert a[p]%2 == 1
    assert a[p] <= 24400 or (p == 81944351 and a[p] == 24461)

q = ps[-1]
assert order(5,q,[7,7,19,61]) == b[q] and gcd(18,b[q]) == 1
g, n = gcd(a[q],b[q]), a[q]*b[q]
tags = Counter()
for i in range(a[q]//g):
    x, y = pow(3,i,q), 1
    for _ in range(b[q]):
        t = (x+y)%q
        assert t
        tags[pow(t,g,q)] += 1
        y = 5*y%q
    assert y == 1
hist = Counter(tags.values())
assert hist == {1:61208,2:47065,3:23824,4:9203,5:2895,
                6:765,7:153,8:20,9:3,10:1}
assert g*sum(j*m for j,m in hist.items()) == n

e = {p:F(300,49*max(a[p],b[p])) for p in ps}
e[q] = F(300,49)*F(3,n) + F(125,7)*sum(
    F(g*m*j*max(j-3,0),n*n) for j,m in hist.items())
assert e[q] == F(1884580,9640175648509)

R = F(204,1000)
assert F(203071536740874548,10**18)+F(3,2**1200) < R
def sqrt_up(x):
    scale = 10**20
    return F(isqrt(x.numerator*scale**2//x.denominator)+1,scale)

c = {p:prod(F(r-1,r) for r in ps[i+1:]) for i,p in enumerate(ps)}
base = {p:c[p]**2*e[p]/p for p in ps}
line = {p:(sqrt_up(base[p])+F(5,7)*(1-c[p]))**2 for p in ps}
knot = {p:(sqrt_up(base[p])+F(15,7)*(1-c[p]))**2 for p in ps}
for terms, one, five in [(base,20,32), (line,24,42), (knot,32,69)]:
    assert R*terms[81944351] < F(one,10**9)**2
    assert R*sum(terms.values()) < F(five,10**9)**2

K, h = 2**29, 17189128703
assert prime(h) and h%4 == 3 and order(3,h,[37]) == 37
assert order(5**18,h,[37,232285523]) == 8594564351 > K

Eblock = F(300,49)*(F(1,2*50**2*K) + sum(
    F(1,p*r*max(lcm(a[p],a[r]),lcm(b[p],b[r])))
    for p,r in combinations(ps,2)))
Pblock = F(300,49*50*K) + sum(knot.values())
gap = 1/(9500**2*R) - F(54,10**9) - Pblock
assert gap > 0 and gap**2 > 4*Eblock*Pblock
