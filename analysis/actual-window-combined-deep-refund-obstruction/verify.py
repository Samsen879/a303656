from fractions import Fraction as F
from math import isqrt

Z = 21*2**69
C0, Cp = F(693147,10**6)*2**75, F(25,36)*2**75
W = isqrt(Z)
N0 = F(27,50)*C0**2
r34 = isqrt(isqrt(Z**3))
r78 = isqrt(isqrt(isqrt(Z**7)))

k = (F(100003,100000)*F(51,50)*F(22,7)*F(99,70)
     *F(8,3)*(F(11,10)+F(73,50)))
assert F(11,10)**4 > F(55,49)**3
assert F(73,50)**4 > F(81,49)**3
assert k < 31 and 578**8 > Z
assert 2*Cp/(50*Z)+F(1,Z)+F(W+6,Z)+F(1,W) < F(1,11)

outer = (F(101,100)*(F(14,50*r34)+F(2,Z))
         + 101*F(50,9)*(1+2*F(25*75,36))/C0 + 1/C0)
deep = (F(6,Z)
        + F(101,100)*((4800+F(62,5)*578+52)/Z
                       + F(31,25*r78)+F(2,Z))
        + 101*F(50,9)/C0*(F(W,Z)+F(1,W)))
assert 38*(F(11,10)*deep+6/N0) < F(4341,10**20)
assert 38*(F(11,10)*(outer+F(1,Z)+deep)+9*2**68/N0) < F(456,10**18)
from collections import Counter
L=[sum(4*a**j<=10**7 for j in range(40)) for a in [3,5]]
Q=432
R=Counter((a*a+b*b)%Q for a in range(Q) for b in range(Q))
J=lambda t:sum(F(R[(t-3**i-5**j)%Q],Q*L[0]*L[1]) for i in range(L[0]) for j in range(L[1]))
x,y=J(0),J(216)
assert (x,y)==(F(263,210),F(89,70)) and (x-y)**2/4==F(1,11025)
print("Omitted-prime-power scalar bounds and exact native dyadic control verified.")
