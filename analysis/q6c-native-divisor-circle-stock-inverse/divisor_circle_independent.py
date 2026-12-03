#!/usr/bin/env python3
"""Independent Gaussian-divisor parametrization audit; standard library only.

The complete theorem is algebraic. Small norms and four literal frozen
circles below are independent implementation/degeneracy controls, not a
search of the unrestricted original source problem.
"""
from argparse import ArgumentParser
from ast import literal_eval
from functools import lru_cache
from hashlib import sha256
from json import loads, dumps
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter

if not __debug__:
    raise SystemExit('Run without -O.')

PINS = {
    'compact_stock.txt': '5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6',
    'axes.json': '9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88',
    'bridge_case.json': 'a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6',
}


def hx(n):
    return sha256(format(n, 'x').encode()).hexdigest()


def exact(n, d):
    q, r = divmod(n, d)
    assert not r
    return q


def divisors(n):
    a = [d for d in range(1, isqrt(n)+1) if n % d == 0]
    return sorted(set(a+[n//d for d in a]))


@lru_cache(None)
def phi(n):
    return exact(3**n-1, prod(phi(d) for d in divisors(n) if d < n))


def mul(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def conj(z):
    return z[0], -z[1]


def norm(z):
    return z[0]*z[0]+z[1]*z[1]


def gexact(z, w):
    a, b = mul(z, conj(w))
    return exact(a, norm(w)), exact(b, norm(w))


def ggcd(z, w):
    # Arbitrary unit output, intentionally NOT normalized to a quadrant.
    while w != (0, 0):
        n = norm(w)
        a, b = mul(z, conj(w))
        q = ((2*a+n)//(2*n), (2*b+n)//(2*n))
        x, y = mul(q, w)
        z, w = w, (z[0]-x, z[1]-y)
        assert norm(w) < norm(z)
    return z


def target(seed, h):
    C = norm(seed)
    assert C > 0 and C % 2 and gcd(*seed) == 1 and C % h == 0
    gamma = ggcd(seed, (h, 0))
    assert norm(gamma) == h
    beta = mul(gexact(seed, gamma), conj(gamma))
    assert norm(beta) == C and beta[0] % 2 == 1 and beta[1] % 2 == 0
    a, b = mul(beta, conj(seed))
    a1, b1 = mul(beta, seed)
    reduced = C//gcd(C, gcd(a, b))
    other = C//gcd(C, gcd(a1, b1))
    assert reduced == h and reduced*other == C
    assert gcd(reduced, other) == gcd(*beta)
    for unit in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        alternate = mul(gamma, unit)
        z = mul(gexact(seed, alternate), conj(alternate))
        assert z in (beta, (-beta[0], -beta[1]))
    return beta


def small_complete_controls():
    # Every odd norm <=50000 admitting a primitive seed with odd real part.
    seeds = {}
    for u in range(1, 225, 2):
        for v in range(0, 225, 2):
            C = u*u+v*v
            if C <= 50000 and gcd(u, v) == 1:
                seeds.setdefault(C, (u, v))
    count = nonprimitive = 0
    for C, seed in seeds.items():
        found = set()
        ds = divisors(C)
        for h in ds:
            z = target(seed, h)
            found.update((z, (-z[0], -z[1])))
        direct = set()
        for u in range(-isqrt(C), isqrt(C)+1):
            if u % 2 == 0:
                continue
            v = isqrt(C-u*u)
            if u*u+v*v == C and v % 2 == 0:
                direct.update(((u, v), (u, -v)))
        assert found == direct and len(found) == 2*len(ds)
        count += len(direct)
        nonprimitive += sum(gcd(*z) > 1 for z in direct)
    assert (len(seeds), count, nonprimitive) == (4959, 33634, 1792)
    return dict(norms=len(seeds), targets=count, nonprimitive=nonprimitive)


def verify(directory):
    began = perf_counter()
    data = {}
    for name, pin in PINS.items():
        raw = (directory/name).read_bytes()
        assert sha256(raw).hexdigest() == pin
        data[name] = raw
    m = 22610
    B, g = 3**92378, 3**m
    A, S = (B-g)//2, (B+g)//2
    f = [int(s, 16)**e for s, e in literal_eval(data['compact_stock.txt'].decode())]
    assert prod(f) == S//g
    H = f[34]*f[36]
    assert f[34] == phi(15504) and 5302369*f[36] == phi(139536)
    row = loads(data['axes.json'])[0]
    a = int(row['a_hex'], 16)
    b = exact(A, a)
    d = row['q']*3**row['ell']*prod(phi(j) for j in row['J'])
    t = exact(S, d)
    L, T = b-13*a, t-13*d
    x, y = exact(3*L+2*T, 26), exact(3*T-2*L, 26)
    U = B+2*(x*x+y*y)
    assert hx(U) == row['expected_U_hex_sha256'] and U % 2**32 == 1694572635
    sigma = 26*(U-B)
    seed = exact(5*L+12*T, 338), exact(5*T-12*L, 338)
    C = norm(seed)
    assert 676*C == sigma == L*L+T*T
    assert gcd(*seed) == 1 and C % 8 == 5 and gcd(C, 13*S) == gcd(C, H) == 1
    L0, L1 = (int(z, 16) for z in loads(data['bridge_case.json'])['bridge'])
    cases = [
        (exact(C, 19915924321),
         (879720295799, -3248790955440, -3248790955440, -879720295799, 3365791210249)),
        (exact(C, 494765441),
         (23444166921, -80261443960, -80261443960, -23444166921, 83615359529)),
        (145818665165,
         (85407175557, 118189244324, -118189244324, 85407175557, 145818665165)),
        (54794594339912810905,
         (30299824852717046137, 45654881258965896984,
          -45654881258965896984, 30299824852717046137, 54794594339912810905)),
    ]
    controls = []
    for h, (a, b, c, d, denominator) in cases:
        u, v = target(seed, h)
        lc, tc = 10*u-24*v, 24*u+10*v
        assert tc != 0
        if tc < 0:
            lc, tc = -lc, -tc
        assert (lc, tc) == (exact(a*L+b*T, denominator), exact(c*L+d*T, denominator))
        assert L0 <= lc <= L1 < 0 < tc and lc*lc+tc*tc == sigma
        assert any(all(pow(z % p, (p-1)//2, p) == p-1
                       for z in (lc*lc+52*A, tc*tc+52*S)) for p in (11, 23))
        controls.append(dict(h_bits=h.bit_length(), h_sha256=hx(h),
                             L_sha256=hx(lc), T_sha256=hx(tc),
                             original_axis=False))
    return dict(receiver_sha256=hx(U), C_sha256=hx(C),
                small_complete_controls=small_complete_controls(),
                literal_circle_controls=controls,
                claim='divisor parametrization audited; SourceCoverage remains OPEN',
                elapsed_seconds=round(perf_counter()-began, 6))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, default=Path(__file__).with_name('fixed_inputs'))
    parser.add_argument('--receipt', type=Path)
    args = parser.parse_args()
    result = dumps(verify(args.inputs), indent=2)
    if args.receipt:
        args.receipt.write_text(result+'\n')
    print(result)
