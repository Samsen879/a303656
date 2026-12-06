"""Combine nonnegative first-moment deletion and availability geometrically."""

from fractions import Fraction as F
from itertools import product

from arithmetic import lower_upper_mu
from diagonal import norm_residues
from finite_arithmetic import powers
from pair_input import STATES
from phase_bounds import deviations, first_cost, first_table
from repeat_uniform import TINY
from transfer_input import CLASS, phase_tag


def terminal_profile(base, cycle):
    """Largest backwards geometric average over the genuine cycle rotations."""
    p = len(cycle)
    return max(sum(cycle[(t-j) % p]/base**j for j in range(p)) /
               (1-F(1, base**p)) for t in range(p))


def geometry_constants(weights):
    g = first_table(weights)
    assert all(0 <= x < 2 for row in g for x in row)
    a, b = deviations(4), deviations(2)
    row_means = tuple(sum(row[1:])/2 for row in g)
    col_means = tuple(sum(g[c][d] for c in range(1, 5))/4 for d in range(3))
    e3 = max(F(0), max(sum(x*y for x,y in zip(row, delta)) for row in g for delta in b))
    e5 = max(F(0), max(sum(g[c][d]*delta[c] for c in range(5)) for d in range(3) for delta in a))
    return terminal_profile(3, row_means[1:]), terminal_profile(5, col_means[1:]), e3, e5


def first_geometry_bound(B, weights, geometry):
    q = B.bit_length() - 1
    assert q >= 15
    f, pinned, _, old, _ = first_cost(q, weights, log_floor=B)
    G3, G5, e3, e5 = geometry
    parts = {
        "raw 3-axis lower loss": old["axis 3 head and cycles"],
        "raw 5-axis lower loss": old["axis 5 head and cycles"],
        "raw signed product": old["product"],
        "3-terminal geometric cost": F(5, 3*B)*G3,
        "5-terminal geometric cost": F(5, 2*B)*G5,
        "opposing head and remainder": F(25, 6*B**2)*(F(3, 2)*e3+F(5, 4)*e5),
        "first axis head shifts": TINY,
    }
    lo, hi = lower_upper_mu()
    new = f*lo-hi*sum(parts.values())-TINY
    return max(pinned, new), parts


def native_geometry_controls(weights, geometry):
    by_tag = dict(zip(STATES, weights))
    rho = norm_residues(60)
    assert phase_tag(3, 0) == 52 and phase_tag(1, 2) == 28
    assert phase_tag(0, 1) == 86 and rho[(CLASS-6)%60] == 4*rho[(CLASS-86)%60]
    X = F(723, 4)
    G3, G5, e3, e5 = geometry
    for L, U in ((0, X//1), (X//1, (2*X)//1)):
        W = U-L
        left, right = powers(3, U), powers(5, U)
        rectangle = [(a,b,by_tag[phase_tag(c,d)]*rho[(CLASS-a-b)%60])
                     for (c,a),(d,b) in product(enumerate(left), enumerate(right))]
        eligible = [(a,b,g) for a,b,g in rectangle if a+b <= U]
        assert len(eligible) < len(rectangle)
        assert sum(a+b==28 for a,b,_ in eligible) == 2
        physical = sum(g*(W-max(0,a+b-L)) for a,b,g in eligible)/(W*len(eligible))
        initial = sum(g*F(U-a-b,U) for a,b,g in eligible)/len(eligible)
        clipped = sum(g*F(max(0,U-a-b),U) for a,b,g in rectangle)/len(rectangle)
        affine = sum(g*F(U-a-b,U) for a,b,g in rectangle)/len(rectangle)
        assert physical >= initial >= clipped >= affine
        assert physical==initial if L==0 else physical>initial

        # Absolute finite geometric sums, with actual preperiod and finite K lengths.
        table = first_table(weights)
        # For the head bound use the complete opposing orbit, not its finite average.
        g3head = sum(table[0][1:])/2
        g5head = sum(table[c][0] for c in range(1, 5))/4
        cap3 = (G3+g3head/U+F(3, 2*len(right))*e3)/len(left)
        cap5 = (G5+g5head/U+F(5, 4*len(left))*e5)/len(right)
        assert sum(a*g for a,b,g in rectangle)/(U*len(rectangle)) <= cap3
        assert sum(b*g for a,b,g in rectangle)/(U*len(rectangle)) <= cap5

    # A signed weight does not permit enlarging the denominator in a lower bound.
    U = 2
    signed = ((1, F(-1)), (3, F(0)))
    eligible_sum = sum(g*(1-F(s,U)) for s,g in signed if s<=U)
    raw_affine = sum(g*(1-F(s,U)) for s,g in signed)/len(signed)
    assert eligible_sum == F(-1,2) < raw_affine == F(-1,4)
    # A cycle-average replacement can miss a terminal weighted peak.
    assert terminal_profile(3, (F(1),F(0))) == F(9,8) > F(3,4)
