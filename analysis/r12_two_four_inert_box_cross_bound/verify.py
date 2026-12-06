from fractions import Fraction as F
from math import isqrt, prod

X, n = 2**48, 480764180700155
assert X < n <= 2*X and n % 216 == 11 and n % 7 == 2
for c, a, ps, box in [
    (4, 557, (1087, 88227679), ((180,220),(540,580))),
    (10, 293, (431,571,727,1019), ((182,189),(190,197),(198,205),(206,213))),
]:
    s = 3**c + 5**5
    assert n-s == 9*a*prod(ps) and a % 4 == 1
    assert all(p % 4 == 3 for p in ps)
    assert all(p > 1 and all(p % d for d in range(2, isqrt(p)+1))
               for p in (a, *ps))
    assert all(X**lo <= p**1000 <= X**hi
               for p, (lo, hi) in zip(ps, box))
    print(s, (n-s)//9)

assert F(216,196)*prod(F(7,l) for l in (182,190,198,206)) < F(19,10**7)
assert (2*F(4,100)**2)**2 > (F(1,100)*F(58,100))**2*F(28,100)
print(F(49,5120000) - F(209,30000000))

