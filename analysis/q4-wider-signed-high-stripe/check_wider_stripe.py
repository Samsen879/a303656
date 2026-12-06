"""Native exact controls for the new high-stripe second moment."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path

HERE = Path(__file__).resolve().parent
SEED = HERE.parent / "q4-high-mask-increment" / "check_high_mask.py"


def check_exponents():
    t, p, old, new = F(4, 5), F(47, 80), F(2, 5), F(9, 20)
    assert old < F(137, 320) < new < (3*p-t)/2 == F(77, 160)
    assert t+new/2-2*p == -F(3, 20)
    off_diagonal = new+(t+p)/2-2*p
    assert off_diagonal == -F(1, 32)
    assert off_diagonal+F(1, 8)/4 == 0


def check_native(phase, layer, X, T, root, r0, step, R, Jmax,
                 q1, q2, s, total, E, shifts, c, beta, alpha, t, tp, B0,
                 tau, taub, shared_good, native_exponent, hL, hR):
    lower = root(X**2, 5)+1
    upper = root(X**9, 20)
    assert (lower-1)**5 <= X**2 < lower**5
    assert upper**20 <= X**9 < (upper+1)**20
    assert lower+8192 < upper < Jmax and R+Jmax < min(q1, q2)
    kappa1 = pow(q2, -1, q1)*c % q1
    kappa2 = pow(q1, -1, q2)*c % q2
    i1, i2 = pow(q1, -1, s), pow(q2, -1, s)
    assert gcd(kappa1, q1) == gcd(kappa2, q2) == 1
    B = q2*t-q1*tp
    assert B % s == B0
    mu = (B-B0)//s+alpha*B0
    assert (mu-alpha*B) % total == 0
    common = i1*tau-i2*taub

    def left_allowed(w):
        return gcd(shifts[0]+w, q1) == 1 and shared_good(w)

    def right_allowed(w):
        return gcd(shifts[1]+w, q2) == 1 and shared_good(w)

    def left(v, z):
        w = z-v
        return (F(kappa1*pow(shifts[0]+w, -1, q1), q1)
                - F(t*v, s*q1) - F(i1*tau*w, s))

    def right(r, z):
        w = z-r
        return (F(kappa2*pow(shifts[1]+w, -1, q2), q2)
                + F(tp*r, s*q2) + F(i2*taub*w, s))

    time_lo = -((r0-T)//step)
    time_hi = (2*T-r0)//step
    assert time_lo <= 0 <= time_hi
    assert r0+step*(time_lo-1) < T <= r0+step*time_lo
    assert r0+step*time_hi <= 2*T < r0+step*(time_hi+1)
    for z in (time_lo, 0, time_hi):
        r = next(r for r in range(R//2, R//2+4096) if right_allowed(z-r))
        j1 = next(j for j in range(lower, lower+4096)
                  if j % s and left_allowed(z-r-j))
        j2 = next(j for j in range(upper-4095, upper+1)
                  if j % s and left_allowed(z-r-j))
        h = j2-j1
        assert 1 <= r <= R and lower <= j1 < j2 <= upper and h < R
        for j in (j1, j2):
            v = r+j
            le = (r+j*E) % total
            assert (le % q1, le % q2) == (v, r)
            centered = (le+total//2) % total-total//2
            assert abs(centered)**20 > X**23 and gcd(beta+z-le, total) == 1
            wL, wR = z-v, z-r
            assert wL % s != wR % s
            target = F(c*pow(beta+z-le, -1, total)-mu*le, total)-F(common*z, s)
            assert (target-left(v, z)-right(r, z)).denominator == 1
            fa, fb = native_exponent(0, wL), native_exponent(1, wR)
            full_native = F(hL*fa, s*q1)-F(hR*fb, s*q2)
            private = F(c*pow(beta+z-le, -1, total), total)
            shared = F(i1*hL*fa-i2*hR*fb, s)
            assert (full_native-private-shared).denominator == 1

        # Same r, two different left shifts. The real and shared terms
        # produce one constant character in the first difference.
        a, b = shifts[0]+z-r-j1, shifts[0]+z-r-j2
        assert b == a-h and gcd(a*b, q1) == 1
        diff = F(-kappa1*h*pow(a*b, -1, q1), q1)+F(t*h, s*q1)-F(i1*tau*h, s)
        assert (left(r+j1, z)-left(r+j2, z)-diff).denominator == 1

        # Reverse Cauchy. Simultaneously obey both old hard r intervals.
        vlo, vhi = 1+j2, R+j1
        for v, accepted in ((vlo-1, False), (vlo, True),
                            (vhi, True), (vhi+1, False)):
            assert (1 <= v-j1 <= R and 1 <= v-j2 <= R) == accepted
        v = next(v for v in range(r+j1, r+j1+4096)
                 if all(right_allowed(z-v+j) for j in (j1, j2)))
        assert vlo <= v <= vhi
        r1, r2 = v-j1, v-j2
        a, b = shifts[1]+z-r1, shifts[1]+z-r2
        assert b == a+h and gcd(a*b, q2) == 1
        diff = F(kappa2*h*pow(a*b, -1, q2), q2)+F(tp*h, s*q2)-F(i2*taub*h, s)
        assert (right(r1, z)-right(r2, z)-diff).denominator == 1

        # A true shared left veto in the new stripe, with the right and
        # both private gates open. Replacing wL by wR would erase it.
        bad = next(j for j in range(lower, lower+4096)
                   if gcd(shifts[0]+z-r-j, q1) == 1 and not shared_good(z-r-j))
        le = (r+bad*E) % total
        assert bad <= upper and gcd(beta+z-le, total) == 1 and right_allowed(z-r)
    print(phase, layer, "new complement j range, both split phases, hard reverse cut and shared veto passed")


if __name__ == "__main__":
    check_exponents()
    source = SEED.read_text()
    marker = "        for j in jtests:\n"
    hook = (
        "        check_native(phase, (e, f), X, T, root, r0, step, RR, JJ,\n"
        "                     q1, q2, s, total, E, shifts, c, beta, alpha, t0, tp0, B0,\n"
        "                     tau, taub, shared_good, native_exponent, hL, hR)\n"
    )
    assert source.count(marker) == 1
    exec(compile(source.replace(marker, hook+marker), str(SEED), "exec"),
         {"__file__": str(SEED), "check_native": check_native})
