#!/usr/bin/env python3
"""Exact arithmetic completing the screen-12 deduction after the moment gate."""
from fractions import Fraction as F
from math import factorial
import json

def exp_partial(x, terms):
    return sum((x**k/F(factorial(k)) for k in range(terms)), F(0))

# All log upper bounds use a finite positive exponential partial sum.
assert exp_partial(F(11,10),7) > 3
assert exp_partial(F(2),6) > 7
assert exp_partial(F(12,5),11) > 11
assert exp_partial(F(3),8) > 19
assert exp_partial(F(17,10),7) > 5
assert 2*(F(1,2)+F(1,2)**3/3) == F(13,12)

# Exact orders of 3^18 modulo the three correction primes.
orders = {}
for p in [7,11,19]:
    a = pow(3,18,p)
    orders[p] = next(k for k in range(1,p) if pow(a,k,p)==1)
assert orders == {7:1,11:5,19:1}
correction = sum(F(39,2)/((p-1)*logupper)-F(1,(p-1)*orders[p])
                 for p,logupper in [(7,F(2)),(11,F(12,5)),(19,F(3))])
assert correction == F(9203,3600)
effective = 1+F(99,5)*F(13,25)-correction
assert effective == F(157313,18000) and effective < 9

# gamma > H_20-log21 > 11/20, hence exp(-gamma)<11/19.
assert exp_partial(F(609,200),21) > 21
harmonic = sum((F(1,k) for k in range(1,21)),F(0))
assert harmonic-F(609,200) > F(11,20)
assert exp_partial(F(11,20),6) > F(19,11)
product_upper = F(8,9)*F(48,49)*F(120,121)
assert product_upper == F(5120,5929)
# pi<22/7, from integral_0^1 x^4(1-x)^4/(1+x^2)dx=22/7-pi>0.
c_squared = F(9,4)*F(11,7)*F(11,19)*product_upper
assert c_squared == F(11520,6517) and c_squared < F(16,9)

rho_results = []
for rho,delta in [(F(19,20),F(67,216)),(F(951,1000),F(1813,5832))]:
    theta = (1-delta)*rho+(F(1,2)-delta)*F(591,10000)+F(12,100000)
    gap = F(2,3)-theta
    assert gap > 0
    rho_results.append({'rho':str(rho),'delta':str(delta),'theta_upper':str(theta),'gap':str(gap)})
assert rho_results[0]['gap']=='49/10800000'
assert rho_results[1]['gap']=='731/97200000'
# A lower bound on s0 proves level0 never meets this sufficient inequality at .951.
assert 162*F(11,10)*F(17,10)*F(57,1000)**2 == F(49212603,50000000) < 1
level0_mu_lower = F(149,216)*F(951,1000)+F(41,216)*F(57,1000)
assert level0_mu_lower-F(2,3) == F(1,6000)
print(json.dumps({'moment_required':'I < 13/25',
                  'three_order_correction_lower':str(correction),
                  'effective_constant_upper':str(effective),
                  'Mertens_constant_squared_upper':str(c_squared),
                  'screen_eventual_constant':12,'height_constant':100000,
                  'eventual_rank_coefficient':'1/200000',
                  'level0_rho0951_mu_lower_excess_over_two_thirds':'1/6000',
                  'cases':rho_results},indent=2))
