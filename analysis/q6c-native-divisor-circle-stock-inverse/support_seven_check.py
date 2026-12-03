#!/usr/bin/env python3
"""Independent complete native-filtered O2 support-family certificate.

python support_seven_check.py --inputs fixed_inputs --receipt support_seven.json
Standard library only. No previous verifier or exploration receipt is imported.
The implementation removes the source Gaussian factors once, then rebuilds
all assignments from an integer core, rather than successively rotating it.
"""
from argparse import ArgumentParser
from ast import literal_eval
from functools import lru_cache
from hashlib import sha256
from itertools import product
from json import loads, dumps
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter

if not __debug__:
    raise SystemExit('Assertions are required; python -O is not a verifier run.')

PINS = {
    'compact_stock.txt': '5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6',
    'axes.json': '9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88',
    'bridge_case.json': 'a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6',
}
M = 22610
G, B = 3**M, 3**92378
A, S = (B-G)//2, (B+G)//2


def exact(a, b):
    q, r = divmod(a, b)
    assert not r
    return q


def hx(n):
    return sha256(format(n, 'x').encode()).hexdigest()


def valuation(n, p):
    assert n
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


@lru_cache(None)
def cyclo(n):
    ds = set()
    for d in range(1, isqrt(n)+1):
        if n % d == 0:
            ds.update((d, n//d))
    return exact(3**n-1, prod(cyclo(d) for d in ds if d != n))


def mul(z, w):
    return z[0]*w[0]-z[1]*w[1], z[0]*w[1]+z[1]*w[0]


def conj(z):
    return z[0], -z[1]


def norm(z):
    return z[0]*z[0]+z[1]*z[1]


def gaussian_product(values):
    z = (1, 0)
    for w in values:
        z = mul(z, w)
    return z


def gaussian_div(z, w):
    n = norm(w)
    real, imag = mul(z, conj(w))
    return exact(real, n), exact(imag, n)


def small_prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def local_square(n, p):
    v = valuation(n, p)
    unit = n//p**v
    return v % 2 == 0 and (unit % 8 == 1 if p == 2
                           else pow(unit % p, (p-1)//2, p) == 1)


def main(inputs):
    start = perf_counter()
    raw = {}
    for name, pin in PINS.items():
        raw[name] = (inputs/name).read_bytes()
        assert sha256(raw[name]).hexdigest() == pin
    f = [int(z, 16)**e for z, e in literal_eval(raw['compact_stock.txt'].decode())]
    H = f[34]*f[36]
    assert prod(f) == S//G and gcd(H, S//H) == gcd(f[34], f[36]) == 1
    assert f[34] == cyclo(15504) and 5302369*f[36] == cyclo(139536)
    row = loads(raw['axes.json'])[0]
    a = int(row['a_hex'], 16)
    b = exact(A, a)
    d = row['q']*3**row['ell']*prod(cyclo(n) for n in row['J'])
    t = exact(S, d)
    Ls, Ts = b-13*a, t-13*d
    x, y = exact(3*Ls+2*Ts, 26), exact(3*Ts-2*Ls, 26)
    U = B+2*(x*x+y*y)
    assert hx(U) == row['expected_U_hex_sha256']
    assert U % 2**32 == 1694572635
    sigma = Ls*Ls+Ts*Ts
    assert sigma == 26*(U-B)
    assert (b+13*a)**2-Ls*Ls == 52*A and (t+13*d)**2-Ts*Ts == 52*S
    assert Ls < 0 < Ts and gcd(Ts*Ts, S) == gcd(d, t)**2
    C = exact(sigma, 676)
    beta = exact(5*Ls+12*Ts, 338), exact(5*Ts-12*Ls, 338)
    assert norm(beta) == C and gcd(*beta) == 1
    assert C % 8 == 5 and beta[0] % 2 == 1 and beta[1] % 4 == 2
    assert gcd(C, 13*S) == 1
    L0, L1 = (int(z, 16) for z in loads(raw['bridge_case.json'])['bridge'])
    V0sq, V1sq = sigma-L0*L0+52*S, sigma-L1*L1+52*S
    V0 = isqrt(V0sq)+(isqrt(V0sq)**2 != V0sq)
    V1 = isqrt(V1sq)
    assert Ls < L0 <= L1 < 0 and 2*V1 < H*H

    # The supplied small two-square values are checked literally; orientations
    # are resolved by division in the actual canonical Gaussian source.
    triples = [(5, 1, 2), (53, 2, 7), (1697, 4, 41), (4289, 8, 65),
               (5501, 5, 74), (87613, 42, 293), (5301533, 1237, 1942)]
    primes, pi = [], []
    for p, re, im in triples:
        assert small_prime(p) and re*re+im*im == p and valuation(C, p) == 1
        numerator = mul(beta, (re, -im))
        if numerator[0] % p or numerator[1] % p:
            im = -im
        gaussian_div(beta, (re, im))
        primes.append(p)
        pi.append((re, im))
    D = prod(primes)
    assert C % D == 0 and gcd(C//D, A*S*D) == 1
    remaining = C//D
    original_block = gaussian_product(pi)
    assert norm(original_block) == D
    core = gaussian_div(beta, original_block)
    assert norm(core) == C//D and mul(core, original_block) == beta

    seen, hits = set(), []
    receipt_hasher = sha256()
    for bits in product((0, 1), repeat=len(primes)):
        chosen = gaussian_product(conj(z) if bit else z for bit, z in zip(bits, pi))
        candidate = mul(core, chosen)
        assert norm(candidate) == C
        nr, ni = mul(chosen, conj(original_block))
        common = gcd(gcd(abs(nr), abs(ni)), D)
        cr, ci, den = nr//common, ni//common, D//common
        assert cr*cr+ci*ci == den*den and gcd(gcd(abs(cr), abs(ci)), den) == 1
        assert den == prod(p for bit, p in zip(bits, primes) if bit)
        assert mul(beta, (cr, ci)) == (den*candidate[0], den*candidate[1])
        for reflect in (False, True):
            uu, vv = conj(candidate) if reflect else candidate
            assert uu % 2 == 1 and vv % 4 == 2
            for sign in (-1, 1):
                L, T = sign*(10*uu-24*vv), sign*(24*uu+10*vv)
                assert L*L+T*T == sigma
                assert (valuation(L, 2), valuation(T, 2)) == (1, 2)
                assert L % 13 and T % 13
                assert (5*L+12*T) % 338 == (5*T-12*L) % 338 == 0
                assert (L, T) not in seen
                seen.add((L, T))
                # Give the exact reduced rational matrix on the ORIGINAL L,T.
                if reflect:
                    mat = [-119*cr+120*ci, 119*ci+120*cr,
                           120*cr+119*ci, -120*ci+119*cr]
                    md = 169*den
                else:
                    mat, md = [cr, -ci, ci, cr], den
                common_matrix = gcd(md, gcd(gcd(abs(mat[0]), abs(mat[1])),
                                            gcd(abs(mat[2]), abs(mat[3]))))
                mat = [sign*z//common_matrix for z in mat]
                md //= common_matrix
                assert mat[0]*Ls+mat[1]*Ts == md*L
                assert mat[2]*Ls+mat[3]*Ts == md*T
                assert mat[0]**2+mat[1]**2 == mat[2]**2+mat[3]**2 == md*md
                assert mat[0]*mat[2]+mat[1]*mat[3] == 0
                inside = L0 <= L <= L1 and T > 0
                receipt_hasher.update((hx(L)+','+hx(T)+','+str(int(inside))+'\n').encode())
                if not inside:
                    continue
                rad_a, rad_s = L*L+52*A, T*T+52*S
                obstruction = []
                for name, z in [('A', rad_a), ('S', rad_s)]:
                    for prime in (11, 23):
                        if pow(z % prime, (prime-1)//2, prime) == prime-1:
                            obstruction.append(dict(square=name, modulus=prime, residue=z % prime))
                assert obstruction
                assert all(local_square(z, p) for z in (rad_a, rad_s) for p in (2, 3, 13))
                # Actual reduced denominators from the source and conjugate source.
                un, vn = exact(5*L+12*T, 338), exact(5*T-12*L, 338)
                dot, cross = un*beta[0]+vn*beta[1], vn*beta[0]-un*beta[1]
                dot2, cross2 = un*beta[0]-vn*beta[1], vn*beta[0]+un*beta[1]
                hh = exact(C, gcd(C, gcd(dot, cross)))
                hh2 = exact(C, gcd(C, gcd(dot2, cross2)))
                assert hh*hh2 == C
                assert gcd(hh, hh2) == gcd(un, vn) == gcd(L, T)//2 == 1
                ext, ext2 = gcd(hh, remaining), gcd(hh2, remaining)
                assert ext*ext2 == remaining
                assert (ext, ext2) == ((remaining, 1) if reflect else (1, remaining))
                stock = []
                for idx in (34, 36):
                    J, K = f[idx], H//f[idx]
                    assert gcd(T, H) == 1
                    jj, kk = J*J, K*K
                    left = (T+26*S*pow(T, -1, jj)) % jj
                    right = (-T-26*S*pow(T, -1, kk)) % kk
                    root = left+jj*((right-left)*pow(jj, -1, kk) % kk)
                    assert (root*root-T*T-52*S) % (H*H) == 0
                    assert root > V1 and (root*root-T*T-52*S) % 3**246 != 0
                    stock.append(dict(J=idx, root_hex_sha256=hx(root),
                                      in_original_V_interval=V0 <= root <= V1,
                                      above_original_upper_endpoint=True,
                                      root_minus_upper_hex_sha256=hx(root-V1),
                                      norm_mod_3_246=(root*root-T*T-52*S) % 3**246 == 0))
                hits.append(dict(selected=[p for bit, p in zip(bits, primes) if bit],
                                 canonical_conjugation=reflect, sign=sign,
                                 matrix_numerators=mat, matrix_denominator=md,
                                 rotation_real=cr, rotation_imag=ci, rotation_denominator=den,
                                 L_hex_sha256=hx(L), T_hex_sha256=hx(T),
                                 L_minus_lower_hex_sha256=hx(L-L0),
                                 upper_minus_L_hex_sha256=hx(L1-L),
                                 v3_L=valuation(L, 3), v3_T=valuation(T, 3),
                                 source_denominator_hex_sha256=hx(hh),
                                 conjugate_source_denominator_hex_sha256=hx(hh2),
                                 denominator_product_equals_C=True,
                                 external_denominator_sides=['R', '1'] if reflect else ['1', 'R'],
                                 small_denominator=hh2 if reflect else hh,
                                 local_squares_at_2_3_13=True,
                                 A_integer_square=isqrt(rad_a)**2 == rad_a,
                                 S_integer_square=isqrt(rad_s)**2 == rad_s,
                                 A_sqrt_floor_hex_sha256=hx(isqrt(rad_a)),
                                 S_sqrt_floor_hex_sha256=hx(isqrt(rad_s)),
                                 original_square_obstructions=obstruction,
                                 stock_roots=stock))
    assert len(seen) == 512 and len(hits) == 4
    assert all(not row['A_integer_square'] or not row['S_integer_square'] for row in hits)
    # A repeated-prime algebra control: primitive source, nonprimitive target.
    # It is not a frozen D13 witness. The denominator factors need not be coprime.
    cx, source, target = 125, (11, 2), (5, 10)
    aa = target[0]*source[0]+target[1]*source[1]
    bb = target[1]*source[0]-target[0]*source[1]
    aa2 = target[0]*source[0]-target[1]*source[1]
    bb2 = target[1]*source[0]+target[0]*source[1]
    htest, htest2 = cx//gcd(cx, gcd(aa, bb)), cx//gcd(cx, gcd(aa2, bb2))
    assert (htest, htest2) == (5, 25) and htest*htest2 == cx
    assert gcd(htest, htest2) == gcd(*target) == 5
    return dict(receiver_tag=U % 2**32, receiver_hex_sha256=hx(U),
                C_hex_sha256=hx(C), support_primes=primes,
                source_Gaussian_factors=pi, support_divisor=D,
                remainder_coprime_to_A_S_support=True,
                remaining_C_cofactor_bits=remaining.bit_length(),
                remaining_C_cofactor_hex_sha256=hx(remaining),
                complete_native_filtered_representatives=len(seen),
                exact_orbit_receipt_sha256=receipt_hasher.hexdigest(),
                in_original_physical_window=len(hits), full_original_axis=0,
                physical_points=hits,
                algebra_only_repeated_prime_control=dict(C=125, source=source, target=target,
                                                        denominators=[htest, htest2], common_factor=5),
                source_coverage='OPEN', new_D13_witness='NONE',
                elapsed_seconds=round(perf_counter()-start, 6))


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, default=Path(__file__).with_name('fixed_inputs'))
    parser.add_argument('--receipt', type=Path)
    args = parser.parse_args()
    result = main(args.inputs)
    output = dumps(result, indent=2, sort_keys=True)+'\n'
    if args.receipt:
        args.receipt.write_text(output)
    print(output, end='')
