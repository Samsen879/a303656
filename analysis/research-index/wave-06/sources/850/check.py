from fractions import Fraction

Q, ell = 432*5*49, 11
C, E = 42, 126
assert pow(9, C, Q//27) == pow(25, E, Q//5) == 1
assert pow(9, 5, ell) == pow(25, 5, ell) == 1

N = [0]*ell
m = Q*ell
a = 27
for _ in range(C*5):
    b = 5
    for _ in range(E*5):
        t = (a+b) % m
        if t % 16 == 0 and (4-t) % 5 and (4-t) % 7:
            N[t % ell] += 1
        b = b*25 % m
    a = a*9 % m

D = C*E*25
V = Fraction(ell*sum(x*x for x in N)-sum(N)**2, (ell*D)**2)
assert V == Fraction(49, 272250)
print(N, sum(N), V, V*Fraction(216,Q))
