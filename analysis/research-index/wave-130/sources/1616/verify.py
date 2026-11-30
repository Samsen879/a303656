from fractions import Fraction as F

w, C, x = 3*2**364, 2**1208, 2**1209
qlog = 2*w*w                    # log2 of the upper bound for q

U0 = 2**427
stop = F(18480+160000*U0*(1+2*1209)+25000*w*U0,C) + F(50000*859,U0)
assert x//32 > 10*2**257+600
assert x//2 > 2*qlog+507 and x > 3*qlog+506
assert stop+F(3,2**500) < F(1,2**400)

U = 2**512
sq = F(900000*w*U*U,C*C)+F(14416*1029,U)+F(16384*w,C)
assert sq < F(1,2**486)
assert x//2 > qlog+510 and x > 2*qlog+510
assert 217*(F(1,2**243)+F(2,2**500)) < F(1,2**234)

z = F(6,5)*2**114
assert z**16 > w**5
A = 2*F(11,10)*216*12*z
D = 217*(F(315*372,w)+F(1,2**400))
t, delta = F(1,2**155), F(151,10**11)
assert A*t/3 + D/t**2 + F(1,2**78) < delta

assert F(3,350)*(F(113,126)**2+2*F(166,189)**2) == F(335369,16669800)
eps, rho = F(1,10**18), F(243,250)
old = F(3107461996,10**18)
den = 3220063*10**15
caps = (
    F(225004953862798,10**18)-old+delta,
    F(226889986320740,10**18)-rho*old+delta,
    F(730590323972772871,den)+eps+delta,
    F(155940044968311763172,216*den)+2*eps+delta,
)
up = lambda v: -(-v.numerator*10**18//v.denominator)
print(*(up(v) for v in caps))
