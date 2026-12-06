"""A disjoint optional-factor screen with signed harmonic savings."""

from fractions import Fraction as F
from math import prod

from first_digit_tail import typed_rows
from native_tail import type_info, typed_harmonic
from signed_tail import TYPES

EXTRA_PRIME = 13


def filtered_reciprocal_lower(typ, cutoff):
    """Directed reciprocal lower mass of the type subfamily 13|r."""
    factor, banned, _ = type_info(typ)
    assert EXTRA_PRIME not in banned and factor % EXTRA_PRIME
    density = prod(F(p-1, p) for p in banned)
    main = F(density, EXTRA_PRIME*factor)*F(56,81)*(cutoff-12)
    return max(F(0), main-F(2**(len(banned)+1), 2**12))


def extra_certificate(score, first_digit):
    out = {}
    for typ in TYPES:
        mean, target, source, _ = typed_rows(typ, score, extra_factor=EXTRA_PRIME)
        out[typ] = mean, target, source, first_digit[typ][3]
    return out


def coefficient(B, row):
    mean, target, source, transient = row
    return ((F(8,5*B)+F(3,B**2))*(mean+target/B)
            +F(25,6*B**2)*source+F(10,B**2)*transient)


def split_near(B, cutoff, first_digit, extra):
    """Charge the optional family using a lower, rather than upper, mass."""
    charges = {}
    for typ in TYPES:
        _, _, scalar = type_info(typ)
        total_upper = typed_harmonic(typ,12,cutoff)
        marked_lower = filtered_reciprocal_lower(typ,cutoff)
        assert 0 <= marked_lower <= total_upper
        baseline = coefficient(B, first_digit[typ])
        screened = min(baseline, coefficient(B, extra[typ]))
        charges[typ] = scalar*((total_upper-marked_lower)*baseline+marked_lower*screened)
    return charges


def digit_controls(score):
    # The dyadic refinement by itself cannot improve the dominant even type.
    for e in (4,5,6,7,8):
        modulus = 2**e
        for c in range(1,5):
            lifted = {pow(3,c+4*k,modulus) for k in range(2**(e-4))}
            expected = {r for r in range(modulus) if r%16 == pow(3,c,16)}
            assert lifted == expected

    from finite_arithmetic import integer_availability
    from signed_tail import loss_value
    from transfer_input import CLASS, phase_tag
    c_target, d_target = 5, 2
    target = 3**c_target+5**d_target
    assert target == 268 and phase_tag(c_target,d_target) == 28
    powers = {pow(3,1+4*k,13) for k in range(3)}
    assert powers == {1,3,9}
    assert (target-pow(5,2,13))%13 in powers
    assert (target-pow(5,4,13))%13 not in powers
    assert loss_value((0,0,0),CLASS,score,(28,28),(28,28)) > 0
    left, right = 3+5, 3**2+5**2
    assert (left,right)==(8,34) and (right-left)%13==0
    assert phase_tag(2,2)==34 and loss_value((0,0,0),CLASS,score,(8,8),(34,34)) > 0
    X=F(2803,4)
    assert (X//1,(2*X)//1)==(700,1401)
    for L,U,length in ((0,700,667),(700,1401,701)):
        assert right<=U and integer_availability(L,U,right)==length
        assert integer_availability(L,U,U)==1 and integer_availability(L,U,U+1)==0

    # A lower bound on marked mass has the required sign for a saving.
    # With total mass 10, actual marked mass 1 and positive saving 2,
    # subtracting a merely upper marked mass of 3 gives a false cap.
    assert 10*5-1*2 == 48 and 10*5-3*2 < 48
