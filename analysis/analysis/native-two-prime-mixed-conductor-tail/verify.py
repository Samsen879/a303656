from fractions import Fraction
from math import lcm

def check(p,q):
    def order(a,p):
        return next(j for j in range(1,p) if pow(a,j,p) == 1)
    I = lcm(order(9,p),order(9,q))
    D = lcm(18,order(5,p),order(5,q))
    M = [[0]*q for _ in range(p)]
    for i in range(I):
        for d in range(D):
            u = (17-pow(5,d,27)) % 27
            w = 1 if u == 0 else 4 if u % 3 or u % 9 == 0 else 0
            a = (pow(9,i,p)+pow(5,d,p)) % p
            b = (pow(9,i,q)+pow(5,d,q)) % q
            M[a][b] += w
    R = list(map(sum,M))
    C = list(map(sum,zip(*M)))
    N = sum(R)
    actual = Fraction(sum((p*q*M[a][b]-p*R[a]-q*C[b]+N)**2
                          for a in range(p) for b in range(q)), (p*q)**3*N**2)
    marginal = (Fraction(sum((p*r-N)**2 for r in R), p**3*N**2)
                * Fraction(sum((q*c-N)**2 for c in C), q**3*N**2))
    return actual,marginal,(M[0][1],R[0],C[1],N)

assert check(7,19) == (Fraction(49922,967146075),
                       Fraction(104632,130564720125),(0,27,17,405))
assert check(7,11)[:2] == (Fraction(232,55584375),)*2
print(check(7,19),check(7,11))
