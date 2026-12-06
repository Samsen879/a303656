from collections import Counter
from fractions import Fraction
from itertools import product
from math import lcm, prod

def energy(ps):
    def order(a,p):
        return next(j for j in range(1,p) if pow(a,j,p)==1)
    I = lcm(*(order(9,p) for p in ps))
    D = lcm(18, *(order(5,p) for p in ps))
    subsets = [tuple(j for j in range(3) if s>>j&1) for s in range(8)]
    tables = [Counter() for _ in subsets]
    for i,d in product(range(I),range(D)):
        u = (17-pow(5,d,27)) % 27
        w = 1 if u == 0 else 4 if u % 3 or u % 9 == 0 else 0
        x = [(pow(9,i,p)+pow(5,d,p)) % p for p in ps]
        for S,T in zip(subsets,tables):
            T[tuple(x[j] for j in S)] += w
    N = tables[0][()]
    num = 0
    for x in product(*(range(p) for p in ps)):
        z = sum((-1)**(3-len(S))*prod(ps[j] for j in S)
                * T[tuple(x[j] for j in S)] for S,T in zip(subsets,tables))
        num += z*z
    return Fraction(num,prod(ps)**3*N**2)

assert energy((7,11,19)) == Fraction(99844,1625342709375)
assert energy((7,19,31)) == Fraction(5313038,23235684451875)
print(energy((7,11,19)),energy((7,19,31)))
