"""Disjoint conductor signatures for several optional near-tail screens."""

from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import prod

from first_digit_tail import typed_rows
from native_tail import type_info, typed_harmonic
from optional_tail import coefficient, split_near
from signed_tail import TYPES

PRIMES = (7, 11, 13, 17)
JOINS = ((7, 17), (11, 13))
SINGLES = tuple((p,) for p in PRIMES)
SIGNATURES = tuple(s for count in range(1, len(PRIMES)+1) for s in combinations(PRIMES, count))


def exact_signature(r):
    return tuple(p for p in PRIMES if r%p==0)


@cache
def family_density(typ, signature):
    f, banned, _ = type_info(typ)
    denominator = f*prod(signature)
    forbidden = tuple(banned)+tuple(p for p in PRIMES if p not in signature)
    assert all(denominator%p for p in forbidden)
    density = prod(F(p-1,p) for p in forbidden)/denominator
    return density, len(forbidden)


@cache
def lower_mass(typ, signature, cutoff):
    density, count = family_density(typ,signature)
    return max(F(0),density*F(56,81)*(cutoff-12)-F(2**(count+1),4096))


def local_certificates(score, first_digit):
    return {
        s: {typ: (*typed_rows(typ,score,extra_factor=prod(s))[:3],first_digit[typ][3])
            for typ in TYPES}
        for s in SINGLES+JOINS
    }


@cache
def applicable(signature, use_joins):
    return tuple(s for s in SINGLES+(JOINS if use_joins else ())
                 if all(p in signature for p in s))


def disjoint_near(B, cutoff, baseline, screens, *, use_joins=True):
    mod13 = split_near(B,cutoff,baseline,screens[(13,)])
    charges={}
    for typ in TYPES:
        scalar = type_info(typ)[2]
        upper = typed_harmonic(typ,12,cutoff)
        masses = {s: lower_mass(typ,s,cutoff) for s in SIGNATURES}
        paid = sum(masses.values())
        assert 0 <= paid <= upper
        raw = coefficient(B,baseline[typ])
        caps = {s: coefficient(B,screen[typ]) for s,screen in screens.items()}
        mixed = (upper-paid)*raw
        for signature, mass in masses.items():
            chosen = min(raw, *(caps[s] for s in applicable(signature,use_joins)))
            mixed += mass*chosen
        charges[typ] = min(mod13[typ],scalar*mixed)
    return charges


def mass_controls():
    naive=sum(F(1,p) for p in PRIMES)
    union=1-prod(F(p-1,p) for p in PRIMES)
    assert naive>union>0
    for typ in TYPES:
        f, banned, _=type_info(typ)
        density=prod(F(p-1,p) for p in banned)/f
        assert sum(family_density(typ,s)[0] for s in ((),)+SIGNATURES)==density
        assert sum(family_density(typ,s)[0]*len(s) for s in SIGNATURES)==density*naive
        assert sum(family_density(typ,s)[0] for s in SIGNATURES)==density*union

    # Independently enumerate one fixed reciprocal interval, including both endpoints.
    # Most marked classes need only a handful of terms.
    for typ in TYPES:
        f,forbidden,_=type_info(typ)
        masses={s:F(0) for s in ((),)+SIGNATURES}
        for r in range((4096//f+1)*f,65537,f):
            if all((r//f)%p for p in forbidden):
                masses[exact_signature(r)]+=F(1,r)
        assert sum(masses.values())<=typed_harmonic(typ,12,16)
        for signature,mass in masses.items():
            assert lower_mass(typ,signature,16)<=mass
    return naive,union


def native_overlap_controls(score):
    from finite_arithmetic import axis_clock, integer_availability
    from signed_tail import loss_value
    from transfer_input import CLASS, phase_tag

    # The compulsory mod-25 and optional mod-11 tests must use the same exponent.
    target = 28
    required = target-5**6
    phases = range(1,21,4)
    s25={c for c in phases if pow(3,c,25)==required%25}
    s11={c for c in phases if pow(3,c,11)==required%11}
    assert s25=={1} and s11=={5} and not (s25&s11)
    assert axis_clock(3,275)==(0,20)
    assert phase_tag(1,6)==phase_tag(1,2)==28
    assert loss_value((0,0,2),CLASS,score,(28,28),(28,28))>0
    eligible_positive=3**21+5**12
    assert eligible_positive!=target and (eligible_positive-target)%275==0

    # A native unequal pair meets all four marks but belongs to one signature.
    r=prod(PRIMES)
    ell=axis_clock(3,r)[1]
    assert r==17017 and ell==240
    a, b=28, 3**(1+ell)+25
    assert (b-a)%r==0 and b%120==28 and exact_signature(r)==PRIMES
    assert loss_value((0,0,0),CLASS,score,(28,28),(28,28))>0
    X=F(b)+F(7,4)
    u0,u1=X//1,(2*X)//1
    assert u0==b+1 and u1==2*b+3
    assert integer_availability(0,u0,b)==2
    assert integer_availability(u0,u1,b)==u1-u0
    assert integer_availability(u0,u1,u1)==1

    # A unit shared by two marks can spend a full saving only once.
    assert F(1)-2*F(1)<0 == F(1)-F(1)
