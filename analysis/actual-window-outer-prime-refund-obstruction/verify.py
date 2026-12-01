from fractions import Fraction as F
from math import isqrt, prod

Z = 21*2**69
C0, Cplus = F(693147,10**6)*2**75, F(25,36)*2**75
N0 = F(27,50)*C0**2
assert 2*Cplus/(50*Z) + F(1,Z) < F(1,11)

packing = (F(1000001,1000000)*F(51,50)*F(22,7)*F(99,70)
           *(F(28,9)*F(463,1000)+F(16,7)*F(631,1000)))
assert packing < 14
assert F(463,1000)**4 > F(5,14)**3
assert F(631,1000)**4 > F(53,98)**3

S = (F(101,100)*(F(14,50*isqrt(isqrt(Z**3)))+F(2,Z))
     + 101*F(50,9)*(1+2*F(25*75,36))/C0 + 1/C0)
total = F(11,10)*(S+F(1,Z)) + 6*2**68/N0

ps = [p for p in range(7,35802,4)
      if all(p % j for j in range(2,isqrt(p)+1))]
Br = F(7,4)*F(107,81)*prod(1+F(p-1,p*p) for p in ps)
assert len(ps) == 1913 and Br < F(27,5)
assert F(3,2)*F(891,500)*(14+F(1,26)) < 38
assert F(27,5)*total < F(5861,10**20)
assert 38*total < F(4124,10**19)
