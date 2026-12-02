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
assert old+new<F(469805,10**21)

from fractions import Fraction as F
from math import isqrt

Z, C0, K = 21*2**69, F(693147,10**6)*2**75, 2**64
Y, B = 4*Z//3, 2**85
rY8, rY7 = 56174053289538451892, 190916644042923953
rY9, rB9 = 99175627942094474795, 106854955625126151883567
assert rY8**9 <= Y**8 and rY7**9 <= Y**7
assert rY9**10 <= Y**9 and rB9**10 <= B**9

beta = F(51,50)
assert beta*(F(85*25,36*50)-1+F(1,50)) < F(21,100)
x = F(57,100)
assert 1+x+x*x/2+x**3/6 > F(102,58)
assert beta*(x+F(1,58)) < F(3,5)

PS = F(22,25)/(50*F(7,9)*rY7)
assert 1/(1-PS) < F(101,100)
MS = F(44,25)/(50*F(8,9)*rY8) + (F(5,3)/C0+F(1,Y))*PS

# Abel summation of p^(-1-9/10), retaining the lower theta boundary.
c = beta*F(10,9)+F(2,50)
m1, m2 = c/(50*rY9)+F(1,Y), c/(58*rB9)+F(1,B)
d1 = F(325,162)*2**71/C0**2*F(21,100)
d2 = F(50,9)/C0*F(3,5)

def sqrt_up(x):
    return F(isqrt(x.numerator*2**400//x.denominator)+1,2**200)

ML = (sqrt_up(m1)+sqrt_up(d1))**2
ML += (sqrt_up(m2)+sqrt_up(d2))**2 + F(1,Y)
short = 99*F(9,4)*F(17,8)*F(101,100)*MS
asymmetric = 99*F(9,4)*F(3,2)*ML
assert short < F(338,10**21) and asymmetric < F(181,10**21)

periodic = F(469805,10**21)+F(107,10**22)+short+asymmetric
eps = F(1,2**300)
assert F(104,69)*Z < 2**74-10*K
assert periodic+2*F(22,10**9)*eps+eps**2 < (
    (1-eps)*F(47034,10**20))
assert F(47039,10**20)-F(47034,10**20) == F(5,10**20)
