from fractions import Fraction as F
from math import isqrt, prod

Z, K = 21*2**69, 2**64
C0 = F(693147,10**6)*2**75
lam, beta, B = F(1000001,1000000), F(51,50), F(328,1000)
log43_hi = sum((-1)**(j+1)*F(1,3**j*j) for j in range(1,6))
assert log43_hi + F(2,51) < B
assert F(463,1000)**4 > F(5,14)**3
assert F(631,1000)**4 > F(53,98)**3

v = F(4,5)
integral = 3*v-F(3,10)*v**5+F(1,9)*v**9+B/v**3
D = lam*beta*integral*(F(28,9)*F(463,1000)+F(16,7)*F(631,1000))
P = lam*beta*B/50
small_primes = (3,5,7,11,13,17,19,23,29,31,37,41,43)
kernel_per_log = (F(4,3)*F(891,500)*(1+F(1,5000))
                  *prod(1-F(1,p*p) for p in small_primes))
energy = kernel_per_log*(
    F(101,100)*(D/isqrt(isqrt(Z**3))+51*F(85,84*Z))
    + 51*(101*F(50,9)/C0*P+F(1,Z))
)/(1-P)
assert energy < F(461,10**18)

assert F(104,69)*Z < 2**74-10*K
eps = F(1,2**300)
assert F(461,10**18)+2*F(22,10**9)*eps+eps**2 < (1-eps)*F(462,10**18)
