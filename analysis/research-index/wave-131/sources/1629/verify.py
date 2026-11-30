from fractions import Fraction as F
from math import isqrt

n, s = 140, 328
w, C, x = 2**n, 2**(s-1), 2**s
qlog = 2*w*w
N = lambda j: F(1, 2**j)

primes = [p for p in range(7, 40001, 4)
          if all(p % d for d in range(2, isqrt(p)+1))]
P = F(1)
for p in primes:
    P *= F(p-1, p)
assert len(primes) == 2116 and P < F(13, 32)
L = (2+2*n)*F(25, 36)           # upper bound for log(4w^2)
assert F(15,8)*L < 368
assert F(5,8)*L*F(13,32) < 50
assert 400*400*2**300 < 3**400  # w*400*3^-w < 2^-300 for w >= 400
assert (3+1/F(w))*F(15,16)*(2+L)+N(300) < 557
assert (3+N(365))*F(15,16)*512+N(300) < 1441

U = 2**160
err = (F(18480+160000*U*(1+2*s)+800*368*U,C)
       + F(50000*325,U))
assert x//32 > 10*2**257+300
assert x//2 > 2*qlog+207 and x > 3*qlog+206
assert err+3*N(200) < N(135)

U = 2**218
fft = F(30000*368*U**2,C**2)+F(14416*441,U)+F(512*368,C)
assert fft < N(192)
assert x//2 > qlog+210 and x > 2*qlog+210
assert 217*(N(96)+2*N(200)) < N(88)
assert x > qlog+70

D, A, t = 217*(F(557,w)+N(135)), 2*F(11,10)*216*50, N(45)
delta = F(35,10**11)
assert A*t/3+D/t**2+2*N(88)/t < delta

e, eps, rho = F(3107461996,10**18), F(1,10**18), F(243,250)
den = 3220063*10**15
caps = (F(225004953862798,10**18)-e+delta,
        F(226889986320740,10**18)-rho*e+delta,
        F(730590323972772871,den)+eps+delta,
        F(155940044968311763172,216*den)+2*eps+delta)
print(*(-(-v.numerator*10**18//v.denominator) for v in caps))
