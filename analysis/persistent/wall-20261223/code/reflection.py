#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/reflection.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, prod, cos, pi


def constants():
    assert F(12,100)-2*F(69,100)*F(95,1000) < -F(1,100)
    # e^.01 >= 1.01, hence the reciprocal geometric denominator <= 101.
    assert 1/(1-1/F(101,100)) == 101
    assert F(1,2)+1/(2*3*2**8*F(69,100)) < F(51,100)
    assert F(51,100)**12 * 2**11 < 1
    assert 2*32**2*(F(10,19)+F(10,41)) <= 2**12
    assert 2*32**2*(F(1,3)+F(1,3)) <= 2**12
    # Verify both adjacent dyadic transitions and the cutoff in (R4).
    # For 2^(j+8) <= |xi| < 2^(j+9), (1+|xi|)^1.1 <= 2^(1.1*(j+10)).
    for K in range(100,1001):
        r0 = (K+99)//100
        assert 20*r0+160 >= 11*10
        assert 20*r0+160 >= 11*(r0+9)
        assert K-6*K*F(11,10) < -5*K
        assert F(2*r0+16)-F(K,10) <= 18-F(8*K,100)
    print("constants PASS")


def values(vec):
    c = Counter({0:1})
    for t in vec:
        c += Counter({s+t:w for s,w in c.items()})
    return c


def tri(s):
    # Units 1/128, Delta=1/32. Common height 1/4 dropped.
    return max(0,4-abs(s-56))-max(0,4-abs(s-72))


def finite():
    tested = fourier = exact = 0
    for n in range(7):
        for ts in combinations_with_replacement((3,7,11,23,35,70), n):
            u = values(ts)
            assert sum(u.values()) == 2**n
            # Directly enumerate all submultisets as a check, including equal marks.
            if n <= 5:
                v = Counter(sum(x*t for x,t in zip(xs,ts)) for xs in product((0,1),repeat=n))
                assert u == v
                exact += 1
            # Multiply both sides of the marked-point identity by 2^n.
            lhs = sum(2*s*tri(s)*w for s,w in u.items())
            rhs = 0
            for i,t in enumerate(ts):
                v = values(ts[:i]+ts[i+1:])
                rhs += 2*t*sum(tri(t+s)*w for s,w in v.items())
            assert lhs == rhs
            # Verify equal areas of the translated hats after convolution.
            bump = Counter()
            for s,w in u.items():
                for j in range(-3,4):
                    bump[56+j-s] += (4-abs(j))*w
                    bump[72+j-s] -= (4-abs(j))*w
            assert sum(bump.values()) == 0
            assert sum(map(abs,bump.values())) <= 2*16*2**n
            # Numerical diagnostics for the conditional squared multiplier.
            for j in (0,1,3,7,25,64,127):
                val = sum(cos(2*pi*j*(s-t)/128)*r*w
                          for s,r in u.items() for t,w in u.items()) / 4**n
                target = prod(cos(pi*j*t/128)**2 for t in ts)
                assert abs(val-target) < 2e-11
                fourier += 1
            tested += 1
    assert tested == comb(12,6)
    print("configurations", tested, "direct", exact, "Fourier", fourier)


def tilting():
    # Scaled integer model with actual primes. Clear the entire Euler product.
    ps = (3,5,7,11,13,17,19,23)
    masses = Counter()
    total = lhs = rhs = 0
    for sel in product((0,1),repeat=len(ps)):
        part = tuple(t for t,k in zip(ps,sel) if k)
        outside = prod(t for t,k in zip(ps,sel) if not k)
        total += outside*2**len(part)
        masses[len(part)] += outside*2**len(part)
        # Use rational grid marks for an exact marked functional.
        u = values(part)
        w = sum(t*b*tri(t) for t,b in u.items())
        lhs += outside*abs(2*w)
        prob = prod(F(2 if k else t,t+2) for t,k in zip(ps,sel))
        rhs += prob*F(abs(2*w),2**len(part))
    assert total == prod(t+2 for t in ps)
    assert F(lhs,total) == rhs and rhs
    print("Euler tilt", sum(masses.values()), rhs)


if __name__ == "__main__":
    constants()
    finite()
    tilting()
