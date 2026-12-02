from fractions import Fraction
from collections import Counter

joint = Counter()
for c in range(0, 30, 2):
    for d in range(90):
        u = (17-pow(5,d,27)) % 27
        w = 1 if u == 0 else 4 if u % 3 or u % 9 == 0 else 0
        a = (pow(3,c,7)+pow(5,d,7)) % 7
        b = (pow(3,c,11)+pow(5,d,11)) % 11
        joint[a,b] += w
W = [9,21,12,33,12,24,24]
C = [0,2,3,2,2,2,3,3,3,2,3]
assert all(joint[a,b] == W[a]*C[b]
           for a in range(7) for b in range(11))
m = [(Fraction(8*135,7)-w)/162 for w in W]
u = [Fraction(1,11)-Fraction(c,25) for c in C]
assert sum(u) == 0
assert sum(x*x for x in m)/7 * sum(x*x for x in u)/11 == Fraction(33191,40020750)
print('exact native joint phase coefficient', Fraction(33191,40020750))
