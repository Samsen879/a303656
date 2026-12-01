from fractions import Fraction
from math import lcm

def energy(p):
    def order(a):
        return next(j for j in range(1,p) if pow(a,j,p) == 1)
    h, D = order(9), lcm(18, order(5))
    row = [0]*p
    for d in range(D):
        u = (17-pow(5,d,27)) % 27
        w = 1 if u == 0 else 4 if u % 3 or u % 9 == 0 else 0
        for i in range(h):
            row[(pow(9,i,p)+pow(5,d,p)) % p] += w
    N = sum(row)
    assert N == 45*h*(D//18) and N % p
    return Fraction(sum((p*w-N)**2 for w in row), p**3*N**2)

assert [energy(p) for p in (7,11,19)] == [
    Fraction(116,33075), Fraction(18,15125), Fraction(902,3947535)]
print(*(str(energy(p)) for p in (7,11,19)))
