from collections import Counter
from fractions import Fraction as F

g2 = (F(1,2), F(1), F(1), F(0), F(1,2), F(1), F(0), F(0))

def g3(a):
    if a % 3:
        return F(1)
    if a % 9:
        return F(0)
    return F(1) if a % 27 else F(1,4)

def gamma(a):
    return g2[a % 8] * g3(a)

assert all((3**(4+c) - 3**(6+c)) % 216 == 0 for c in range(2))
assert pow(5,18,216) == 1
shifts = [(3**(4+c)+5**d) % 216 for c in range(2) for d in range(18)]
lam = [sum((gamma(r-s) for s in shifts), F(0))/36 for r in range(216)]

assert Counter(lam) == {
    F(7,32): 36, F(5,16): 72, F(13,32): 36, F(1,2): 72
}
assert sum(lam)/216 == F(3,8)
assert F(8,3)*sum(lam)/216 == 1

