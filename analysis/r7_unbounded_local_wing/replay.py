from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import lcm

def period(a, m):
    x, k = a % m, 1
    while x != 1:
        x, k = x*a % m, k+1
    return k

ms = (25, 7, 11)
a = [period(9, m) for m in ms]
b = [1]+[period(pow(5, 18, m), m) for m in ms[1:]]
assert a == [10, 3, 5] and b == [1, 1, 5]
X, Y = lcm(*a), lcm(*b)
weights = Counter(tuple((pow(9,x,m) + (pow(5,18*y,m) if i else 0)) % m
                        for i,m in enumerate(ms))
                  for x in range(X) for y in range(Y))
survivors = Counter(sum(w for label,w in weights.items()
                        if all(u != v for u,v in zip(label,target)))
                    for target in product(*(range(m) for m in ms)))
assert sum(survivors.values()) == 25*7*11 and min(survivors) == 78
average_inverse = (F(X*Y,25*7*11) * F(24*6*10,25*7*11)
                   * sum(F(w,k) for k,w in survivors.items()))
assert average_inverse == F(146223850592,139915951175) < 2

H = total = F(0)
for r in range(1, 21):
    H += F(1,r)
    total += H/F(2*r*(2*r+1)) + F(1,(2*r+1)**3)
assert total + F(1,16) + F(1,6400) < F(27,50)
x = F(27,50)
assert 1 + x + x*x/(2*(1-x/3)) == F(7043,4100) < 2
print("PASS: complete 1925-target control and explicit inverse-moment budget")
