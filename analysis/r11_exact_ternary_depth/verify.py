from collections import Counter
from fractions import Fraction as F

def cycle(b, q):
    seen, values, x = {}, [], 1 % q
    while x not in seen:
        seen[x] = len(values)
        values.append(x)
        x = x*b % q
    return values[seen[x]:]

def energy(q):
    A, B = cycle(3, q), cycle(5, q)
    counts = Counter((x+y) % q for x in A for y in B)
    return F(q * sum(v*v for v in counts.values()), (len(A)*len(B))**2)

for a, p, expected in [(1, 7, F(7, 36)), (2, 19, F(19, 324)),
                       (1, 11, F(0)), (2, 7, F(0))]:
    m = 3**(a+1)
    E = energy(m*p) - energy(m*p//3) - energy(m) + energy(m//3)
    assert E == expected
    print(a, p, E, E/(m*p)**2)
