#!/usr/bin/env python3
# From grh-20261223: TMPDIR="$PWD/.work" python3 -I -B -S code/bridgetop.py | cmp - code/receipts/bridgetop.txt
"""Exact upper bounds for BRIDGETOP. The small fibrekit test uses the true periods."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial, gcd, isqrt, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "wave4" / "tools"))
import fibrekit as fk


def power(j):
    return F(2) ** j


def sqrt_up(x):
    assert x >= 0
    v = x * power(384)
    n = isqrt(v.numerator // v.denominator)
    return F(n + (n * n < v), 1 << 192)


def up(x, places=12):
    q = 10**places
    n = x * q
    z = -(-n.numerator // n.denominator)
    return str(z // q) + "." + str(z % q).zfill(places)


LO = F(693, 1000)
HI = F(694, 1000)
Z = F(133, 100)
ZJ = F(5, 4) ** 2


def check_constants():
    # Log 2, log 54, the cusp kernel, and the sum over odd integers.
    lo = sum(F(2, (2*i + 1) * 3**(2*i + 1)) for i in range(8))
    assert LO < lo < lo + F(2, 17 * 3**17) * F(9, 8) < HI
    assert sum(F(4**i, factorial(i)) for i in range(15)) > 54
    assert 2 * LO + F(1, 3) > F(3, 2)  # log 6 > 1.5
    y = power(33)
    assert F(3, 4) * (1 + 1/y)**3 < F(751, 1000)
    assert (1 + 1/y)**2 / (1 - 1/y) < F(1001, 1000)
    assert 25 * HI < 18 and power(25)/36 > 1000
    assert ((1 + F(1, 1000))**2 + F(1, 1000) + F(2, 1000**2))/4 < F(251, 1000)
    z = F(256, 255)
    for p in fk.primes_upto(255):
        if p != 2:
            z *= 1 + (F(4, 3) if p <= 31 else F(2)) / (p*p - 1)
    assert z < Z
    print("odd-I-sum <=", up(z), "kernel parameters OK")


def simplex(deg, k):
    return sum(comb(deg, i) * (HI*k/2)**i / factorial(i) for i in range(deg+1))


def tail(m):
    t = HI*m/2
    return power(1-m) * (1 + 2*t + t*t/2 + (2+t)/2 + F(1, 4))


@lru_cache(maxsize=24000)
def factors(n):
    ii, jj, sig, tau = F(1), F(1), F(1), 1
    for p, e in fk.factorize(n).items():
        assert p % 2
        ii *= F(4, 3) if p <= 31 else F(2)
        jj *= F(p, p-1)
        sig *= F(p**(e+1)-1, (p-1)*p**e)
        tau *= e+1
    return ii, jj, sig, tau


def grid14():
    # Round each term up at 2^-80 to avoid huge common denominators.
    cells = [0]*15
    for r in range(1, 1 << 14, 2):
        ii, jj, sig, _ = factors(r)
        x = ii * jj * sig * power(80) / (r*r)
        cells[(r-1).bit_length()] += -(-x.numerator // x.denominator)
    print("grid14 ceil *2^80", *cells)
    return [t * power(-80) for t in cells]


def special_A(k, cells):
    assert 75 <= k <= 95
    a = tail(14) * (power(-80) + F(8, 5)/(LO*(k-32))) + tail(32)
    for u, cell in enumerate(cells):
        ell = LO * (k-u-6)
        assert ell > 36
        c = (1+ell) / ((F(1, 2) - F(1, 54))*ell - F(5, 2))
        c += F(251, 1000)*(1+ell)/ell**2
        a += cell * (power(-15) + F(2, 5)*c / (LO*(k-u)))
    return a * (1+power(-32)) * (1+power(-42))**3


def split(L, z):
    k = L - z - 1
    assert 32 <= z and 1 <= k and L <= 256
    return F(751, 1000)/((z+1)*LO), F(1001, 1000)*(6+3*k)/L


def one_axis(L, b):
    k = L - b - 1
    assert 2*b >= L+3 and 42 <= L <= 256
    h = simplex(1, k)
    r, t = power(k), power(b)
    u = 8*h**5*r**3 / ((b+1)*t**2)
    if L == 256:
        u = min(u, 8*h*h*simplex(4, k)*F(21, 8)**2*power(170)*r/((b+1)*t**2))
    return sqrt_up(u)


def upper_norm(L, b, A):
    # All p up to 2^L with q>2^b. N and U have separate square bounds.
    k = L - b - 1
    h = simplex(1, k)
    r, t, v = power(k), power(b), power(L)
    m, w = split(L, b)
    n_sq = Z * (ZJ*h**3*m*v + w*sqrt_up(v)*r*r*A) / t**2
    return sqrt_up(n_sq) + one_axis(L, b)


def high():
    cells = grid14()
    print("b A_upper normalized_norm_upper (units 2^(320-2b))")
    ans = {}
    for b in range(160, 181):
        a = special_A(255-b, cells)
        ans[b] = upper_norm(256, b, a)
        ratio = ans[b] / power(320-2*b)
        assert ratio < F(95, 1000)
        if b == 160:
            assert ratio < F(93, 1000)
        print(b, up(a), up(ratio))
    return ans


@lru_cache(maxsize=9000)
def index_norm(b, c):
    # c=lambda. The cap is C*p^(1/4)<=2^(b-c); Gamma is temporarily 1.
    L = min(256, 4*(b-c))
    if L < 42:
        return F(0)
    val = F(0)
    for a in range(1, (L-2)//b + 1):
        z = a*b
        k = L-z-1
        h, s3, s4 = (simplex(i, k) for i in (1, 3, 4))
        m, w = split(L, z)
        main = 2*m * power(z) * F(5, 4)**8 * h * s4
        err = w * power(2*b-2*c) * (s4/3 + s3)
        val += sqrt_up(h*h*(main+err) / power(2*z))
    return val


def adaptive(high_bounds):
    cuts = [174, 174, 173, 172, 171, 171, 170, 169, 168, 167,
            165, 164, 163, 162, 160, 159, 158, 157, 156, 154]
    print("s peak_b cut P/eps H/eps U/eps combined/eps (upper norms)")
    for s in range(20):
        peak = 180-s
        delta = power(2*s-42)
        pre = idx = lo = hi = F(0)
        cut = cuts[s]
        assert 154 <= cut < peak
        for b in range(32, peak):
            L = min(2*b-102+4*s, (8*b-184+8*s)//5)
            lead = F(0)
            if L >= max(42, b+2):
                lead = upper_norm(L, b, F(5, 4)**3)
                pre += lead**2
            block = F(0)
            for t in range((b-120+4*s)//4+1):
                block += power(t) * index_norm(b, 62-2*s+2*t)
            idx += block**2
            if b < cut:
                lo += (lead+block)**2
            else:
                hi += (lead+block)**2
        p, h = sqrt_up(pre), sqrt_up(idx)
        # The displayed proof uses the common .095, not a better row.
        x = F(95, 1000) * power(320-2*peak)
        assert x >= high_bounds[peak]
        u = one_axis(256, cut)
        combined = sqrt_up(x*x+lo+(sqrt_up(hi)+u)**2)
        assert combined < delta
        print(s, peak, cut, up(p/delta), up(h/delta), up(u/delta), up(combined/delta))
    old = 6*power(-44)+power(-55)+power(-79)+power(-48)+power(-54)+power(-60)
    assert old + power(-42) < F(650, 10**15)
    print("reserve used <", up((old+power(-42))*10**15, 8), "*10^-15")


def check_rows():
    # Expansion of the positive kernel and the two Schur weights.
    j = {}
    rmax = 255
    odds = range(1, rmax+1, 2)
    for r in odds:
        ir, _, _, _ = factors(r)
        j[r] = F(r)/ir - sum(w for d, w in j.items() if r % d == 0)
        assert 0 < j[r]*ir <= r
    h = simplex(1, 8)
    for r in odds:
        ir, _, sig, tau = factors(r)
        row, weighted = F(0), F(0)
        for s in odds:
            e = gcd(r, s)
            kernel = factors(lcm(r, s))[0]/lcm(r, s)
            assert kernel == ir*factors(s)[0]/(r*s)*sum(j[d] for d in odds if e % d == 0)
            row += kernel
            weighted += r*kernel/s
        assert row <= h*h*ir*tau/r and weighted <= Z*ir*sig
    print("kernel entries", len(odds)**2, "Schur rows", 2*len(odds))


def gamma(D, h, g):
    k = D//gcd(h, g)
    if 16*k*k <= D:
        return F(1)
    v = 1
    while D*v**3 < 41**3*k*k:
        v += 1
    assert D*(v-1)**3 < 41**3*k*k <= D*v**3
    return min(F(v, 16), F(D//max(h, g)))


def cusp(p, y):
    if p <= 1:
        return F(0)
    t = F(p, y)
    full = min(t, 1/t**2)
    w = (full - F(1, y*p*p))/(1-F(1, y**3))
    assert w >= 0 and (p < y or w == 1/t**2)
    return w


def toy():
    # Reduced cutoffs; these checks do not use the hypothesis or certify a tail.
    sample = fk.inert_primes(7, 1 << 17)
    rows, ranks, coupons = defaultdict(list), defaultdict(list), defaultdict(int)
    prices = defaultdict(F)
    periods = []
    nn = uu = higher = 0
    for p in sample:
        h, g = fk.periods(p)
        M = (p-1)//2
        periods.append((p, M, h, g))
        q = fk.top_prime(p)
        if q <= 32:
            continue
        D = lcm(h, g)
        C = M//D
        a = fk.factorize(D)[q]
        r = D//q**a
        assert C*D == M and C*r*q**a == M and (M//h) % C == (M//g) % C == 0
        assert all(t % 2 == 1 for t in (C, r, M, q))
        Y = 2*C*r*32**a
        assert p > Y and F(32, q)**(2*a) <= (1+F(1, Y))**2*cusp(p, Y)
        prices[C, r, a] += F(32, q)**(2*a)*HI*p.bit_length()
        if a > 1:
            higher += 1
            continue
        both = gcd(h, g) % q == 0
        if both and q <= 16*r:
            continue
        gamma_p = gamma(D, h, g)
        if both:
            nn += 1
            assert gamma_p == 1
            ranks[q, r].append(C)
        else:
            uu += 1
            coupons[r] += 1
            assert gamma_p <= r
            assert (pow(9, r, p)-1)*(pow(25, r, p)-1) % p == 0
        rows[q].append((r, h, g, gamma_p, both))
    for (C, r, a), val in prices.items():
        Y = 2*C*r*32**a
        d = F(C**3*r)/factors(C*r)[1]
        assert d.denominator == 1
        lower = F(3*(Y+1), 4)/d + isqrt(Y)*LO*(d.numerator.bit_length()+1)
        assert val <= lower
    for r, count in coupons.items():
        assert 6*count <= 8*r
    for (q, r), cs in ranks.items():
        assert cs == sorted(set(cs))
        for i, c in enumerate(cs, 1):
            assert 2*i-1 <= c
            assert i*(1+HI*(c-1).bit_length()) <= 4*factors(q*r)[1]*c
    pairs = strict = 0
    for q, group in rows.items():
        square = [F(0)]*3
        for r, h, g, ga, both in group:
            for s, j, k, gb, other in group:
                pairs += 1
                e = gcd(r, s)
                a = F(q*r, e*max(h//gcd(h, e), g//gcd(g, e)))
                b = F(q*s, e*max(j//gcd(j, e), k//gcd(k, e)))
                coupon = min(1, a/ga, b/gb)
                assert 0 < coupon <= 1 and a.denominator == b.denominator == 1
                strict += coupon < 1
                phi = factors(lcm(r, s))[0]/lcm(r, s)*ga*gb
                assert phi == factors(r)[0]*factors(s)[0]*ga*gb*e/(r*s*factors(e)[0])
                square[int(both)+int(other)] += phi
        assert square[1]**2 <= 4*square[0]*square[2]
    print("toy inert", len(sample), "two-axis", nn, "one-axis", uu, "a>1", higher,
          "prices", len(prices), "pairs", pairs, "coupons<1", strict)
    tests = 0
    for C in (1, 3, 5, 7, 9):
        for r in (1, 3, 5, 11):
            d = F(C**3*r)/factors(C*r)[1]
            assert d.denominator == 1
            selection = [p for p, M, h, g in periods
                         if M % (C*r) == (M//h) % C == (M//g) % C == 0]
            for Y in (64, 128, 512, 4096, 16384):
                acc = 0
                for p in selection:
                    term = HI*p.bit_length()*cusp(p, Y)*power(80)
                    acc += -(-term.numerator // term.denominator)
                upper = acc*power(-80)
                lower = F(3*(Y+1), 4)/d + isqrt(Y)*LO*(1+d.numerator.bit_length())
                assert upper < lower
                tests += 1
    print("weighted finite split sums", tests)


if __name__ == "__main__":
    check_constants()
    adaptive(high())
    check_rows()
    toy()
