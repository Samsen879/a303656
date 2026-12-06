#!/usr/bin/env python3
"""Integer-only bounded-denominator certificate for the descended norm."""
from fractions import Fraction as Q
from math import gcd, isqrt


def odd_part(n):
    part = 1
    for p in range(2,isqrt(n)+1):
        if n % p:
            continue
        e = 0
        while n%p == 0:
            e += 1
            n //= p
        if e % 2:
            part *= p
    return part*n


def roots(a,b,c):
    if a == 0:
        assert b != 0
        return (-c//b,) if c%b == 0 else ()
    delta = b*b-4*a*c
    if delta < 0:
        return ()
    r = isqrt(delta)
    if r*r != delta:
        return ()
    return tuple(k//(2*a) for k in {-b+r,-b-r} if k%(2*a)==0)


def candidates(limit):
    denominators = tests = 0
    out = set()
    for d in range(1,limit+1):
        if 110 % odd_part(d):
            continue
        denominators += 1
        ds = d*d
        vmax = isqrt((12500*ds-1)//11)
        tests += vmax
        for v in range(1,vmax+1):
            for A in roots(400*ds-v*v,3560*ds*v,-400*ds*(11*v*v+ds)):
                if A*v % (20*d):
                    continue
                n = -A*v//(20*d)
                if n and gcd(n,d)==1:
                    assert A*A-11*v*v==n*n+178*n*d+d*d
                    out.add((n,d,A,v))
    return denominators,tests,out


def check_controls():
    # Real square-root cap via the positive quadratic difference.
    T = 25000
    a,b,c = 2*T-17600,356*T,T*(T+2)
    assert a>0 and b*b-4*a*c<0 and 1-89**2+T>0
    # At the only exceptional good primes, choose an s branch with both
    # radical units. All other good primes avoid both radical norms.
    radical_norm = lambda a: a*a+11*40**2
    assert radical_norm(-176)==2**6*3*11*23
    assert radical_norm(-180)==2**4*5**5
    for p,s in ((3,1),(23,-9)):
        assert (s*s+11)%p == 0
        assert (-176+40*s)%p and (-180+40*s)%p
    x = Q(-4401,178)
    A,v = Q(4401,178),20
    assert A*A-11*v*v == x*x+178*x+1 and 2*A*v == -40*x
    assert odd_part(x.denominator)==178 and 110%178
    # An actual out-of-range denominator has a descended norm square.
    x = 4*Q(-89,8802)
    A,v=Q(1),Q(3560,4401)
    assert A*A-11*v*v==x*x+178*x+1 and 2*A*v == -40*x
    assert x.denominator==4401 and x.denominator>4096


check_controls()
d,n,rows=candidates(4096)
assert (d,n,rows)==(203,9638180,set())
print(f"PASS: {d} admissible denominators, {n} quadratic or linear tests, zero reduced nonzero candidates.")
print("Verified both descended-square controls and exceptional unramified embedding inputs.")
