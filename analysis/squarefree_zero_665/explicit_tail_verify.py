#!/usr/bin/env python3
"""Rational replay of C_35801 < 1/80 and the resulting zero mass < 1/60.

Analytic inputs are Rosser--Schoenfeld (1962), (3.9) and (3.29), quoted in
EXPLICIT_TERMINAL_ZERO_BOUND.md. No floating-point comparison certifies a
bound. Decimal output is for human readability only.
"""
from fractions import Fraction as F
from decimal import Decimal, localcontext
from math import factorial, isqrt
import json

Y = 35801

def primes(n):
    sieve = bytearray(b'\1') * (n + 1)
    sieve[:2] = b'\0\0'
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p*p:n+1:p] = b'\0' * (((n-p*p)//p)+1)
    return [p for p in range(2, n+1) if sieve[p]]

def exp_lower(x, n):
    return sum((x**k / factorial(k) for k in range(n+1)), F(0))

def exp_upper(x, n):
    # The remaining terms have successive ratios at most x/(n+2).
    assert 0 <= x < n+2
    first_omitted = x**(n+1) / factorial(n+1)
    return exp_lower(x, n) + first_omitted / (1-x/F(n+2))

def decimal(x):
    with localcontext() as ctx:
        ctx.prec = 28
        return str(Decimal(x.numerator)/Decimal(x.denominator))

ps = primes(Y)
split = [p for p in ps if p >= 5 and p % 4 == 1]
r = F(1)
for p in split:
    r *= F(p, p+1)
assert r < F(211, 500)

# gamma < H_n-log(n)-1/(2(n+1)). For n=100 use a lower bound
# log(100)=4*atanh(9/11); all omitted atanh terms are positive.
harmonic_100 = sum((F(1, k) for k in range(1, 101)), F(0))
log_100_lower = 4*sum((F(9, 11)**(2*k+1)/F(2*k+1)
                       for k in range(50)), F(0))
gamma_upper = harmonic_100 - log_100_lower - F(1, 202)
assert gamma_upper < F(5773, 10000)
assert exp_upper(F(5773, 10000), 12) < F(891, 500)

assert exp_lower(F(11, 5), 12) > 9  # log(9)<11/5
assert exp_lower(F(7, 10), 8) > 2   # log(2)<7/10
assert exp_upper(F(1), 6) < F(11, 4)
assert F(11, 4)**10 < Y             # log(Y)>10
assert 189**2 < Y
assert F(10, 7)**2 > 2              # 2+sqrt(2)<24/7
assert F(Y, Y-1)**2 < F(10001, 10000)
assert F(154, 25) < F(25, 4)        # sqrt(154)/5<5/2

normalization_coefficient = F(211,500)*F(891,500)*F(201,200)/3
g = F(253,1000)
assert normalization_coefficient < g
inert = g*F(107,100)*F(10001,10000)*F(5,2)*F(24,7)/189
split_tail = g*F(11,10)*F(10001,10000)/Y
tail = inert+split_tail
assert tail == F(3879518003009,315764820000000)
assert tail < F(1,80)
assert tail*F(4,3) < F(1,60)
assert tail*F(6,5) < F(3,200)
result = {
    'cutoff': Y,
    'prime_rows': len([p for p in ps if p >= 5]),
    'split_rows': len(split),
    'r_Y': decimal(r),
    'normalization_coefficient_upper': str(normalization_coefficient),
    'inert_tail_upper': str(inert),
    'inert_tail_decimal': decimal(inert),
    'split_tail_upper': str(split_tail),
    'split_tail_decimal': decimal(split_tail),
    'C_Y_upper': str(tail),
    'C_Y_decimal': decimal(tail),
    'terminal_zero_upper_using_4_over_3': str(tail*F(4,3)),
    'terminal_zero_upper_decimal': decimal(tail*F(4,3)),
    'simple_terminal_bound': '1/60',
    'simple_terminal_bound_if_inverse_6_over_5': '3/200',
    'status': 'PASS: all numerical inequalities certified by rational arithmetic',
}
print(json.dumps(result, indent=2))
