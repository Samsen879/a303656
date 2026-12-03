#!/usr/bin/env python3
"""Independent exact stock-crossing and endpoint checks; no candidate scan.

Usage: python source_crossing_check.py --inputs fixed_inputs
Only Python's standard library is needed. The three inputs are immutable
project data; no prior verifier code is imported.
"""
from ast import literal_eval
from argparse import ArgumentParser
from functools import lru_cache
from hashlib import sha256
from itertools import product
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path

if not __debug__:
    raise SystemExit('Assertions are required: do not run this certificate with python -O.')

M = 22610
G, B = 3**M, 3**92378
A, S = (B-G)//2, (B+G)//2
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


def val(n, p):
    assert n
    v = 0
    while n % p == 0:
        v += 1
        n //= p
    return v


def divisors(n):
    small = [d for d in range(1, isqrt(n)+1) if n % d == 0]
    return sorted(set(small + [n//d for d in small]))


@lru_cache(None)
def cyclo(n):
    """Recursion from x^n-1=product Phi_d(x); distinct from old Mobius code."""
    return exact(3**n-1, prod(cyclo(d) for d in divisors(n) if d < n))


def rebuild(row, H, N):
    a = int(row['a_hex'], 16)
    d = row['q'] * 3**row['ell'] * prod(cyclo(i) for i in row['J'])
    b, t = exact(A, a), exact(S, d)
    L, T, W = b-13*a, t-13*d, b+13*a
    assert L < 0 < T and W > 0
    x, y = exact(3*L+2*T, 26), exact(3*T-2*L, 26)
    U = B+2*(x*x+y*y)
    assert hx(U) == row['expected_U_hex_sha256']
    sigma = 26*(U-B)
    assert L*L+T*T == sigma and W*W-L*L == 52*A
    assert gcd(T*T, S) == gcd(d, t)**2
    assert gcd(T*T, H) == gcd(gcd(d, t), H)**2
    assert val(a, 13) == 1 and val(b, 13) == 0
    assert (t-5*b) % 13 == (a-104*d) % 169 == 0
    # The opposite trace sign preserves square radicands, but loses
    # this fixed Gaussian orientation; it is not a valid replacement.
    assert (3*L-2*T) % 26 != 0 and (-3*T-2*L) % 26 != 0
    tau, J = val(t, 3), gcd(d, H)
    e = exact(d, 3**(M-tau)*J)
    k = exact(t, 3**tau*exact(H, J))
    assert e*k == N
    return dict(a=a, b=b, d=d, t=t, L=L, T=T, W=W, U=U,
                sigma=sigma, tau=tau, J=J, e=e, k=k)


def endpoint(L, sigma):
    """Floor/ceiling of the positive t-root, checked via a quartic sign."""
    R = sigma-L*L
    assert L < 0 and R > 0
    n = (isqrt(R)+isqrt(R+52*S))//2
    def side(t):
        if t*t < 13*S:
            return -1
        z = t**4-(R+26*S)*t*t+169*S*S
        return (z > 0)-(z < 0)
    while side(n) > 0:
        n -= 1
    while side(n+1) <= 0:
        n += 1
    assert side(n) <= 0 < side(n+1)
    return n, n+(side(n) != 0)


def transfer_check(src, J, tau, e, k, H, N):
    """Unique reduced factor-transfer coordinates, including negative c."""
    assert e*k == N
    h = gcd(e, src['k'])
    u, v = exact(e, h), exact(src['k'], h)
    assert gcd(u, v) == 1 and src['e'] % u == src['k'] % v == 0
    assert exact(src['k']*u, v) == e and exact(src['e']*v, u) == k
    d, t = 3**(M-tau)*J*e, 3**tau*exact(H, J)*k
    assert d*t == S and gcd(d, H) == J and val(t, 3) == tau
    c = src['tau']+tau-M
    num3, den3 = 3**max(c, 0), 3**max(-c, 0)
    assert den3*src['t']*t*src['J']*J*u == num3*S*H*v
    # Complementary blocks cancel H exactly.
    if src['J']*J == H:
        assert den3*src['t']*t*u == num3*S*v
    return d, t, (u, v, c)


def crt_trace(T, J, H):
    K = exact(H, J)
    assert gcd(J, K) == gcd(T, H) == 1
    j2, k2 = J*J, K*K
    rj = (T+26*S*pow(T, -1, j2)) % j2
    rk = (-T-26*S*pow(T, -1, k2)) % k2
    r = rj+j2*((rk-rj)*pow(j2, -1, k2) % k2)
    assert 0 <= r < H*H and (r*r-T*T-52*S) % (H*H) == 0
    return r


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('input_dir', type=Path, nargs='?')
    parser.add_argument('--inputs', type=Path)
    args = parser.parse_args()
    if args.inputs is not None and args.input_dir is not None:
        parser.error('Use --inputs or the positional input directory, not both.')
    root = args.inputs or args.input_dir or Path(__file__).with_name('fixed_inputs')
    raw = {}
    for name, wanted in PINS.items():
        raw[name] = (root/name).read_bytes()
        assert sha256(raw[name]).hexdigest() == wanted, name
    f = [int(x, 16)**n for x, n in literal_eval(raw['compact_stock.txt'].decode())]
    H = f[34]*f[36]
    N = exact(S, G*H)
    assert prod(f) == S//G and gcd(H, N) == gcd(f[34], f[36]) == 1
    assert f[34] == cyclo(15504)
    assert 5302369*f[36] == cyclo(139536)
    assert (f[34] % 13, f[36] % 13) == (1, 2)
    assert val(A, 13) == 1 and A//13 % 13 == 4 and S % 13 == 9
    axes = [rebuild(row, H, N) for row in loads(raw['axes.json'])[:2]]
    assert [(r['U'] % 2**32, r['tau'], val(r['a'], 3)) for r in axes] == [
        (1694572635, 3124, 0), (337744603, 1431, 22610)]
    assert all(r['J'] == f[34] for r in axes)
    src = axes[0]
    sigma = src['sigma']
    assert gcd(sigma, A) == 1378398580
    assert gcd(sigma, S) == gcd(sigma, H) == 1
    L0, L1 = (int(s, 16) for s in loads(raw['bridge_case.json'])['bridge'])
    t0, t1 = endpoint(L0, sigma)[1], endpoint(L1, sigma)[0]
    assert t0 <= t1 and src['L'] < L0 and src['t'] < t0
    # All-factor, all-integer-shift exclusion, not a scan over tau.
    assert 27*S < t0*t0 <= t1*t1 < 81*S
    # The actual positive anchor is outside the narrow bridge. Its own
    # source-to-window transfer is therefore checked separately.
    assert 9*S < src['t']*t0 <= src['t']*t1 < 27*S
    width = L0*L0-L1*L1
    V0sq, V1sq = sigma-L0*L0+52*S, sigma-L1*L1+52*S
    V0 = isqrt(V0sq)+(isqrt(V0sq)**2 < V0sq)
    V1 = isqrt(V1sq)
    assert H*H*3**245 <= width < H*H*3**246
    assert 2*V1 < H*H
    # Positive transfer control: identity reconstructs the literal anchor.
    d, t, _ = transfer_check(src, src['J'], src['tau'], src['e'], src['k'], H, N)
    assert (d, t) == (src['d'], src['t'])
    print('input pins, two native square anchors, and 13-adic orientation: PASS')
    print('gcd(sigma,A),gcd(sigma,S),gcd(sigma,H):', 1378398580, 1, 1)
    print('t endpoints SHA256:', hx(t0), hx(t1))
    print('L endpoints SHA256:', hx(L0), hx(L1))
    print('same-window crossing gap: 27*S < t0^2 <= t1^2 < 81*S')
    print('native-anchor crossing gap: 9*S < t_anchor*t0 <= t_anchor*t1 < 27*S')
    print('independent CRT error audit: H^2*3^245 <= width < H^2*3^246; 2*V1 < H^2')
    controls = [(34, 4717, exact(N, f[15]), f[15], 31, (11, 29)),
                (36, 17909, f[18], exact(N, f[18]), 37, (8, 8))]
    for idx, tau, e, k, p, residues in controls:
        d, t, (_, _, c) = transfer_check(src, f[idx], tau, e, k, H, N)
        T = t-13*d
        R0 = sigma-T*T
        R1 = R0+52*A
        assert t0 <= t <= t1 and T > 0 and R0 > 0
        assert (R0 % p, R1 % p) == residues
        assert all(pow(z, (p-1)//2, p) == p-1 for z in residues)
        assert all(isqrt(R)**2 < R < (isqrt(R)+1)**2 for R in (R0, R1))
        assert (R0 % 3, R1 % 3) == (1, 1)
        V = t+13*d
        r = crt_trace(T, f[idx], H)
        assert r == V and V0 <= V <= V1
        assert crt_trace(T, exact(H, f[idx]), H) == H*H-r
        assert H*H-r > V1
        assert val(T, 3) == val(V, 3) == min(tau, M-tau)
        assert (V*V-T*T-52*S) % 3**246 == 0
        assert gcd(T*T, S) == gcd(d, t)**2
        assert gcd(T*T, H) == gcd(gcd(d, t), H)**2
        print('literal negative control:', 'J=f'+str(idx), 'tau='+str(tau),
              'both radicands nonsquare mod', p, residues, 'c='+str(c))
    # A relaxed integer-circle point inside the original signed window.
    # It passes Gaussian inverse integrality but fails the native 13-unit gate.
    Lc = exact(16*src['L']-63*src['T'], 65)
    Tc = exact(-63*src['L']-16*src['T'], 65)
    assert L0 <= Lc <= L1 < 0 < Tc and Lc*Lc+Tc*Tc == sigma
    assert (3*Lc+2*Tc) % 26 == (3*Tc-2*Lc) % 26 == 0
    assert gcd(Tc, H) == 1 and val(Tc, 3) == 2
    assert val(Lc, 13) == val(Tc, 13) == 1
    assert ((Lc*Lc+52*A) % 11, (Tc*Tc+52*S) % 11) == (10, 2)
    assert pow(10, 5, 11) == pow(2, 5, 11) == 10
    for J in (f[34], f[36]):
        r = crt_trace(Tc, J, H)
        assert r > V1 and (r*r-Tc*Tc-52*S) % 3**246 != 0
    print('relaxed circle control: v13(L)=v13(T)=1, so native 13-unit gate fails')
    # The even-denominator control passes the 13-unit gate but fails native
    # 2-adic parity. Its slope -419/837 has h=876130 dividing 2C, not C.
    c, q, den = 262504, 350703, 438065
    assert c*c+q*q == den*den
    Lu = exact(c*src['L']+q*src['T'], den)
    Tu = exact(c*src['T']-q*src['L'], den)
    assert L0 <= Lu <= L1 < 0 < Tu and Lu*Lu+Tu*Tu == sigma
    assert (3*Lu+2*Tu) % 26 == (3*Tu-2*Lu) % 26 == 0
    assert (Lu % 13, Tu % 13) == (3, 2) and gcd(Tu, H) == 1
    uu, vv = exact(5*Lu+12*Tu, 338), exact(5*Tu-12*Lu, 338)
    assert uu*uu+vv*vv == exact(sigma, 676)
    assert exact(sigma, 338) % (419**2+837**2) == 0
    assert exact(sigma, 676) % (419**2+837**2) != 0
    assert (val(Lu, 3), val(Tu, 3)) == (0, 3)
    assert (val(Lu, 2), val(Tu, 2)) == (2, 1)
    assert (Lu*Lu+52*A) % 11 == (Tu*Tu+52*S) % 11 == 6
    assert pow(6, 5, 11) == 10
    for J in (f[34], f[36]):
        r = crt_trace(Tu, J, H)
        assert r > V1 and (r*r-Tu*Tu-52*S) % 3**246 != 0
    print('13-unit even-h circle control: native v2(L),v2(T) gate fails')
    # Strong control: odd h|C, native 2- and 13-adic gates, both physical
    # endpoints, and genuine Z_2/Z_3/Z_13 square solvability all survive.
    c, q, den = 85407175557, -118189244324, 145818665165
    assert c*c+q*q == den*den
    assert den == 173798**2+340019**2 == 5*5501*5301533
    assert exact(sigma, 676) % den == 0
    Ln = exact(c*src['L']-q*src['T'], den)
    Tn = exact(q*src['L']+c*src['T'], den)
    assert L0 <= Ln <= L1 < 0 < Tn and Ln*Ln+Tn*Tn == sigma
    un, vn = exact(5*Ln+12*Tn, 338), exact(5*Tn-12*Ln, 338)
    assert un*un+vn*vn == exact(sigma, 676)
    assert (Ln % 13, Tn % 13) == (7, 9) and gcd(Tn, H) == 1
    assert (val(Ln, 2), val(Tn, 2), val(Ln, 3), val(Tn, 3)) == (1, 2, 2, 0)
    assert gcd(Tn*Tn, S) == 1
    native_rad = (Ln*Ln+52*A, Tn*Tn+52*S)
    assert tuple(z % 11 for z in native_rad) == (6, 6)
    assert tuple(z % 64 for z in native_rad) == (4, 36)
    for z in native_rad:
        a2, a3 = val(z, 2), val(z, 3)
        assert a2 % 2 == a3 % 2 == 0
        assert (z//2**a2) % 8 == (z//3**a3) % 3 == 1
        assert pow(z % 13, 6, 13) == 1
    for J in (f[34], f[36]):
        rr = crt_trace(Tn, J, H)
        assert rr > V1 and (rr*rr-Tn*Tn-52*S) % 3**246 != 0
    print('odd-h native circle control: all three local fields pass; both integer squares fail 6 mod11')
    print('odd-h circle L,T SHA256:', hx(Ln), hx(Tn))
    # Complete native-filtered orbit for the infinite O2 localization family.
    # Canonical integrality and native 2-adic parity are essential here;
    # unfiltered integer L,T circles such as the 65 reflection also exist.
    C = exact(sigma, 676)
    D = gcd(C, A)
    assert D == 26507665 == 5*5301533
    K = D*5501
    assert K == den and C % K == 0
    assert gcd(exact(C, K), A*S*5501) == 1
    assert gcd(C, S) == 1 and gcd(exact(C, D), A*S) == 1
    pi = [(5, 1, 2), (5501, 5, 74), (5301533, 1237, 1942)]
    ua = exact(5*src['L']+12*src['T'], 338)
    va = exact(5*src['T']-12*src['L'], 338)
    assert gcd(ua, va) == 1 and ua*ua+va*va == C
    for prime, real, imag in pi:
        assert prime == real*real+imag*imag
        assert all(prime % trial for trial in range(2, isqrt(prime)+1))
        assert (ua*real+va*imag) % prime == (va*real-ua*imag) % prime == 0
    physical = []
    for bits in product((0, 1), repeat=3):
        u, v = ua, va
        for flip, (prime, real, imag) in zip(bits, pi):
            if flip:
                aa, bb = real*real-imag*imag, -2*real*imag
                u, v = exact(aa*u-bb*v, prime), exact(bb*u+aa*v, prime)
        for conj in (False, True):
            w = -v if conj else v
            for sign in (-1, 1):
                lc, tc = sign*(10*u-24*w), sign*(24*u+10*w)
                assert lc*lc+tc*tc == sigma
                assert (val(lc, 2), val(tc, 2)) == (1, 2)
                assert lc % 13 and tc % 13
                if L0 <= lc <= L1 and tc > 0:
                    physical.append((bits, conj, sign))
                    assert (lc, tc) == (Ln, Tn)
                    assert (lc*lc+52*A) % 11 == (tc*tc+52*S) % 11 == 6
    assert physical == [((1, 1, 1), False, 1)]
    print('Native-filtered O2(Z[1/(A*S*5501)]) orbit: 32 canonical integer circles; one physical; both extra squares fail')
    print('Native-filtered O2(Z[1/(A*S)]) suborbit: zero circles in original physical window')
    print('All exact checks passed; no new D13 integer-square witness is asserted.')


if __name__ == '__main__':
    main()
