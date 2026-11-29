#!/usr/bin/env python3
"""Independent integer-rounding replay of the actual finite c_p sum.

Uses a boolean prime sieve, trial division for p-1, orders of the primitive
bases 3 and 5 followed by gcd reduction, and fixed-denominator ceilings.
These differ from the primary check's SPF table, direct 9/5^18 orders and
Decimal ROUND_CEILING. Analytic tail theorem: EXPLICIT_TERMINAL_ZERO_BOUND.md.
"""
import argparse
from fractions import Fraction as F
from math import gcd, isqrt
from decimal import Decimal, localcontext
from pathlib import Path
import json
import time

ap = argparse.ArgumentParser()
ap.add_argument('--limit', type=int, default=1_000_000)
args = ap.parse_args()
Y, T, Q = 35801, args.limit, 10**60
assert T >= Y
start = time.monotonic()
sieve = bytearray(b'\1')*(T+1)
sieve[:2] = b'\0\0'
for p in range(2, isqrt(T)+1):
    if sieve[p]:
        sieve[p*p:T+1:p] = b'\0'*((T-p*p)//p+1)
ps = [p for p in range(2, T+1) if sieve[p]]

def factor(n):
    answer = []
    for q in ps:
        if q*q > n:
            break
        if n % q == 0:
            answer.append(q)
            while n % q == 0:
                n //= q
    if n > 1:
        answer.append(n)
    return answer

def unit_order(base, p, square):
    d = p-1
    fs = factor(d)
    for q in fs:
        while d % q == 0 and pow(base, d//q, p) == 1:
            d //= q
    if square and pow(base, d, p*p) != 1:
        d *= p
    modulus = p*p if square else p
    assert pow(base, d, modulus) == 1
    assert all(pow(base, d//q, modulus) != 1
               for q in fs+[p] if d % q == 0)
    return d

def ceildiv(n, d):
    return (n+d-1)//d

def decimal(x):
    with localcontext() as ctx:
        ctx.prec = 40
        return str(Decimal(x.numerator)/Decimal(x.denominator))

# Each integer represents an upper enclosure with denominator Q.
delta_up, ratio_up, cost_up, cost_9_up = Q, Q, 0, 0
counts = [0, 0]
for p in ps:
    if p < 5:
        continue
    square = p % 4 == 1
    m = p*p if square else p
    if p > Y:
        d3 = unit_order(3, p, square)
        d5 = unit_order(5, p, square)
        d9, d5_18 = d3//gcd(d3, 2), d5//gcd(d5, 18)
        h = max(d9, d5_18)
        assert pow(9, d9, m) == 1
        assert pow(5**18, d5_18, m) == 1
        if not square:
            assert d9 % 2 == 1
        cost_up += ceildiv(delta_up*m, (m-1)**2*h)
        cost_9_up += ceildiv(delta_up*m, (m-1)**2*d9)
        counts[int(square)] += 1
    delta_up = ceildiv(delta_up*m, m-1)
    if square:
        ratio_up = ceildiv(ratio_up*p, p+1)

g = F(3*ratio_up, 5*Q)
tail = (g*F(107,100)*F(10001,10000)*F(5,2)*F(24,7)/isqrt(T)
        + g*F(11,10)*F(10001,10000)/T)
finite = F(cost_up, Q)
total = finite+tail
result = {
    'start': Y, 'end': T,
    'rows': sum(counts), 'inert_rows': counts[0], 'split_rows': counts[1],
    'integer_rounding_denominator': str(Q),
    'finite_cost_upper_integer': str(cost_up),
    'finite_cost_upper': decimal(finite),
    'finite_9_only_upper': decimal(F(cost_9_up,Q)),
    'r_T_upper': decimal(F(ratio_up,Q)),
    'r_T_upper_integer': str(ratio_up),
    'analytic_tail_upper_fraction': str(tail),
    'analytic_tail_upper': decimal(tail),
    'C_35801_upper_fraction': str(total),
    'C_35801_upper': decimal(total),
    'zero_upper_with_inverse_4_over_3': decimal(total*F(4,3)),
    'zero_upper_with_inverse_6_over_5': decimal(total*F(6,5)),
    'seconds': time.monotonic()-start,
    'status': 'PASS: exact minimal orders and integer upward enclosures',
}
Path(__file__).with_name(f'explicit_native_tail_independent_{T}.json').write_text(
    json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
