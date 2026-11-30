from fractions import Fraction as F
from itertools import combinations
from math import gcd

def factor(n):
    out, r = [], 2
    while r*r <= n:
        e = 0
        while n % r == 0:
            n //= r
            e += 1
        if e:
            out.append((r, e))
        r = 3 if r == 2 else r+2
    return out + ([(n, 1)] if n > 1 else [])

X = 10**15
for A,p,q,f0,ell,expected_z in (
    (1768,207547,333103,19,29,15278730755981),
    (1832,188351,380047,23,37,16392331234433),
):
    assert X**7 <= (9*A)**25 and (9*A)**250 <= X**71
    assert X**351 <= p**1000 <= X**355 and p < q
    assert all(factor(r) == [(r,1)] and r%4 == 3 for r in (p,q,f0))
    assert all(r%4 == 1 and e == 1 for r,e in factor(A//8))
    assert factor(ell) == [(ell,1)] and ell%4 == 1

    for d0 in (0,1):
        h,t = 3**4+5**d0,3**12+5**d0
        n = h+9*A*p*q
        assert max(h,t) <= X//2
        assert X < n <= 2*X and n%24 == 10+4*d0
        assert gcd(A*p*q,abs(h-t)//9) == 8
        assert n-t == 72*expected_z
        z = (n-t)//72
        fz = factor(z)
        assert all(e == 1 for r,e in fz)
        assert z % (f0*ell) == 0
        inert = [r for r,e in fz if r%4 == 3 and r not in (f0,ell)]

        def triples(eps):
            return [(u,v,w) for u,v in combinations(inert,2)
                    for w in inert if w not in (u,v)
                    and abs(u*v-w) <= eps*min(u*v,w)]

        assert triples(F(1,40)) == []
        assert triples(F(2,77)) == [(7,11,79)]
        assert z % (ell*7*11*79) == 0
        print(n%24,A,z,triples(F(2,77)))
