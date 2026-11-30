from fractions import Fraction as F
from math import gcd, isqrt

X, h, hp, p = 80000000000000, 82, 531442, 80039
delta = (h-hp)//9
assert (h-hp)%864 == 0 and hp <= X//2

def prime(n):
    return n > 1 and all(n%d for d in range(2,isqrt(n)+1))

assert prime(p) and p%4 == 3
assert X**351 <= p**1000 and p**200 <= X**71
for A,q,xy in ((968,116239,(33878,3000798)),
               (872,127703,None)):
    a, n, m = 9*A, h+9*A*p*q, A*p*q+delta
    assert prime(q) and q%4 == 3 and p < q
    assert X <= n <= 2*X and n%24 == 10
    assert X**7 <= a**25 and a**250 <= X**71
    assert A in (22**2+22**2, 26**2+14**2)
    assert A%3 and m%3 and gcd(A,abs(delta)) == 8
    if xy:
        assert sum(x*x for x in xy) == m and m%11 != 0
    else:
        assert m%11 == 0 and m%121 != 0
    print(A,q,n,m,m%121)

ell = 11
for k in (1,2):
    M = ell**(2*k)
    units = [q for q in range(M) if q%ell]
    def rejected(q):
        m = (872*p*q+delta) % M
        v = 0
        while m and m%ell == 0:
            m //= ell
            v += 1
        return bool(m and v%2)
    unit = F(sum(map(rejected,units)),len(units))
    mixed = (1-F(1,ell**2))*unit
    assert mixed == (1-F(1,M))/ell
    print(k,unit,mixed)
