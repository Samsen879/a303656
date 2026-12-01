from collections import Counter
from fractions import Fraction as F
from math import isqrt

Z, K = 21*2**69, 2**64
Y, V = 4*Z//3, 128*Z
C0 = F(693147,10**6)*2**75
d = F(2449,3072)
eta = 16*d/F(840*50)
dp, dm = d+eta, d-eta

assert Z > 8*10**9 and 50+7*F(69,100) > 54
assert F(541,1000)**4 > (F(7,20)/dm)**3
assert F(738,1000)**4 > (F(53,100)/dm)**3
lam = F(1000001,1000000)
assert (lam*dp*F(22,7)*F(99,70)
        *(F(28,9)*F(541,1000)+F(16,7)*F(738,1000))) < 12
rV, rY = 1413755227871165135, 595089360592410722
assert rV**4 <= V**3 and rY**5 <= Y**4

assert 2*sum(F(1,2**(2*i+1)*(2*i+1)) for i in range(3)) > F(109,100)
assert 47*F(109,100) > 51 and F(25*46**2,324) < 164
Pmid = F(51,50)*F(72,100)
Pshell = lam*F(51,50)*F(328,1000)/50
W = isqrt(Z)
assert Pshell+Pmid+F(W+6,Z)+F(1,W) < F(3,4)
assert 1+F(3,4)+F(3,4)**2/(2*(1-F(1,4))) < F(9,4)

stationary = (F(12,54*rV)+F(2,V)
              +(dp*F(5,4)+2*eta)/(50*rY)+F(1,Y))
prefix = 101*(F(50,9)/C0+164/C0**2)*Pmid
increment = 99*F(9,4)*(F(101,100)*stationary+prefix+F(1,Y)
                       +F(6,Z)*Pmid)
assert increment < F(4652,10**20)

E = F(4184,10**19)+increment
eps = F(1,2**300)
assert F(104,69)*Z < 2**74-10*K
assert E+2*F(22,10**9)*eps+eps**2 < (1-eps)*F(465,10**18)

# Literal control with f=2, k=10 and remainder r=1.
M, X = 11*8*9, 4*3**12
L3 = sum(4*3**i <= X for i in range(40))
assert L3 == 13
mu = Counter(pow(3,i,M) for i in range(L3))
cycle = Counter(pow(3,i,M) for i in range(2,12))
assert len(cycle) == 10 and pow(3,12,M) == pow(3,2,M)
assert sum((F(mu[r],L3)-F(cycle[r],10))**2
           for r in mu.keys() | cycle.keys()) == F(33,1690)
