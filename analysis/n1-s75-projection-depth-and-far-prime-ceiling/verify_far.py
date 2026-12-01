from fractions import Fraction as F
from math import factorial, isqrt

Z, K = 21*2**69, 2**64
Y = Z**2
C0 = F(693147,10**6)*2**75
N0 = F(27,50)*C0**2

# R <= a+d*u, and log(R)+1/log(Y) <= c+d*u.
a, d, c = F(53,50), F(1,50), F(7,100)
coeff = (a*a*c, a*a*d+2*a*d*c, 2*a*d*d+d*d*c, d**3)
M = sum(factorial(j)*v for j,v in enumerate(coeff))
M2 = a*a+2*a*d+2*d*d
assert 2*F(51,50)*M2/99 < F(1,40)
assert F(101,100)*(1+F(3,4)+F(3,4)**2/(2*(1-F(1,4)))) < F(9,4)

root = isqrt(isqrt(Y**3))
near = (2*F(51,50)*(F(1,root)+F(3,Y)) + 2*F(51,50)/Y
        + F(100,9)*F(51,50)**2*M/C0)
far = 99*F(9,4)*(near+F(1,40)/C0+6*K/N0)
assert far < F(107,10**22)

eps = F(1,2**300)
physical_cap = F(47,10**17)
assert F(104,69)*Z < 2**74-10*K
assert F(4699,10**19)+far+2*F(22,10**9)*eps+eps**2 < (
    (1-eps)*physical_cap)

# Unchanged s=75 allocation and required refund.
A = 1/(1-F(291803558458345998,10**24))
beta = F(271772074279126736580-759407019371064967,10**24)*A
g, w, k = F(111,20), F(17,100), F(8,225)
t = k*w/g
S = F(891,500)*(51+F(1,100))
r34, r78 = isqrt(isqrt(Z**3)), isqrt(isqrt(isqrt(Z**7)))
Rraw = (F(101,100)*(24*(F(12,r34)+F(168,r78)
                       +(6019+510+F(37,50))/Z)
                   +F(3936,25*Z))*F(2500,24649)
        +(20000*(1+F(25*75,18))+512)/C0)
Phi = (F(50,9)/C0*(F(3,2)*(S-50)+F(8,5))
       +F(325,108)*Z/C0**2+F(775,72)*S/C0**2)
delta = F(15,2)*F(4*11**11,13**13)*(w-beta)**13/(A**12*w*w)
test = g*g/(k*k*A**3)*((A-1)*F(7,20)+beta*F(31,100))+delta/t**2
x = Phi*test
sq = F(isqrt(x.numerator*2**600//x.denominator)+1,2**300)
e, f = F(1,2**220), 1+F(1,10**18)
room = F(224202369437801-224201585006408-2,10**18)
need = (delta+f*(Rraw+Phi+4*e)/t**2+2*f*sq+6*f*e/t-room)*t*t/f
assert F(47039,10**20) < need < F(4704,10**19)
assert need-physical_cap > F(39,10**20)
