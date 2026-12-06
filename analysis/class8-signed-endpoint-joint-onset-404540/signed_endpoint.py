"""Signed restriction and coupled first-moment budgets for the class-8 comparison."""

from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm

from arithmetic import lower_upper_mu
from diagonal import norm_residues
from finite_arithmetic import axis_clock, integer_availability, powers
from pair_input import STATES, compatible, divisor_weight, kernel_numerator, valuations
from phase_bounds import deviations, first_table
from phase_model import PREFIX_CUTOFF
from repeat_uniform import TINY
from transfer_input import CLASS, phase_tag


def score_extrema(score):
    return max(F(0), max(z for row in score for z in row)), max(F(0), max(-z for row in score for z in row))


def conditional_rows(score):
    """Weighted sums of the limiting positive and negative row caps and TV cost."""
    maxima = score_extrema(score)
    state = {x: i for i, x in enumerate(STATES)}
    endpoints = {(phase_tag(c, d), (3**c+5**d) % 120) for c, d in product(range(5), range(3))}
    by_type = {}
    for typ in product((0, 4), (0, 2), (0, 2)):
        rows = []
        for phase, s in endpoints:
            kernel_row = [score[state[phase]][state[t]] *
                          F(kernel_numerator(*typ, CLASS, s, t), 720)
                          if compatible(*typ, s, t) else F(0) for t in STATES]
            rows.append((sum(max(F(0), z) for z in kernel_row),
                         sum(max(F(0), -z) for z in kernel_row)))
        by_type[typ] = tuple(max(row[i] for row in rows) for i in range(2))

    sums = [F(0), F(0)]
    deviation = F(0)
    for r in range(1, PREFIX_CUTOFF+1):
        b, i, k = valuations(r)
        scalar = divisor_weight(r, b)
        if not scalar or i == 1 or k == 1:
            continue
        ell3, ell5 = axis_clock(3, r)[1], axis_clock(5, r)[1]
        mass = min(F(gcd(4, ell3), 8*ell3), F(gcd(2, ell5), 8*ell5))
        for ix, value in enumerate(by_type[min(b, 4), min(i, 2), min(k, 2)]):
            sums[ix] += scalar * mass * value
        M = lcm(120, r)
        h3, p3 = axis_clock(3, M)
        h5, p5 = axis_clock(5, M)
        deviation += scalar * (F(10, 3)*(h3+F(p3, 4)) + 5*(h5+F(p5, 4)))
    return (*sums, *(s*deviation for s in maxima))


def drop_prefix_cost(B, score, clocks, row_caps):
    positive, negative = score_extrema(score)
    weight, row_range, high = clocks
    p0, n0, p1, n1 = row_caps
    p, n = p0+p1/B, n0+n1/B
    norm = (1+F(5, B))**2
    pieces = {
        "signed raw linear": 2*(positive+negative)*row_range/B,
        "projected raw higher": 2*max(positive, negative)*sum(x/B**j for j, x in enumerate(high, 2)),
        "negative normalization": (norm-1)*n,
        "positive deleted endpoints": norm*F(10, B)*p,
        "positive integer availability": norm*F(12, B)*p,
        "positive equal shifts": F(16, B**2)*positive*weight,
    }
    return pieces


def signed_first_parts(B, weights):
    g = first_table(tuple(1-x for x in weights))
    a, b = deviations(4), deviations(2)
    u, v = (F(0),)+(F(1, 4),)*4, (F(0),)+(F(1, 2),)*2

    def mean(x, y):
        return sum(x[c]*y[d]*g[c][d] for c, d in product(range(5), range(3)))

    assert mean(u, v) == 0
    p = tuple(tuple(max(F(0), -t) for t in row) for row in g)
    M3 = max(sum(t*y for t, y in zip(row, v)) for row in p)
    M5 = max(sum(p[c][d]*u[c] for c in range(5)) for d in range(3))
    E3 = max(F(0), max(sum(t*y for t, y in zip(row, dev)) for row in p for dev in b))
    E5 = max(F(0), max(sum(p[c][d]*dev[c] for c in range(5)) for d in range(3) for dev in a))
    osc = max(map(max, g))-min(map(min, g))
    return {
        "3-axis signed head and remainder": F(5, 3*B)*max(F(0), max(mean(x, v) for x in a)),
        "5-axis signed head and remainder": F(5, 2*B)*max(F(0), max(mean(u, y) for y in b)),
        "signed product": F(25, 6*B**2)*max(F(0), max(mean(x, y) for x, y in product(a, b))),
        "signed label deletion": 5*osc/B,
        "negative physical availability": (F(5, 2)*M3+F(25, 8)*M5)/B
          + F(25, 6*B**2)*(F(3, 2)*(M3+E3)+F(5, 4)*(M5+E5)),
    }


def first_difference_cap(B, weights):
    _, upper_angle = lower_upper_mu()
    return upper_angle * sum(signed_first_parts(B, weights).values()) + 2*TINY


def native_signed_checks(weights, score):
    state = {x: i for i, x in enumerate(STATES)}
    for r in (7, 9, 16):
        M = lcm(120, r)
        h3, p3 = axis_clock(3, M)
        h5, p5 = axis_clock(5, M)
        e3, e5 = axis_clock(3, r)[1], axis_clock(5, r)[1]
        counts = Counter((phase_tag(c, d), (pow(3, c, r)+pow(5, d, r)) % r)
                         for c, d in product(range(h3, h3+p3), range(h5, h5+p5)))
        cap = min(F(gcd(4, e3), 8*e3), F(gcd(2, e5), 8*e5))
        assert F(max(counts.values()), p3*p5) <= cap

    rho = norm_residues(60)
    X = F(723, 4)
    for L, U in ((0, X//1), (X//1, (2*X)//1)):
        W = U-L
        left, right = powers(3, U), powers(5, U)
        full = [(s+t, phase_tag(c, d)) for c, s in enumerate(left) for d, t in enumerate(right)]
        kept = [(s, x) for s, x in full if s <= U]
        kap = F(len(kept), len(full))
        assert kap < 1 and sorted(x for s, x in kept if s == 28) == [28, 52] and (6, 86) in kept
        for r in (1, 7, 9, 16):
            b, i, k = valuations(r)
            typ = min(b, 4), min(i, 2), min(k, 2)

            def kernel(a, z):
                s, x = a
                t, y = z
                if (s-t) % r or not compatible(*typ, s % 120, t % 120):
                    return F(0)
                return score[state[x]][state[y]]*F(kernel_numerator(*typ, CLASS, s%120, t%120), 720)

            rows = [[kernel(a, z) for z in full] for a in full]
            n = len(full)
            p, m = (max(sum(max(F(0), sign*f) for f in row)/n for row in rows) for sign in (1, -1))
            raw = sum(map(sum, rows))/n**2
            partial = F(0)
            equal = 0
            for a, z in product(kept, repeat=2):
                s, t = a[0], z[0]
                available = F(integer_availability(L, U, max(s, t)), W)
                assert 0 <= 1-available <= F(max(s, t), U)
                equal += s == t
                partial += kernel(a, z)*available if s != t else 0
            partial /= len(kept)**2
            bound = raw-(kap**-2-1)*m-kap**-2*(
                2*(1-kap)+2*sum(s for s, _ in kept)/(n*U))*p \
                - F(equal, len(kept)**2)*2*score_extrema(score)[0]
            assert partial >= bound

        # Check the signed smooth first-difference availability on each cut.
        signed_density = [(s, (1-weights[state[x]])*rho[(CLASS-s) % 60]) for s, x in kept]
        raw_difference = sum(g for _, g in signed_density)/len(kept)
        physical_difference = sum(g*(W-max(0, s-L)) for s, g in signed_density)/(W*len(kept))
        negative_cost = sum(s*max(F(0), -g) for s, g in signed_density)/(U*len(kept))
        assert physical_difference <= raw_difference + negative_cost

        # Exact canonical first and second moments on the same literal cuts.
        reps = [0]*(U+1)
        for a in range(U+1):
            if 2*a*a > U:
                break
            for d in range(a, U+1):
                z = a*a+d*d
                if z > U:
                    break
                reps[z] += 1
        atoms = []
        for n in range(L+1, U+1):
            if n % 60 != CLASS:
                continue
            atom = [(reps[n-s], weights[state[x]]) for s, x in kept if s <= n]
            atoms.append((F(sum(t for t, _ in atom), len(kept)),
                          sum((t*w for t, w in atom), F(0))/len(kept)))
        f0 = sum(a for a, _ in atoms)/W
        fv = sum(a for _, a in atoms)/W
        Z = sum(a*a for a, _ in atoms)/W
        V = sum(a*a for _, a in atoms)/W
        assert f0 > 0 and fv > 0 and Z > 0 and V > 0
        assert (fv**2/V > f0**2/Z) == (Z-V > Z*(1-(fv/f0)**2))

    # A positive-only restriction formula is false when the retained square is negative.
    raw = F(-1, 4)
    retained = F(-1)
    assert retained < raw and retained == raw*4
    signed_raw = F(0)  # the dropped square now has the opposite sign
    assert retained < signed_raw*4
