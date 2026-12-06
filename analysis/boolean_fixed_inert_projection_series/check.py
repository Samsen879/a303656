from fractions import Fraction

Q, q, p = 432*5*49, 11, 23
C, E = 42*5*11, 126*5*11
m = Q*q*p
assert pow(25,5,121) == 78
assert pow(9,11,p) == pow(25,11,p) == 1

N = [[0]*p for _ in range(q)]
a = 27
for _ in range(C):
    b = 5
    for _ in range(E):
        t = a+b
        if t % 16 == 0 and (4-t) % 5 and (4-t) % 7:
            N[t % q][t % p] += 1
        b = b*25 % m
    a = a*9 % m

R = list(map(sum,N))
S = list(map(sum,zip(*N)))
A = sum(R)
ss = sum((q*p*N[x][y]-q*R[x]-p*S[y]+A)**2
         for x in range(q) for y in range(p))
v = Fraction(ss,(q*p)**3*(C*E)**2)
assert v == Fraction(196,10649497375)
print(v, v*Fraction(216,Q))
