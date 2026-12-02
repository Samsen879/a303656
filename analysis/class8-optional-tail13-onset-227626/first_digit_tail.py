"""First-digit charging with a jointly marked target and source exponent fiber."""

from collections import Counter
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import lcm

from finite_arithmetic import axis_clock, integer_availability, powers
from native_tail import type_info, typed_harmonic
from pair_input import STATES
from signed_tail import TYPES, largest_three, loss_value
from transfer_input import CLASS, phase_tag


def powers_for_phase(base, phase, phase_period, modulus, head, period):
    """All residues in a positive exponent phase, including genuine heads."""
    return {pow(base, j, modulus) for j in range(1, head+period)
            if j % phase_period == phase}


@cache
def typed_rows(typ, score, *, extra_factor=1):
    f, _, _ = type_info(typ)
    f *= extra_factor
    M = lcm(f, 120)
    h3, p3 = axis_clock(3, M)
    h5, p5 = axis_clock(5, M)
    assert p3 % 4 == p5 % 2 == 0
    phase_coordinates = {phase_tag(c, d): (c, d) for c, d in product(range(4), range(2))}
    residues = [powers_for_phase(3, c, 4, f, h3, p3) for c in range(4)]
    opposing_cycle = range(h5, h5+p5)
    target_counts = Counter((phase_tag(c, d), (pow(3, c, f)+pow(5, d, f)) % f)
                            for c,d in product(range(h3,h3+p3), opposing_cycle))
    targets = {y: [t for yy, t in target_counts if yy == y] for y in STATES}
    powers5 = tuple((d % 2, pow(5, d, f)) for d in opposing_cycle)
    phase_rows = tuple((phase_coordinates[x][1], residues[phase_coordinates[x][0]]) for x in STATES)
    profile = {}
    max_height = F(0)
    for y in STATES:
        losses = tuple(loss_value(typ, CLASS, score, (x, x), (y, y)) for x in STATES)
        i, j, a, b, cutoff = largest_three(losses)
        max_height = max(max_height, a+b-cutoff)
        for target in range(f) if extra_factor == 1 else targets[y]:
            active_count = first_count = second_count = 0
            for parity, power in powers5:
                needed = (target-power) % f
                possible = tuple(q == parity and needed in choices for q, choices in phase_rows)
                active_count += any(allowed and loss > 0 for allowed, loss in zip(possible,losses))
                first_count += possible[i]
                second_count += possible[j]
            profile[y,target] = (cutoff*active_count+(a-cutoff)*first_count+(b-cutoff)*second_count)/p5
    average = sum(F(n, p3*p5)*profile[key] for key,n in target_counts.items())
    tv = 5+F(5,3)*(h3+F(p3,4))+F(5,2)*(h5+F(p5,4))
    source_remainder = h5-1+F(p5,4)
    assert 0 <= average <= max_height and all(v <= max_height for v in profile.values())
    return average, max_height*tv, max_height*source_remainder, profile


def near_certificate(score, tail_rows):
    out = {}
    for typ in TYPES:
        mean, target_error, source_error, _ = typed_rows(typ, score)
        out[typ] = mean, target_error, source_error, tail_rows[typ][1]
    return out


def filtered_harmonic(B, cutoff, certificate):
    """The only changed charge, on the direct weighted second moment."""
    row_step = F(8, 5*B)+F(3, B**2)
    pieces = {}
    for typ, (mean, target_error, source_error, transient_height) in certificate.items():
        row = row_step*(mean+target_error/B)
        row += F(25, 6*B**2)*source_error+F(10, B**2)*transient_height
        pieces[typ] = type_info(typ)[2]*typed_harmonic(typ, 12, cutoff)*row
    return pieces


def native_checks(score, cert):
    # Native first-digit failures in the c and d directions.
    assert (3+5) % 9 == 8 and (9+5) % 9 != 8
    assert loss_value((0,2,0), CLASS, score, (8,8), (8,8)) > 0
    assert (3+25) % 16 != (3+625) % 16
    assert phase_tag(1, 2) == phase_tag(1, 4) == 28
    assert loss_value((4,0,0), CLASS, score, (28,28), (28,28)) > 0

    X = F(723,4)
    assert (X//1,(2*X)//1)==(180,361)
    for L,U in ((0,X//1),(X//1,(2*X)//1)):
        assert integer_availability(L,U,U) == 1 and integer_availability(L,U,U+1) == 0
        threes, fives = powers(3,U), powers(5,U)
        good_and_heads = [(c,d,a+b,phase_tag(c,d)) for (c,a),(d,b) in
                          product(enumerate(threes), enumerate(fives)) if a+b<=U]
        assert sorted(x for c,d,s,x in good_and_heads if s==28)==[28,52]
        assert any(s==6 and x==86 for c,d,s,x in good_and_heads)
        assert all(0 <= integer_availability(L,U,s) <= U-L for _,_,s,_ in good_and_heads)
        for typ in TYPES:
            f,_,_=type_info(typ)
            M=lcm(f,120)
            h3,p3=axis_clock(3,M)
            h5,p5=axis_clock(5,M)
            _, _, _, profile=typed_rows(typ,score)
            cap=max(profile.values())
            assert cap <= cert[typ][0]+cert[typ][1]
            # Check the actual finite first-digit sum and head correction for all native targets.
            for c0,d0,target,y in good_and_heads:
                if not c0 or not d0:
                    continue
                losses=tuple(loss_value(typ,CLASS,score,(x,x),(y,y)) for x in STATES)
                i,j,a,b,threshold=largest_three(losses)
                height=a+b-threshold
                native=F(0)
                for d in range(1,len(fives)):
                    choices = {phase_tag(c,d) for c in range(1,len(threes))
                               if threes[c]+fives[d]<=U and (threes[c]+fives[d]-target)%f==0}
                    native += (threshold*any(x in choices and z>0 for x,z in zip(STATES,losses))
                               +(a-threshold)*(STATES[i] in choices)+(b-threshold)*(STATES[j] in choices))
                upper=(len(fives)-1)*profile[y,target%f]+(h5-1+F(p5,4))*height
                assert native<=upper
