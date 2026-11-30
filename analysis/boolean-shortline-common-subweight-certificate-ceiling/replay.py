from fractions import Fraction as F
from math import isqrt

def order9(p):
    a, j = 9 % p, 1
    while a != 1:
        a, j = 9*a % p, j+1
    return j

small = sum(min(F(1), F(2, order9(p))) / (p-1)
            for p in range(5, 1001, 4)
            if all(p % d for d in range(2, isqrt(p)+1)))
H = 1 + F(11,5)*(F(21,20)*F(7,3)-1+F(1,9))
S = F(3,8) + 2*F(11,5)*F(1001,1000)*F(13,10)*(F(4,27)+F(8,729))
ratio2 = F(18,16)**2 * F(3,10)
assert small < F(3,8) and H < F(9,2) and S < F(4,3)
assert ratio2 < F(2,3)**2
print(small.numerator*10**6//small.denominator, H, S, ratio2)
