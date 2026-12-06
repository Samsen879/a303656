#!/usr/bin/env python3
"""Offline exact Q6c certificate. Python 3.10+, standard library only.

No project verifier, search transcript, probabilistic primality test, float,
network call, or repository mutation is used. Assertions must remain enabled.
"""
from ast import literal_eval
from hashlib import sha256
from itertools import product
from json import loads, dumps
from math import gcd, isqrt, prod
from pathlib import Path
from time import perf_counter
import argparse
from stock_inverse import inverse_s_axis, fixture as stock_fixture
from source_structure import (denominator_pair, angle, external_split_data,
                              fixture as denominator_fixture)
from divisor_inverse import circle_from_divisor, complete_divisor

if not __debug__:
    raise SystemExit('Run without -O: this certificate requires Python assertions.')

M = 22610
g = 3**M
B = 3**92378
A, S = (B-g)//2, (B+g)//2
PINS = {
    'axes.json': '9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88',
    'bridge_case.json': 'a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6',
    'compact_stock.txt': '5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6',
}


def exact(n, d):
    q, r = divmod(n, d)
    assert r == 0
    return q


def valuation(n, p):
    assert n != 0
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def hx(n):
    return sha256(format(n, 'x').encode()).hexdigest()


def square(n):
    return n >= 0 and isqrt(n)**2 == n


def ceil_sqrt(n):
    q = isqrt(n)
    return q + (q*q != n)


def prime_divisors(n):
    out = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def phi3(n):
    # Mobius product; all divisions are exact before an integer is returned.
    ps = prime_divisors(n)
    up = down = 1
    for mask in range(1 << len(ps)):
        d = prod(p for j, p in enumerate(ps) if (mask >> j) & 1)
        value = 3**(n//d)-1
        if mask.bit_count() & 1:
            down *= value
        else:
            up *= value
    return exact(up, down)


def native(a, b, d, t, U):
    """Original D=13 products, orientation, heads, 49 cells and 42 inert tests."""
    assert min(a, b, d, t) > 0 and a*b == A and d*t == S
    L, T = b-13*a, t-13*d
    assert L < 0 < T and L*L+T*T == 26*(U-B)
    x, y = exact(3*L+2*T, 26), exact(3*T-2*L, 26)
    points = ((x, y), (x+3*a, y-2*a), (x+2*d, y+3*d),
              (x+3*a+2*d, y-2*a+3*d))
    norm = lambda z: z[0]*z[0]+z[1]*z[1]
    assert tuple(2*norm(z) for z in points) == (U-B, U-g, U+g, U+B)
    def twice_mul(z, w):
        return (2*(z[0]*w[0]-z[1]*w[1]), 2*(z[0]*w[1]+z[1]*w[0]))
    minus, plus = twice_mul(points[0], points[3]), twice_mul(points[1], points[2])
    assert norm(minus) == U*U-B*B and norm(plus) == U*U-g*g
    assert tuple(plus[j]-minus[j] for j in (0, 1)) == (24*a*d, 10*a*d)
    n, nbase = 25+U*U, 25+B*B
    assert nbase < n <= 2*nbase and (U % 64, U % 3) == (27, 2)
    exponents = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
    markers = (73, 1181, 29, 5501, 53, 956353, 5301533)
    inert = (7, 11, 19, 23, 31, 101399)
    assert all(p % 4 == 1 for p in markers) and all(p % 4 == 3 for p in inert)
    assert all(all(p % j for j in range(2, isqrt(p)+1)) for p in markers+inert)
    for i, e in enumerate(exponents, 1):
        for j, p in enumerate(markers, 1):
            z = (pow(U, 2, p*p)-pow(3, e, p*p)) % (p*p)
            bit = (i & j).bit_count() & 1
            assert ((z % p == 0 and z != 0) if bit else (z % p != 0))
        assert all(pow(U, 2, p) != pow(3, e, p) for p in inert)
    return L, T


def load_inputs(directory):
    data = {}
    for name, expected in PINS.items():
        data[name] = (directory/name).read_bytes()
        assert sha256(data[name]).hexdigest() == expected, name
    f = [int(p, 16)**e for p, e in literal_eval(data['compact_stock.txt'].decode())]
    assert f[15] == 23229617 and f[18] == 26226987237313
    assert prod(f) == S//g
    H = f[34]*f[36]
    N = exact(S, g*H)
    assert gcd(f[34], f[36]) == gcd(H, N) == gcd(H, 78) == 1
    assert f[34] == phi3(15504) and 5302369*f[36] == phi3(139536)
    anchors = []
    for row in loads(data['axes.json']):
        a = int(row['a_hex'], 16)
        b = exact(A, a)
        d = row['q']*3**row['ell']*prod(phi3(j) for j in row['J'])
        t = exact(S, d)
        L, T = b-13*a, t-13*d
        x, y = exact(3*L+2*T, 26), exact(3*T-2*L, 26)
        U = B+2*(x*x+y*y)
        assert hx(U) == row['expected_U_hex_sha256']
        native(a, b, d, t, U)
        assert gcd(T*T, S) == gcd(d, t)**2
        anchors.append(dict(a=a, b=b, d=d, t=t, L=L, T=T, U=U,
                            sigma=26*(U-B), V=t+13*d))
    assert [r['U'] % 2**32 for r in anchors] == [1694572635, 337744603]
    L0, L1 = (int(z, 16) for z in loads(data['bridge_case.json'])['bridge'])
    return f, H, N, anchors, (L0, L1)


def t_bounds(rad):
    """Floor and ceiling of (sqrt(rad)+sqrt(rad+52S))/2, certified exactly."""
    def below(t):
        z = t*t-13*S
        return z < 0 or z*z <= rad*t*t
    q = (isqrt(rad)+isqrt(rad+52*S))//2
    assert below(q) and not below(q+2)
    q += below(q+1)
    equality = q*q >= 13*S and (q*q-13*S)**2 == rad*q*q
    return q, q+(not equality)


def crt(a, m, b, n):
    assert gcd(m, n) == 1
    if n == 1:
        return a % m
    return (a+m*((b-a)*pow(m, -1, n) % n)) % (m*n)


class Reverse:
    def __init__(self, f, H, N, anchor, bridge):
        self.f, self.H, self.N = f, H, N
        self.anchor = anchor
        self.U, self.sigma = anchor['U'], anchor['sigma']
        self.L0, self.L1 = bridge
        self.W = self.L0*self.L0-self.L1*self.L1
        self.T2lo = self.sigma-self.L0*self.L0
        self.T2hi = self.sigma-self.L1*self.L1
        assert 0 < self.T2lo <= self.T2hi
        self.V0, self.V1 = ceil_sqrt(self.T2lo+52*S), isqrt(self.T2hi+52*S)
        self.t0 = t_bounds(self.T2lo)[1]
        self.t1 = t_bounds(self.T2hi)[0]
        self.C = exact(self.sigma, 676)
        self.u = exact(5*anchor['L']+12*anchor['T'], 338)
        self.v = exact(5*anchor['T']-12*anchor['L'], 338)
        assert self.u*self.u+self.v*self.v == self.C and gcd(self.u, self.v) == 1
        assert self.u % 2 and self.v % 4 == 2 and self.C % 8 == 5
        assert gcd(self.C, 13*S) == 1

    def circle(self, p, q):
        assert q > 0 and gcd(p, q) == 1
        h = p*p+q*q
        if h % 2 == 0 or self.C % h:
            return None, 'native_denominator'
        up = self.u*(q*q-p*p)-2*self.v*p*q
        vp = self.v*(q*q-p*p)+2*self.u*p*q
        if up % h or vp % h:
            return None, 'integer_circle'
        u, v = up//h, vp//h
        L, T = 10*u-24*v, 24*u+10*v
        assert L*L+T*T == self.sigma
        if not (self.L0 <= L <= self.L1 < 0 < T):
            return None, 'physical_L'
        return (L, T), 'circle_pass'

    def stock_residue(self, T, J):
        K, H2 = self.H//J, self.H*self.H
        assert J in (self.f[34], self.f[36]) and gcd(T, self.H) == 1
        delta = (26*S*pow(T, -1, H2)) % H2
        return crt((T+delta) % (J*J), J*J,
                   (-T-delta) % (K*K), K*K)

    def s_axis(self, T, J):
        """Complete S-side inverse; a passing result is an exact dt=S tuple."""
        assert J in (self.f[34], self.f[36])
        if not (T > 0 and self.T2lo <= T*T <= self.T2hi):
            return None, 'physical_T'
        if gcd(T, self.H) != 1:
            return None, 'whole_block_unit'
        delta = valuation(T, 3)
        low = J == self.f[34]
        if delta > (4732 if low else 4729):
            return None, 'native_tau_range'
        V = self.stock_residue(T, J)
        if not (self.V0 <= V <= self.V1):
            return None, 'physical_V'
        epsilon = 1 if low else -1
        depth = max(delta+1, 246-delta)
        if (V-epsilon*T) % 3**depth:
            return None, 'signed_ternary'
        E = V*V-T*T-52*S
        assert E % (self.H*self.H) == 0 and E % 3**246 == 0
        assert abs(E) <= self.W < self.H*self.H*3**246
        assert E == 0
        if (V-T) % 26 or (V+T) % 2:
            return None, 'native_26_2'
        d, t = (V-T)//26, (V+T)//2
        assert d > 0 and t > 0 and d*t == S and gcd(d, self.H) == J
        tau = valuation(t, 3)
        assert tau == (delta if low else M-delta)
        e = exact(d, 3**(M-tau)*J)
        k = exact(t, 3**tau*(self.H//J))
        assert e*k == self.N and self.t0 <= t <= self.t1
        return dict(d=d, t=t, V=V, tau=tau, e=e, k=k), 'S_axis_pass'

    def complete(self, p, q):
        pair, gate = self.circle(p, q)
        if pair is None:
            return [], gate
        L, T = pair
        out = []
        for J in (self.f[34], self.f[36]):
            row, reason = self.s_axis(T, J)
            if row is None:
                continue
            rad = L*L+52*A
            Mroot = isqrt(rad)
            if Mroot*Mroot != rad or (Mroot-L) % 26 or (Mroot+L) % 2:
                continue
            a, b = (Mroot-L)//26, (Mroot+L)//2
            native(a, b, row['d'], row['t'], self.U)
            out.append(dict(a=a, b=b, **row))
        return out, 'complete' if out else 'no_original_axis'


def gaussian_flip(u, v, x, y):
    p = x*x+y*y
    if (u*x+v*y) % p or (v*x-u*y) % p:
        y = -y
    assert (u*x+v*y) % p == (v*x-u*y) % p == 0
    re, im = x*x-y*y, -2*x*y
    return exact(re*u-im*v, p), exact(im*u+re*v, p)


def support_orbit(R, factors):
    """Complete native-parity integer orbit in O(2,Z[1/P]); proof in report."""
    primes = [x*x+y*y for x, y in factors]
    assert len(set(primes)) == len(primes) and all(p > 2 for p in primes)
    D = prod(primes)
    assert R.C % D == 0 and gcd(R.C//D, A*S*prod(primes)) == 1
    for p in primes:
        assert all(p % n for n in range(2, isqrt(p)+1))
        assert valuation(R.C, p) == 1
    rows = []
    for reflect in (False, True):
        for mask in range(1 << len(factors)):
            u, v = R.u, -R.v if reflect else R.v
            for j, (x, y) in enumerate(factors):
                if (mask >> j) & 1:
                    u, v = gaussian_flip(u, v, x, y)
            assert u*u+v*v == R.C and u % 2 and v % 4 == 2
            for sign in (1, -1):
                L, T = sign*(10*u-24*v), sign*(24*u+10*v)
                inside = R.L0 <= L <= R.L1 < 0 < T
                rows.append((reflect, mask, sign, L, T, inside))
    assert len({(r[3], r[4]) for r in rows}) == len(rows)
    return rows


def padic_square(n, p):
    assert n > 0
    v = valuation(n, p)
    unit = n//p**v
    return v % 2 == 0 and (unit % 8 == 1 if p == 2
                           else pow(unit % p, (p-1)//2, p) == 1)


def verify(directory):
    started = perf_counter()
    f, H, N, anchors, bridge = load_inputs(directory)
    R = Reverse(f, H, N, anchors[0], bridge)
    assert anchors[0]['L'] < R.L0 and anchors[0]['t'] < R.t0
    assert H*H*3**245 <= R.W < H*H*3**246 and 2*R.V1 < H*H
    assert 52*H*H*3**242 <= R.W < 52*H*H*3**243
    assert 832*H*H*3**239 <= R.W < 832*H*H*3**240
    assert 27*S < R.t0*R.t0 <= R.t1*R.t1 < 81*S
    assert 9*S < anchors[0]['t']*R.t0 <= anchors[0]['t']*R.t1 < 27*S
    assert 119**2*R.T2lo > 120**2*R.L0**2
    assert 3**4732*f[36] <= R.t1 < 3**4733*f[36]
    assert 3**17880*f[34]*N < R.t0 <= 3**17881*f[34]*N
    assert gcd(R.C, A) == 26507665 and gcd(R.C//26507665, A*S) == 1

    controls = []
    for idx, tau, e, k, mod, residues in (
        (34, 4717, exact(N, 23229617), 23229617, 31, (11, 29)),
        (36, 17909, 26226987237313, exact(N, 26226987237313), 37, (8, 8)),
    ):
        J, K = f[idx], H//f[idx]
        d, t = 3**(M-tau)*J*e, 3**tau*K*k
        T, V = t-13*d, t+13*d
        row, reason = R.s_axis(T, J)
        assert row is not None and (row['d'], row['t']) == (d, t)
        generic = list(inverse_s_axis(T, S, H, J, R.T2lo, R.T2hi))
        assert len(generic) == 1 and (generic[0]['d'], generic[0]['t']) == (d, t)
        r0 = R.sigma-T*T
        r1 = r0+52*A
        assert r0 > 0 and not square(r0) and not square(r1)
        assert (r0 % mod, r1 % mod) == residues
        squares = {z*z % mod for z in range(mod)}
        assert all(z not in squares for z in residues)
        assert r0 % 3 == r1 % 3 == 1
        assert R.stock_residue(T, K) == H*H-V > R.V1
        assert gcd(T*T, S) == gcd(d, t)**2
        controls.append(dict(J=idx, tau=tau, depth=valuation(T, 3),
                             S_side='PASS', original_L_M_squares='FAIL',
                             modulus=mod, residues=residues, V_sha256=hx(V)))

    pair, _ = R.circle(-173798, 340019)
    assert pair is not None
    Lc, Tc = pair
    assert (valuation(Lc, 2), valuation(Tc, 2), valuation(Lc, 3), valuation(Tc, 3)) == (1, 2, 2, 0)
    assert (Lc % 13, Tc % 13) == (7, 9)
    assert (Lc*Lc+52*A) % 11 == (Tc*Tc+52*S) % 11 == 6
    assert all(padic_square(z, p) for z in (Lc*Lc+52*A, Tc*Tc+52*S) for p in (2, 3, 13))
    assert R.complete(-173798, 340019)[0] == []

    orbit_AS = support_orbit(R, [(1, 2), (1237, 1942)])
    assert len(orbit_AS) == 16 and not any(row[5] for row in orbit_AS)
    orbit_plus = support_orbit(R, [(1, 2), (5, 74), (1237, 1942)])
    hits = [row for row in orbit_plus if row[5]]
    assert len(orbit_plus) == 32 and len(hits) == 1
    assert hits[0][3:5] == (Lc, Tc)
    assert (Lc*Lc+52*A) % 11 == (Tc*Tc+52*S) % 11 == 6
    assert R.complete(0, 1)[1] == 'physical_L'

    factors7 = [(1, 2), (2, 7), (4, -41), (8, 65),
                (5, 74), (42, -293), (1237, 1942)]
    D7 = prod(x*x+y*y for x, y in factors7)
    assert D7 == 4928280609526098125606605
    remaining = exact(R.C, D7)
    orbit7 = support_orbit(R, factors7)
    hits7 = [row for row in orbit7 if row[5]]
    assert len(orbit7) == 512 and len(hits7) == 4
    hit_receipts = []
    for reflect, mask, sign, L, T, inside in hits7:
        u, v = exact(5*L+12*T, 338), exact(5*T-12*L, 338)
        h, hbar = denominator_pair(u, v, R.u, R.v)
        assert h*hbar == R.C and gcd(h, hbar) == gcd(L, T)//2 == 1
        lifted = circle_from_divisor((R.u, R.v), h)
        assert lifted in ((u, v), (-u, -v))
        conjugate_lift = circle_from_divisor((R.u, R.v), hbar)
        assert conjugate_lift in ((u, -v), (-u, v))
        Lref, Tref = exact(-119*L+120*T, 169), exact(120*L+119*T, 169)
        assert Lref > 0 and Tref > 0
        divisor_axes, divisor_gates = complete_divisor(R, h)
        assert divisor_axes == [] and any(gate == 'no_original_axis' for _, gate in divisor_gates)
        p, q, h_angle = angle(u, v, R.u, R.v)
        assert h_angle == h and -q < p < 0
        pp, qq, hh = angle(u, v, R.u, -R.v)
        assert hh == hbar
        aa, bb = 5*pp+12*qq, 12*pp-5*qq
        assert aa*aa+bb*bb == 169*hbar and aa != 0 and bb != 0
        assert 169*hbar*T == -2*R.anchor['L']*aa*bb+R.anchor['T']*(aa*aa-bb*bb)
        assert aa*bb > 0 and 23*abs(bb) < 32*abs(aa) and 5*abs(aa) < 4*abs(bb)
        dep = valuation(T, 3)
        data = external_split_data(u, v, R.u, R.v, D7, dep)
        assert data['r']*data['s'] == remaining and min(data['r'], data['s']) == 1
        assert data['r'] >= data['lower_r'] and data['s'] >= data['lower_s']
        rad_a, rad_s = L*L+52*A, T*T+52*S
        mods = [(ell, rad_a % ell, rad_s % ell) for ell in (11, 23)
                if pow(rad_a % ell, (ell-1)//2, ell) == ell-1
                and pow(rad_s % ell, (ell-1)//2, ell) == ell-1]
        assert mods
        assert all(padic_square(rad, ell) for rad in (rad_a, rad_s) for ell in (2, 3, 13))
        assert R.complete(p, q)[0] == []
        hit_receipts.append(dict(reflection=reflect, mask=mask, sign=sign,
                                 depth=dep, obstruction=mods[0],
                                 L_hex_sha256=hx(L), T_hex_sha256=hx(T),
                                 external_factor_one='r' if data['r'] == 1 else 's'))
    assert 3135*R.anchor['L']+3968*R.anchor['T'] < 5057*R.L0
    assert 745*R.L1 < 407*R.anchor['L']+624*R.anchor['T'] < 0
    assert 3135*R.anchor['T']-3968*R.anchor['L'] > 0
    assert 407*R.anchor['T']-624*R.anchor['L'] > 0
    assert 495*R.anchor['L']-1472*R.anchor['T'] < 1553*R.L0
    assert 9*R.anchor['L']-40*R.anchor['T'] > 41*R.L1
    assert -1472*R.anchor['L']-495*R.anchor['T'] > 0
    assert -40*R.anchor['L']-9*R.anchor['T'] > 0
    bounds = external_split_data(R.u, R.v, R.u, R.v, D7, 3124)
    # The bound applies only in the original bridge. Identity is outside it.
    assert bounds['r'] == 1 and R.anchor['L'] < R.L0
    assert (bounds['lower_r'].bit_length(), bounds['lower_s'].bit_length()) == (9822, 9815)
    assert hx(bounds['lower_r']) == 'd61732161ce128679b69c6e1e626711333f07c32138838103b79e634adbd168d'
    assert hx(bounds['lower_s']) == '322c9aa0637886693c4ec097c50283e140501d21dedb7e6e5304439fb73ddb52'
    stock_fixture()
    denominator_fixture()
    assert complete_divisor(R, 1)[0] == []
    assert circle_from_divisor((11, 2), 25) in ((5, -10), (-5, 10))

    # This source-family proof does not infer a full SourceCoverage theorem.
    receipt = dict(
        receiver_hex_sha256=hx(R.U), receiver_tag=R.U % 2**32,
        C_hex_sha256=hx(R.C), C_bits=R.C.bit_length(),
        t_endpoint_hex_sha256=[hx(R.t0), hx(R.t1)],
        V_endpoint_hex_sha256=[hx(R.V0), hx(R.V1)],
        stock_crossing_width_exponent=246,
        original_controls=controls,
        AS_orbit=dict(complete_native_filtered_integer_representatives=16, in_physical_window=0),
        AS_5501_orbit=dict(complete_native_filtered_integer_representatives=32, in_physical_window=1,
                          full_original_axis=0, obstruction='M_A and V radicands both 6 mod 11'),
        seven_factor_orbit=dict(D7=D7, complete_native_filtered_integer_representatives=512,
                                in_physical_window=4, full_original_axis=0, controls=hit_receipts),
        complementary_denominators=dict(product='h*hbar=C',
            remaining_bits=remaining.bit_length(), remaining_hex_sha256=hx(remaining),
            deep_external_lower_bits=[9822, 9815],
            deep_external_lower_hex_sha256=[hx(bounds['lower_r']), hx(bounds['lower_s'])]),
        divisor_inverse=dict(parameter='one exact positive divisor h of C',
                             factorization_required=False,
                             all_four_physical_circle_controls_rebuilt=True,
                             all_divisors_enumerated=False),
        circle_control=dict(p=-173798, q=340019, h=145818665165,
                            L_hex_sha256=hx(Lc), T_hex_sha256=hx(Tc)),
        source_coverage='OPEN', new_original_D13_witness='NONE',
        elapsed_seconds=round(perf_counter()-started, 6))
    return receipt


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--inputs', type=Path, default=Path(__file__).parent/'fixed_inputs')
    parser.add_argument('--receipt', type=Path)
    args = parser.parse_args()
    result = verify(args.inputs)
    text = dumps(result, indent=2, sort_keys=True)+'\n'
    if args.receipt:
        args.receipt.write_text(text)
    print(text, end='')
