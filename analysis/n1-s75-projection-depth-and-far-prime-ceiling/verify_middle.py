from fractions import Fraction as F
from math import isqrt

Z, K = 21*2**69, 2**64
Y, C0 = 4*Z//3, F(693147,10**6)*2**75
W, A = isqrt(Z), 23_000_000
assert 2**24 < A and A**3 < Z < 70**12
assert 31**4 < 19**4*2**3 and 31**4 < 11**4*4**3
assert F(11,10)**4 > F(55,49)**3
assert F(73,50)**4 > F(81,49)**3
assert (F(100003,100000)*F(51,50)*F(22,7)*F(99,70)
        *F(8,3)*(F(11,10)+F(73,50))) < 31

for p in range(7,40001,2):
    if all(p % d for d in range(3,isqrt(p)+1,2)):
        assert pow(3,p-1,p*p) != 1 or pow(5,p-1,p*p) != 1

r78, r34 = isqrt(isqrt(isqrt(Z**7))), isqrt(isqrt(A**3))
bad = (F(19,25*r78)+F(2,Z)+F(19,16*A*A*r34)+F(2,A**3)
       +(F(22,5)*70+36)/Z)
D = (F(6,Z)+F(101,100)*(bad+F(53,Z)+F(1,W*W))
     +2*101*F(50,9)/C0*(F(W,Z)+F(1,W)))
P = F(1000001,1000000)*F(51,50)*F(328,1000)/50
fac = 1/(1-P-F(W+6,Z)-F(1,W))
old = (F(461,10**18)*(1-P)+99*D)*fac

ypow = 3_274_837_665_644_978_801
assert ypow**6 < Y**5
Pnew = F(51,50)*F(72,100)
assert Pnew < F(3,4)
mean = ((F(51,50)*F(6,5)+F(2,50))/(50*ypow)
        +F(5,Y)+F(100,9)*Pnew/C0)
new = 99*fac*F(3,2)*mean
assert new < F(125,10**20)
assert old+new < F(4699,10**19)

eps = F(1,2**300)
assert F(104,69)*Z < 2**74-10*K
assert F(4699,10**19)+2*F(22,10**9)*eps+eps**2 < (
    (1-eps)*F(47,10**17))
