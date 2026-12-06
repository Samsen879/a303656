#!/usr/bin/env python3
"""Independent, offline source-support and external-norm-height certificate.

Python 3.10+, standard library. Inputs are authenticated before interpretation.
This script does not import the principal verifier or a derived anchor file.
It closes a denominator-support family, not the original D=13 mother problem.
"""
from functools import cache
from hashlib import sha256
from json import loads, dumps
from math import gcd, isqrt, prod
from pathlib import Path
import argparse

if not __debug__:
    raise SystemExit("Assertions are required; run without -O.")

PINS = {
    'axes.json': '9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88',
    'bridge_case.json': 'a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6',
    'compact_stock.txt': '5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6',
}


def exact(n, d):
    q, r = divmod(n, d)
    assert not r
    return q


def valuation(n, p):
    assert n
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


@cache
def phi3(n):
    # Independent of the main verifier's Mobius-product implementation.
    ds = set()
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            ds.update((d, n//d))
    return exact(3**n-1, prod(phi3(d) for d in sorted(ds) if d < n))


def inputs(directory):
    raw = {name: (directory/name).read_bytes() for name in PINS}
    assert all(sha256(raw[n]).hexdigest() == h for n, h in PINS.items())
    row = loads(raw['axes.json'])[0]
    B, g = 3**92378, 3**22610
    A, S = (B-g)//2, (B+g)//2
    a = int(row['a_hex'], 16)
    b = exact(A, a)
    d = row['q']*3**row['ell']*prod(phi3(j) for j in row['J'])
    t = exact(S, d)
    L, T = b-13*a, t-13*d
    x, y = exact(3*L+2*T, 26), exact(3*T-2*L, 26)
    U = B+2*(x*x+y*y)
    assert sha256(format(U, 'x').encode()).hexdigest() == row['expected_U_hex_sha256']
    assert U % 2**32 == 1694572635 and a*b == A and d*t == S
    sigma = 26*(U-B)
    assert L*L+T*T == sigma and L < 0 < T
    lo, hi = (int(v, 16) for v in loads(raw['bridge_case.json'])['bridge'])
    assert L < lo < hi < 0 < T
    return A, S, L, T, sigma, lo, hi


def rotate(L, T, p, q):
    h = p*p+q*q
    return L*(q*q-p*p)-2*T*p*q, T*(q*q-p*p)+2*L*p*q, h


def bound(delta, basis):
    # Smallest odd integer strictly exceeding 5057*3^(2 min(delta,3124))/(4096*basis).
    n, d = 5057*3**(2*min(delta, 3124)), 4096*basis
    answer = 2*((n+d)//(2*d))+1
    assert answer % 2 and (answer-2)*d <= n < answer*d
    return answer


def main(directory):
    A, S, L, T, sigma, lo, hi = inputs(directory)
    C = exact(sigma, 676)
    u, v = exact(5*L+12*T, 338), exact(5*T-12*L, 338)
    assert u*u+v*v == C and gcd(u, v) == 1
    assert u % 2 and v % 4 == 2 and C % 8 == 5
    assert gcd(C, 13*S) == 1
    assert valuation(T, 3) == 3124 and L % 3
    D, K = 26507665, 145818665165
    prime = 5301533
    assert D == gcd(C, A) == 5*prime and K == D*5501
    assert C % K == 0 and gcd(C//D, A*S) == gcd(C//K, A*S*5501) == 1
    assert all(prime % d for d in range(2, isqrt(prime)+1))
    assert D < 3**16+1

    # Complete AS-supported O(2,Q) closure, after native h odd and h|C.
    # The det=-1 seed conjugates u+iv and restores the original 13 direction.
    Lref = exact(119*L-120*T, 169)
    Tref = exact(-120*L-119*T, 169)
    assert Lref*Lref+Tref*Tref == sigma and Lref < 0 < Tref
    assert (Tref-5*Lref) % 13 == 0 and A % 13 == 0
    assert valuation(Lref, 2) == 1 and valuation(Tref, 2) == 2
    angles = []
    for h in (1, 5, prime, D):
        for p in range(-isqrt(h), isqrt(h)+1):
            q = isqrt(h-p*p)
            if q*q == h-p*p and gcd(p, q) == 1 and not (q == 0 and p <= 0):
                angles.append((p, q, h))
    assert len(angles) == 18
    expected = {
        'rotation': [(0,1,1,'below',0,3124), (-2647,4416,D,'above',0,1)],
        'reflection': [(0,1,1,'below',0,1), (-1,2,5,'above',1,0)],
    }
    orbit = {}
    for name, l, t in [('rotation', L, T), ('reflection', Lref, Tref)]:
        integer_count, quadrant = 0, []
        for p, q, h in angles:
            P, V, _ = rotate(l, t, p, q)
            if P % h or V % h:
                continue
            integer_count += 1
            lnew, tnew = P//h, V//h
            assert lnew*lnew+tnew*tnew == sigma
            if lnew < 0 < tnew:
                assert lnew < lo or lnew > hi
                side = 'below' if lnew < lo else 'above'
                quadrant.append((p,q,h,side,valuation(lnew,3),valuation(tnew,3)))
        assert integer_count == 8 and quadrant == expected[name]
        orbit[name] = dict(complete_angles=18, integer_points=integer_count, quadrant=quadrant)

    # Literal endpoint inequalities prove the angular interval without floats.
    # Each numerator is the original receiver's exact circle rotation.
    assert 3135*L+3968*T < 5057*lo and 3135*T-3968*L > 0
    assert 745*hi < 407*L+624*T < 0 and 407*T-624*L > 0
    assert 745*4096 > 5057*169
    assert bound(26,D) == 300930895632821181
    assert bound(26,K) == 54704761976519
    expected_height = {
        D: (9879,2974,'9d46141baa721c93894f30687ef6f74d734d478d4e962c5f0db84b70736ddeff'),
        K: (9867,2970,'41f460c8c6f35e09a5d84abfbdfcae3945fe98e8bc7877b00db8ded0e42e0b60'),
    }
    height = {}
    for basis in (D,K):
        value = bound(3124,basis)
        record = value.bit_length(), len(str(value)), sha256(format(value,'x').encode()).hexdigest()
        assert record == expected_height[basis]
        assert bound(3125,basis) == bound(4732,basis) == value
        height[str(basis)] = dict(bits=record[0], digits=record[1], hex_sha256=record[2])

    # Positive identity shows that the actual bridge hypothesis is essential.
    assert L < lo and valuation(T,3) == 3124 and 1 < bound(3124,K)
    # External 5501 gives a real integer-circle point, but fails both auxiliary squares.
    P, V, h = rotate(L,T,-173798,340019)
    assert h == K and C % h == 0 and gcd(5501,A*S) == 1
    lnew, tnew = exact(P,h), exact(V,h)
    assert lo < lnew < hi < 0 < tnew and lnew*lnew+tnew*tnew == sigma
    assert (lnew*lnew+52*A) % 11 == (tnew*tnew+52*S) % 11 == 6
    # Cayley numerator/denominator support is not rotation-denominator support.
    assert A % 2 == A % 5 == 0 and gcd(29,A*S) == 1 and C % 29 == 1
    assert 2*2+5*5 == 29
    print(dumps(dict(
        pins=PINS, receiver=1694572635, source_supported_O2_orbit=orbit,
        angle_interval=['-13/24','-31/64'], external_norm_product=height,
        deep_delta='delta >= 3124',
        controls=['identity outside bridge', 'external 5501 circle: both extra squares 6 mod 11',
                  'Cayley (2,5): external matrix denominator 29'],
        scope='Necessary product bounds and support-family exclusion; no D=13 witness or full closure.'
    ), indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, default=Path(__file__).parent/'fixed_inputs')
    main(parser.parse_args().inputs)
