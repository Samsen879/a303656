"""Small exact ideal identities and coefficientwise congruence lifts."""
from dataclasses import dataclass
from math import gcd

from inductive_menu import add, mul, require, scale


@dataclass(frozen=True)
class Lift:
    depth: int | None
    initial: dict


def checked_polynomial(ring, polynomial):
    require(type(polynomial) is dict and
            all(type(m) is tuple and len(m) == len(ring.names) and
                all(type(e) is int and e >= 0 for e in m) and
                type(c) is int and c != 0 for m,c in polynomial.items()),
            "noncanonical integer polynomial")


def verify_identity(ring, p, polynomial, unit, reference, remainder, equations):
    """Verify unit*P = reference + remainder + sum(multiplier * exact_equation)."""
    require(type(p) is int and p >= 2, "invalid precision base")
    require(type(unit) is int and gcd(unit,p) == 1, "clearing factor is not a unit")
    products = []
    for generator, multiplier in equations:
        checked_polynomial(ring,generator)
        checked_polynomial(ring,multiplier)
        products.append(mul(generator,multiplier))
    for value in (polynomial,reference,remainder):
        checked_polynomial(ring,value)
    require(scale(polynomial,unit) == add(reference,remainder,*products),
            "coefficientwise ideal identity failed")


def coefficient_depth(x, p):
    value = 0
    while x % p == 0:
        x //= p
        value += 1
    return value


def lift_on_chart(ring, p, remainder, chart):
    """Return a lower bound and the normalized polynomial modulo p at that bound."""
    require(type(p) is int and p >= 2, "invalid precision base")
    checked_polynomial(ring,remainder)
    require(type(chart) is dict and chart.keys() == ring.vars.keys(), "wrong chart variables")
    substitute = {}
    for name,(residue,depth) in chart.items():
        require(type(depth) is int and depth >= 0 and type(residue) is int,
                "invalid chart residue")
        q = p**depth
        require(0 <= residue < q, "noncanonical chart residue")
        substitute[name] = add(scale(ring.one,residue),scale(ring.vars[name],q))
    pullback = ring.substitute(remainder,substitute)
    if not pullback:
        return Lift(None,{})
    bound = min(coefficient_depth(c,p) for c in pullback.values())
    modulus = p**bound
    initial = {m:(c//modulus)%p for m,c in pullback.items() if (c//modulus)%p}
    return Lift(bound,initial)


def require_depth(certificate, depth):
    require(type(depth) is int and depth >= 0 and
            (certificate.depth is None or certificate.depth >= depth),
            "coefficient certificate does not reach the requested depth")


def encode(ring, polynomial):
    return [[c,{x:e for x,e in zip(ring.names,m,strict=True) if e}]
            for m,c in sorted(polynomial.items())]
