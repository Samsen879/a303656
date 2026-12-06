from fractions import Fraction as F
from math import gcd, isqrt, prod

rows = [
    (20707, 5, [2, 3, 7, 17, 29]),
    (28181, 2, [2, 2, 5, 1409]),
    (4452599, 7, [2, 79, 28181]),
    (8905199, 7, [2, 4452599]),
    (658984727, 5, [2, 37, 8905199]),
    (954209884697, 3, [2, 2, 2, 181, 658984727]),
    (299324190310832537, 3, [2, 2, 2, 113, 347, 954209884697]),
    (12396212017532818687319, 7, [2, 20707, 299324190310832537]),
]
proved = set()
for n, g, factors in rows:
    assert prod(factors) == n-1
    assert all(q in proved or
               (2 <= q < 2000 and all(q % d for d in range(2, isqrt(q)+1)))
               for q in factors)
    assert pow(g,n-1,n) == 1
    assert all(gcd(pow(g,(n-1)//q,n)-1,n) == 1 for q in set(factors))
    proved.add(n)

p = rows[-1][0]
Z, C0 = 21*2**69, F(693147,10**6)*2**75
k = (p-1)//2
assert p == Z+1367 and p % 4 == 3 and F(3,5)*C0 > k
for a in (3,5):
    assert pow(a,k,p) == 1
    assert all(pow(a,k//q,p) != 1 for q in (20707,299324190310832537))
assert F(9,p*p*(p-1)) < F(4725,10**69)

N0 = F(27,50)*C0**2
S = (F(101,100)*(F(14,50*isqrt(isqrt(Z**3)))+F(2,Z))
     + 101*F(50,9)*(1+2*F(25*75,36))/C0
     + 1/C0 + 3*2**68/N0)
assert S < F(9866,10**21)
assert 9*S/(1-S) < F(9,10**17)
