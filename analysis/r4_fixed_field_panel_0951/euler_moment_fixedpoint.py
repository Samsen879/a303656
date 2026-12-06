#!/usr/bin/env python3
"""Exact directed-integer upper certificate for int_0^infty(F(s)-1)ds < .53.

Standard library only. No floating point arithmetic enters the certificate.
F(s)=prod_{p>=7,p=3 mod4}(1+p**(-s)/(p-1)).
All fixed-point intervals contain the indicated real value.  See
EULER_MOMENT_CERTIFICATE.md for the Euler identity, integral tails, and proof.
"""
from math import isqrt
from fractions import Fraction
from time import perf_counter
import argparse, json

SCALE = 1 << 96
LOG_TERMS, EXP_TERMS, EXP_SQUARES = 48, 28, 10
B, ZETA_N, BETA_N, SUBDIV = 1000, 128, 128, 64

def ceildiv(a, b):
    assert b > 0
    return -((-a)//b)

def mulup(a, b): return ceildiv(a*b, SCALE)
def divup(a, b): return ceildiv(a*SCALE, b)

def atanh_log(num, den):
    """ln((den+num)/(den-num)), where 0 <= num/den <= 1/3."""
    assert 0 <= 3*num <= den
    lo, hi = num*SCALE//den, ceildiv(num*SCALE, den)
    xl, xh = lo*lo//SCALE, mulup(hi, hi)
    pl, ph, sl, sh = lo, hi, 0, 0
    for j in range(LOG_TERMS):
        sl += pl//(2*j+1)
        sh += ceildiv(ph, 2*j+1)
        pl, ph = pl*xl//SCALE, mulup(ph, xh)
    # The omitted logarithm tail is <=9/[4(2L+1)3^(2L+1)] <1/SCALE.
    assert 9*SCALE < 4*(2*LOG_TERMS+1)*3**(2*LOG_TERMS+1)
    return 2*sl, 2*sh+1

LOG2 = atanh_log(1, 3)
def log_interval(n):
    k = n.bit_length()-1
    v = 1 << k
    lo, hi = atanh_log(n-v, n+v)
    return lo+k*LOG2[0], hi+k*LOG2[1]

def negative_power(n, qnum, qden, logs):
    """Directed interval for n^(-qnum/qden), all scaled by SCALE."""
    if n == 1: return SCALE, SCALE
    ll, lh = logs[n]
    divisor = qden*(1 << EXP_SQUARES)
    yl = ll*qnum//divisor
    yh = ceildiv(lh*qnum, divisor)
    assert 0 <= yl <= yh and 16*yh <= SCALE
    tl = th = sl = sh = SCALE
    for j in range(1, EXP_TERMS+1):
        tl = (tl*yl//SCALE)//j
        th = ceildiv(mulup(th, yh), j)
        sl += tl
        sh += th
    # Tail <=2*(1/16)^(T+1) <1/SCALE, without using a real exp routine.
    assert 2*SCALE < 16**(EXP_TERMS+1)
    sh += 1
    el, eh = SCALE*SCALE//sh, ceildiv(SCALE*SCALE, sl)
    for _ in range(EXP_SQUARES):
        el, eh = el*el//SCALE, mulup(eh, eh)
    assert 0 <= el <= eh <= SCALE
    return el, eh

def primes_to(n):
    flags = bytearray([1])*(n+1)
    flags[:2] = b'\0\0'
    for p in range(2, isqrt(n)+1):
        if flags[p]: flags[p*p::p] = b'\0'*((n-p*p)//p+1)
    return [p for p in range(3,n+1,4) if flags[p]]

PRIMES = primes_to(B)
BASES = sorted(set(range(1,ZETA_N+1)) |
               set(range(1,2*BETA_N,2)) | set(PRIMES) | {2,3})
LOGS = {n:log_interval(n) for n in BASES}

def euler_upper(s):
    q = s+1
    powers = {n:negative_power(n,q.numerator,q.denominator,LOGS) for n in BASES}
    zu = sum(powers[n][1] for n in range(1,ZETA_N+1))
    zu += ceildiv(ZETA_N*powers[ZETA_N][1]*s.denominator, s.numerator)
    bl = sum(powers[2*j+1][0 if j%2==0 else 1]*(1 if j%2==0 else -1)
             for j in range(BETA_N))
    assert bl > 0
    iu = SCALE
    ru = SCALE
    for p in PRIMES:
        pl, ph = powers[p]
        p2u = mulup(ph, ph)
        assert p2u < SCALE
        iu = divup(iu, SCALE-p2u)
        if p >= 7:
            xl, xh = p*pl, min(SCALE,p*ph)
            assert 0 <= xl <= xh <= SCALE
            # A valid interval bound for x*(1-x), though not the tightest one.
            yu = mulup(xh, SCALE-xl)
            ru = mulup(ru, SCALE+ceildiv(yu,p*(p-1)))
    iu = ceildiv(iu*(B+1),B)
    ru = ceildiv(ru*(4*B),4*B-1)
    rad = divup(mulup(mulup(SCALE-powers[2][0],zu),iu),bl)
    sr = isqrt(rad*SCALE)
    if sr*sr < rad*SCALE: sr += 1
    return mulup(mulup(ru,SCALE-powers[3][0]),sr)

def run(subdiv=SUBDIV, stop_band=None):
    tick = perf_counter()
    total, points = 0, 0
    bands = []
    for k in range(-20,3):
        start = Fraction(2**k) if k>=0 else Fraction(1,2**(-k))
        width = start/subdiv
        band = 0
        for j in range(subdiv):
            s = start+j*width
            up = euler_upper(s)
            assert up >= SCALE
            band += ceildiv((up-SCALE)*width.numerator,width.denominator)
            points += 1
        total += band
        bands.append([k,band])
        if stop_band is not None and k >= stop_band: break
    if stop_band is not None:
        return {'benchmark_points':points,'seconds':perf_counter()-tick}
    total += ceildiv(3*SCALE,512)+ceildiv(SCALE,7**7)
    bound = Fraction(total,SCALE)
    assert bound < Fraction(53,100)
    assert bound < Fraction(52,100)
    assert bound < Fraction(51,100)
    return {'claim':'integral_0_infinity(F(s)-1)ds < 51/100 < 13/25',
            'scale':SCALE,'B':B,'zeta_terms':ZETA_N,'beta_terms':BETA_N,
            'subdivisions_per_dyadic_band':subdiv,'evaluation_points':points,
            'log_terms':LOG_TERMS,'exp_terms':EXP_TERMS,'exp_squares':EXP_SQUARES,
            'upper_numerator':bound.numerator,'upper_denominator':bound.denominator,
            'upper_decimal_truncated':str(bound.numerator*10**24//bound.denominator//10**24)+'.'+str(bound.numerator*10**24//bound.denominator%10**24).zfill(24),
            'near_zero_upper':'3/512','far_tail_upper':'1/823543',
            'band_scaled_uppers':bands,'seconds':perf_counter()-tick}

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--benchmark',action='store_true')
    args = ap.parse_args()
    result = run(stop_band=-20 if args.benchmark else None)
    print(json.dumps(result,indent=2))
