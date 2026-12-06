"""Exact Fourier filtering and Fejer identities on native high-mask fixtures."""
from collections import Counter
from fractions import Fraction as F
from math import gcd
from pathlib import Path

SEED = Path(__file__).resolve().parent.parent / "q4-high-mask-increment" / "check_high_mask.py"


def check_exponents():
    t, p, a, upper = F(4, 5), F(47, 80), F(7, 80), F(11, 20)
    assert F(9, 20) < F(77, 160) < upper < p < t-a
    assert t-2*p == -F(3, 8) and upper-p == -F(3, 80)
    assert upper-p+F(3, 20)/4 == 0


def check_fejer(values, center, m):
    lag_sum, direct, wrong_sign = Counter(), Counter(), Counter()
    for n, pn in values.items():
        for l, pl in values.items():
            lag = n-l
            phase = pn-pl
            if abs(lag) < m:
                weight = m-abs(lag)
                lag_sum[(phase+lag*center) % 1] += weight
                wrong_sign[(phase-lag*center) % 1] += weight
            for a in range(m):
                b = a+lag
                if 0 <= b < m:
                    direct[(phase-(a-b)*center) % 1] += 1
    assert direct == lag_sum
    return direct != wrong_sign


def check_bilateral(phase, layer, X, T, root, r0, step, R, Jmax,
                    q1, q2, s, total, E, shifts, c, beta, alpha,
                    t, tp, B0, tau, taub, shared_good, native_exponent, hL, hR):
    lo = root(X**9, 20)+1
    hi = root(X**11, 20)
    assert (lo-1)**20 <= X**9 < lo**20
    assert hi**20 <= X**11 < (hi+1)**20
    assert lo+8192 < hi < Jmax and R+Jmax < min(q1, q2)
    kappa1, kappa2 = pow(q2, -1, q1)*c % q1, pow(q1, -1, q2)*c % q2
    iq1, iq2 = pow(q1, -1, s), pow(q2, -1, s)
    assert gcd(kappa1, q1) == gcd(kappa2, q2) == 1
    Braw = q2*t-q1*tp
    assert Braw % s == B0
    mu = (Braw-B0)//s+alpha*B0
    assert (mu-alpha*Braw) % total == 0
    shared_z = iq1*tau-iq2*taub

    def left(v, z):
        wl = z-v
        x = shifts[0]+wl
        if gcd(x, q1) != 1:
            return None
        return F(kappa1*pow(x, -1, q1), q1)-F(v*t, s*q1)-F(iq1*tau*wl, s)

    def right(r, z):
        wr = z-r
        x = shifts[1]+wr
        if gcd(x, q2) != 1:
            return None
        return F(kappa2*pow(x, -1, q2), q2)+F(r*tp, s*q2)+F(iq2*taub*wr, s)

    def unsplit(r, j, z):
        le = (r+j*E) % total
        assert (le % q1, le % q2) == (r+j, r)
        centered = (le+total//2) % total-total//2
        assert abs(centered)**20 > X**23
        residue = beta+z-le
        if gcd(residue, total) != 1:
            return None
        return F(c*pow(residue, -1, total)-mu*le, total)-F(shared_z*z, s)

    zlo, zhi = -((r0-T)//step), (2*T-r0)//step
    assert r0+step*(zlo-1) < T <= r0+step*zlo
    assert r0+step*zhi <= 2*T < r0+step*(zhi+1)
    sees_sign = [False, False]
    for z, start_r in ((zlo, 1), (0, R//2), (zhi, R-6)):
        r = next(r for r in range(R//2, R//2+4096)
                 if right(r, z) is not None and shared_good(z-r))
        for start_j in (lo, hi-4095):
            j = next(j for j in range(start_j, start_j+4096)
                     if j%s and left(r+j, z) is not None and shared_good(z-r-j))
            assert lo <= j <= hi and 1 <= r <= R
            wL, wR = z-r-j, z-r
            assert wL % s != wR % s
            assert (unsplit(r, j, z)-left(r+j, z)-right(r, z)).denominator == 1
            fa, fb = native_exponent(0, wL), native_exponent(1, wR)
            le = (r+j*E) % total
            full = F(hL*fa, s*q1)-F(hR*fb, s*q2)
            private = F(c*pow(beta+z-le, -1, total), total)
            shared = F(iq1*hL*fa-iq2*hR*fb, s)
            assert (full-private-shared).denominator == 1
        bad = next(j for j in range(lo, lo+4096)
                   if left(r+j, z) is not None and not shared_good(z-r-j))
        assert bad <= hi and unsplit(r, bad, z) is not None and shared_good(z-r)

        # Small literal subrectangles of the large original integer lifts.
        # Their cyclotomic exponents are kept as rational classes mod 1.
        for start_j in (lo, hi-4):
            i_r = range(start_r, start_r+7)
            i_j = range(start_j, start_j+5)
            i_v = range(i_r.start+i_j.start, i_r.stop+i_j.stop-1)
            assert 1 <= i_r.start < i_r.stop-1 <= R
            assert lo <= i_j.start < i_j.stop-1 <= hi
            assert i_v.start == i_r.start+i_j.start
            assert i_v.stop-1 == i_r.stop-1+i_j.stop-1
            ff = {v: value for v in i_v if (value := left(v, z)) is not None}
            hh = {r: value for r in i_r if (value := right(r, z)) is not None}
            assert ff and hh
            m_circle = len(i_r)+len(i_j)+1
            assert m_circle > len(i_v)-1
            physical, projected = Counter(), Counter()
            for r in i_r:
                for j in i_j:
                    val = unsplit(r, j, z)
                    if val is not None:
                        physical[val % 1] += 1
            for v, pl in ff.items():
                for r, pr in hh.items():
                    for j in i_j:
                        if (v-r-j) % m_circle == 0:
                            assert v-r-j == 0
                            projected[(pl+pr) % 1] += 1
            assert physical and physical == projected
            sees_sign[0] |= check_fejer(ff, F(53, 77), 4)
            sees_sign[1] |= check_fejer(hh, -F(53, 77), 4)
    assert all(sees_sign)
    print(phase, layer, "bilateral high stripe, native split gates, Fourier selector and both Fejer signs passed")


if __name__ == "__main__":
    check_exponents()
    source = SEED.read_text()
    marker = "        for j in jtests:\n"
    hook = (
        "        check_bilateral(phase, (e, f), X, T, root, r0, step, RR, JJ,\n"
        "                        q1, q2, s, total, E, shifts, c, beta, alpha,\n"
        "                        t0, tp0, B0, tau, taub, shared_good, native_exponent, hL, hR)\n"
    )
    assert source.count(marker) == 1
    exec(compile(source.replace(marker, hook+marker), str(SEED), "exec"),
         {"__file__": str(SEED), "check_bilateral": check_bilateral})
