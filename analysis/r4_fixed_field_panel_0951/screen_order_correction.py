#!/usr/bin/env python3
"""Exact finite-order correction, d<=10^6, giving eventual screen constant7.

Requires euler_moment_fixedpoint.py in this directory. Its directed log interval
routine is reused; its separately proved moment bound is a literal rational here.
No floating arithmetic affects any mathematical assertion.
"""
from fractions import Fraction as F
from math import gcd
from time import perf_counter
import json
from euler_moment_fixedpoint import SCALE, log_interval

LIMIT = 1_000_000
MOMENT_UPPER = F(40387704093358937867790778769,79228162514264337593543950336)
assert MOMENT_UPPER < F(51,100)
began = perf_counter()
spf = list(range(LIMIT+1))
for p in range(2,1001):
    if spf[p] == p:
        for n in range(p*p,LIMIT+1,p):
            if spf[n] == n: spf[n] = p

allowed = bytearray(LIMIT+1)
allowed[1] = 1
phi = [0]*(LIMIT+1)
orders = [0]*(LIMIT+1)
phi[1] = orders[1] = 1
lower_correction = 0
term_count = prime_count = 0
for n in range(2,LIMIT+1):
    p = spf[n]
    m = n//p
    if p == 3 or p%4 != 3 or not allowed[m] or m%p == 0:
        continue
    if m == 1:
        value = p-1
        factors = []
        while value > 1:
            q = spf[value]
            factors.append(q)
            while value%q == 0: value //= q
        order = p-1
        for q in factors:
            while order%q == 0 and pow(3,18*(order//q),p) == 1:
                order //= q
        # Fermat plus these tests independently certify minimality of the order.
        assert pow(3,18*order,p) == 1
        assert all(order%q or pow(3,18*(order//q),p) != 1 for q in factors)
        orders[n] = order
        prime_count += 1
    else:
        orders[n] = orders[m]//gcd(orders[m],orders[p])*orders[p]
    allowed[n] = 1
    phi[n] = phi[m]*(p-1)
    _, log_upper = log_interval(n)
    # log A >39/2; log n <=log_upper/SCALE.
    first_lower = 39*SCALE*SCALE//(2*phi[n]*log_upper)
    exact_term_upper = -((-SCALE)//(phi[n]*orders[n]))
    term_lower = first_lower-exact_term_upper
    assert term_lower > 0
    lower_correction += term_lower
    term_count += 1

assert term_count == 83905 and prime_count == 39321
assert lower_correction > 6*SCALE
effective_upper = 1+F(99,5)*MOMENT_UPPER-F(lower_correction,SCALE)
assert effective_upper < F(2549,500) < F(21,4)
# The simpler displayed bound uses only I<51/100 and correction>6.
assert 1+F(99,5)*F(51,100)-6 == F(2549,500)
assert F(2549,500)*F(4,3) == F(2549,375) < 7

cases = []
for rho,delta in [(F(19,20),F(67,216)),(F(951,1000),F(1813,5832))]:
    theta = (1-delta)*rho+(F(1,2)-delta)*F(591,10000)+F(7,60000)
    gap = F(2,3)-theta
    assert gap > 0
    cases.append({'rho':str(rho),'delta':str(delta),'theta_upper':str(theta),'gap':str(gap)})
assert cases[0]['gap'] == '17/2160000'
assert cases[1]['gap'] == '211/19440000'
# Actual negative control:6 is an exponent modulo7, but it is not the order1.
assert pow(3,18*6,7) == 1 and pow(3,18*(6//2),7) == 1
assert F(1,6)-F(1,36) == F(5,36)
print(json.dumps({'d_limit':LIMIT,'eligible_d_count':term_count,
                  'eligible_prime_count':prime_count,
                  'correction_lower_numerator':lower_correction,
                  'correction_lower_denominator':SCALE,
                  'correction_strictly_greater_than':6,
                  'moment_required':'I < 51/100',
                  'effective_coefficient_upper':'2549/500',
                  'limiting_screen_coefficient_upper':'2549/375 < 7',
                  'eventual_screen_constant':7,'height_constant':60000,
                  'eventual_rank_coefficient':'1/120000',
                  'negative_order_control':'p=7: exponent6 is rejected; using it would overstate the correction by5/36',
                  'cases':cases,'seconds':perf_counter()-began},indent=2))
