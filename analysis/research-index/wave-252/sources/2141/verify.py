"""Literal C, two height barriers, and donor obstructions; standard library only.

The all-parameter conclusions require the accompanying proofs. This program
checks their finite integer inputs, not a finite window advertised as infinity.
"""
from math import gcd, isqrt
from hashlib import sha256

M0 = 441 * 39929
M1 = M0 // 9
A0, B0 = 3**270, 5**135
E = 3**113 - 7986363
K = B0*B0 - 5**200
D = K - E
C, rem = divmod(A0*A0 + D, M0)
assert rem == 0 and C.bit_length() == 832
assert sha256(str(C).encode()).hexdigest() == (
    '1d7133d0279c32a30104a1fa3bc341bd1ac849c382fde9819570c0aa9845d7d2')
assert C % 16 == 1 and C % 3 == 2 and gcd(C, M0) == 1
assert pow(2, C-1, C) != 1  # compositeness only, not a two-square decision

q = 25000
b = 8*5**140 - 4*5**70 - 1
delta = 8*5**70 + 1
R2 = q*q*E + delta
assert b*b - q*q*K == delta
assert gcd(b, q) == 1
assert 2*b*q - 1 > q*q*delta
assert 2*b > q*q*R2 and delta < E*(2*q + 1)
assert gcd(q*A0, b) == 3 and R2 % 9 == 0
a, bb, r = q*A0//3, b//3, R2//9
N, n = M1*C, q*q*M1*C
assert a*a + bb*bb - r == n
assert gcd(a, bb) == gcd(C, M1*r) == gcd(n, r) == 1
assert r.bit_length() == 206 and r % 9 == 3
assert M1 == 1211**2 + 700**2

# First older-sized residual: certify the obstructing prime without PRP tests.
R1 = 5**130 + 4*E
p = 22106431
assert all(p % d for d in range(2, isqrt(p)+1))
assert R1 % p == 0 and (R1//p) % p != 0 and C % p != 0
assert pow(C, (p-1)//2, p) == p-1
assert (2*A0)**2 + (2*B0-5**65)**2 - R1 == 4*M0*C

# Exact continued-fraction prefix. No floating point is used.
s = isqrt(D)
assert s*s < D < (s+1)**2 and D > (2*R2)**2
mu, den, part = 0, 1, s
pm2, pm1, qm2, qm1 = 0, 1, 1, 0
convergents = []
for _ in range(5):
    lo, hi = part*den-mu, (part+1)*den-mu
    assert (lo < 0 or lo*lo < D) and hi > 0 and D < hi*hi
    pp, qq = part*pm1+pm2, part*qm1+qm2
    convergents.append((pp, qq, pp*pp-D*qq*qq))
    pm2, pm1, qm2, qm1 = pm1, pp, qm1, qq
    mu = den*part-mu
    assert (D-mu*mu) % den == 0
    den = (D-mu*mu)//den
    part = (s+mu)//den
Qstar = 2235315291259754488127215337325862499
assert [v[1] for v in convergents] == [1, 2, 12499, q, Qstar]
assert all(abs(v[2]) > R2 for v in convergents[:3])
assert convergents[3] == (b, q, R2)

# Independent two-coordinate Taylor family: all orders in the proof.
assert 3**313 > 441*r
assert delta > q*q*(7986363+1)
assert 5**10 + 3**314 < 3**313 * 5**10  # 3^-313 + 3/5^10 < 1

print('C_SHA256:', sha256(str(C).encode()).hexdigest())
print('C_BITS:', C.bit_length(), 'N_BITS:', N.bit_length(), 'n_BITS:', n.bit_length())
print('MINIMUM_NORMALIZED_RESIDUAL:', r)
print('ALL_HEIGHT_UPPER_K_APPROXIMATION: finite inputs verified')
print('ALL_NUMERATOR_CF_BARRIER_QSTAR:', Qstar)
print('DONOR_STOP_PRIMES: R1 -> 22106431; r -> 3; neither divides C')
print('ORIGINAL_C_TWO_SQUARE_STATUS: UNKNOWN')
