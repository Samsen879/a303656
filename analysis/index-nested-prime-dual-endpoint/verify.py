#!/usr/bin/env python3
"""Exact #769 to #773 shared-prime endpoint replay, one native label pair."""
import argparse
import json
from fractions import Fraction
from hashlib import sha1
from itertools import accumulate
from math import lcm
from pathlib import Path

P = 7**2 * 11**2
Q = 7 * P
A = 220
STEP = 432


def endpoints(x):
    # k satisfies X < A+STEP*k <= 2X.
    return (x-A)//STEP+1, (2*x-A)//STEP+1


def prefix(values):
    sums = list(accumulate(values, initial=0))

    def total(n):
        q, r = divmod(n, len(values))
        return q*sums[-1] + sums[r]

    return total


def authenticate(directory):
    data = json.loads(Path(__file__).with_name("ANCHORS.json").read_bytes())
    for source in data["sources"]:
        name = source["replay_filename"]
        raw = (directory / name).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == source["git_blob"], name


def check():
    s, t = 3**3+5**19, 3**17+5**21
    assert all(e%2 for e in (3,19,17,21)) and s<t
    assert s%16 == t%16 == 8 and A%16 == (t+4)%16 and A%216 == 4
    assert s%3 == t%3 == 2
    h = (t-s)//4
    assert 4*h == t-s and h%343 == 0 and h%2401 != 0
    assert t%121 == s%121
    p, q = 7, 11

    def forbidden(n, prime):
        return any((n-j)%prime == 0 and (n-j)%(prime**2) != 0 for j in (s,t))

    rho = [Fraction(sum(forbidden(n, prime) for n in range(prime**2)), prime**2)
           for prime in (p,q)]
    assert rho == [Fraction(6,49), Fraction(10,121)]
    g = 1+sum(rate/(1-rate) for rate in rho)
    coeff = [1/(g*(1-rate)) for rate in rho]
    scale = lcm(*(c.denominator for c in coeff))
    weights = [int(scale*c) for c in coeff]

    def amplitude_squared(k):
        n = A + STEP*k
        return (scale - sum(w for w, r in zip(weights, (p,q)) if forbidden(n,r)))**2

    def extra_gate(k):
        n = A + STEP*k
        forbidden_v3 = any((n-j)%343 == 0 and (n-j)%2401 != 0 for j in (s,t))
        assert forbidden_v3 == ((n-t)%343 == 0)
        return not forbidden_v3

    # Check the actual v_7=3 condition including every fourth digit.
    assert sum(extra_gate(k) for k in range(2401)) == 2401-7
    old = [amplitude_squared(k) for k in range(P)]
    lifted = [old[k%P]*extra_gate(k) for k in range(Q)]
    sums = [sum(lifted[k+i*P] for i in range(7)) for k in range(P)]
    assert sums == [w*(7-int((A+STEP*k-t)%49==0)) for k,w in enumerate(old)]
    assert [k for k in range(49) if (A+STEP*k-t)%49==0] == [38]
    mu_old = Fraction(sum(old), P*scale**2)
    mu_lift = Fraction(sum(lifted), Q*scale**2)
    assert mu_old == 1/g == Fraction(4773,5869)
    assert mu_lift == Fraction(9576733680,11814690223)
    tails = [prefix(values) for values in (old, lifted, sums)]
    base = Q*(t//(STEP*Q)+1)
    print(f"native {(s,t)} h={h} active={A} P={P} Q={Q}")
    print(f"means {mu_old} {mu_lift}; affected k=38 mod 49")
    expected = (
        (31,439,(31,62),Fraction(-5639110,34445161),Fraction(-2641339178,11814690223)),
        (31,441,(31,63),Fraction(793314,34445161),Fraction(-403382635,11814690223)),
        (92,879,(92,185),Fraction(5679299,34445161),Fraction(3202251991,11814690223)),
        (92,881,(93,185),Fraction(-753125,34445161),Fraction(964295448,11814690223)),
    )
    for r, numerator, cuts, want_old, want_new in expected:
        xi = Fraction(numerator,4)
        l,u = endpoints(STEP*r+xi)
        assert (l,u) == cuts
        physical = []
        for i in range(7):
            start = base+r+i*P
            x = STEP*start+xi
            assert x > t
            lo,hi = endpoints(x)
            assert (lo,hi) == (l+base+i*P,u+2*(base+i*P))
            physical.append(Fraction(tails[1](hi)-tails[1](lo),scale**2)-(hi-lo)*mu_lift)
        e0 = Fraction(tails[0](u)-tails[0](l),scale**2)-(u-l)*mu_old
        e1 = Fraction(tails[2](u)-tails[2](l),7*scale**2)-(u-l)*mu_lift
        assert (e0,e1) == (want_old,want_new) and sum(physical)/7 == e1
        guess = mu_lift/mu_old * e0
        if numerator in (441,881):
            assert e0*e1 < 0 and guess*e1 < 0
        print(f"Z mod P={r}, xi={xi}, k in [{l},{u}): "
              f"old={e0}, averaged={e1}, constant-ratio={guess}")
    print("PASS both real endpoint atoms and seven high classes per row")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path)
    args = parser.parse_args()
    if args.source_dir is not None:
        authenticate(args.source_dir)
    check()
