#!/usr/bin/env python3
"""Bounded #356 replay on its six literal corner-130 repair states."""

import argparse
from collections import Counter
from fractions import Fraction
from hashlib import sha1, sha256
from itertools import product
import json
from math import lcm
from pathlib import Path

PHASE = (1, 0)
DOMAIN = (5, 7, 8)
TARGET = 130
MODULI = (11, 151, 163, 31, 271)
REPAIRS = (13, 42, 48, 70, 148, 154)
MAX_PAIR = (22, 185)


def label(p, x, y):
    c, d = PHASE
    return (pow(3,c+2*x,p)+pow(5,d+18*y,p)) % p


def order(base, p):
    return next(k for k in range(1,p) if pow(base,k,p) == 1)


def census(first_period, second_period, weights=None):
    c,d = PHASE
    first = [[pow(3,c+2*x,p) for x in range(first_period)] for p in MODULI]
    second = [[pow(5,d+18*y,p) for y in range(second_period)] for p in MODULI]
    guard_counts = Counter()
    triples = Counter()
    for x in range(first_period):
        if x % 9 not in DOMAIN:
            continue
        if weights is None:
            for y in range(second_period):
                i,j,t,a,b = ((u[x]+v[y]) % p for u,v,p in zip(first,second,MODULI))
                guard_counts[t] += 1
                if i != 10 and j != 0:
                    triples[t,a,b] += 1
        else:
            for y in range(second_period):
                t,a,b = ((u[x]+v[y]) % p
                         for u,v,p in zip(first[2:],second[2:],MODULI[2:]))
                guard_counts[t] += 1
                triples[t,a,b] += weights[x % 5]
    return guard_counts, triples


def literal_integer(t):
    # A single integer can name the complete joined target assignment.
    mods = (133,11,151,163,31,271,251,2251)
    wants = (130,10,0,t,22,185,209,0)
    value, period = 0,1
    for p,r in zip(mods,wants):
        value += period*((r-value)*pow(period,-1,p) % p)
        period *= p
    assert 0 <= value < period and tuple(value%p for p in mods) == wants
    return value


def exclude_row(triples, t):
    individual_left, individual_right, joint = Counter(), Counter(), Counter()
    for (u,a,b),value in triples.items():
        if t != u:
            individual_left[a] += value
            individual_right[b] += value
            joint[a,b] += value
    return individual_left, individual_right, joint


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, help="verify downloaded bytes in ROOT/<commit>/<path>")
    args = parser.parse_args()
    evidence = json.loads(Path(__file__).with_name("A303656_Wave472_pins.json").read_text())
    pins = evidence["sources"]
    assert len(pins) == len({(x["commit"],x["path"]) for x in pins}) == 16
    assert {x["commit"] for x in pins if x["pr"]==354} == {"519b3caee89cce43eab4feebffeccdcc75f5bcd3"}
    if args.source_root is not None:
        for pin in pins:
            raw = (args.source_root/pin["commit"]/pin["path"]).read_bytes()
            assert len(raw) == pin["bytes"]
            assert sha256(raw).hexdigest() == pin["sha256"]
            header = f"blob {len(raw)}".encode()+bytes([0])
            assert sha1(header+raw).hexdigest() == pin["git_blob"]

    legal = tuple(x for x in range(9)
                  if label(7,x,0) != TARGET % 7 and label(19,x,0) != TARGET % 19)
    assert legal == (1,4,5,7,8)
    assert set(DOMAIN) <= set(legal) - {4}
    axes = [(order(9,p),order(pow(5,18,p),p)) for p in MODULI]
    assert axes == [(5,5),(25,25),(81,3),(15,1),(15,3)]
    full_period = lcm(9,*(a for a,b in axes)),lcm(*(b for a,b in axes))
    mix = lcm(9,*(a for a,b in axes[2:])),lcm(*(b for a,b in axes[2:]))
    assert full_period == (2025,75) and mix == (405,3)
    denominator = full_period[0]*full_period[1]*len(DOMAIN)//9
    assert denominator == 50625
    counts, joint_cells = census(*full_period)
    stripe_weights = [
        sum(label(11,x,y) != 10 and label(151,x,y) != 0
            for x in range(r,125,5) for y in range(125))
        for r in range(5)
    ]
    assert stripe_weights == [3000,2375,2375,2375,3000]
    mixed_counts, weighted_cells = census(*mix,stripe_weights)
    assert counts == Counter({t:n*125 for t,n in mixed_counts.items()})
    assert weighted_cells == Counter({cell:25*n for cell,n in joint_cells.items() if n})
    assert max(counts.values()) == 1250 and sum(joint_cells.values()) == 42525
    assert literal_integer(42) == 23045409012775412

    p_slots = tuple((x,y) for x,y in product(range(15),range(3))
                    if label(31,x,y) == MAX_PAIR[0])
    q_slots = tuple((x,y) for x,y in product(range(15),range(3))
                    if label(271,x,y) == MAX_PAIR[1])
    assert p_slots == ((14,0),(14,1),(14,2))
    assert q_slots == ((5,0),(11,1))
    assert not set(p_slots) & set(q_slots)

    print("Phase (1,0), target 130: legal (1,4,5,7,8), selected (5,7,8), extra ban x=4 mod 9.")
    print("Common rectangle 2025 x 75, domain denominator 50625, weighted mixed grid 405 x 3 agrees.")
    print("Literal (22,185) pair: row 31 x=14 mod 15, row 271 lifts (5,0),(11,1); overlap zero.")
    for t in REPAIRS:
        left,right,joint = exclude_row(joint_cells,t)
        survivors = sum(left.values())
        assert survivors == sum(right.values()) == 41475
        cap_hit = 10015 if t in (42,48,70) else 9990
        cells = product(range(31),range(271))
        scores = {(a,b):left[a]+right[b]-joint[a,b] for a,b in cells}
        assert max(scores.values()) == cap_hit
        assert [k for k,n in scores.items() if n == cap_hit] == [MAX_PAIR]
        a,b = MAX_PAIR
        assert (left[a],right[b],joint[a,b]) == (6240,cap_hit-6240,0)
        assert counts[t] == 1250
        cap = Fraction(cap_hit,denominator)
        # Use the actual same-mask marginals, then falsely assume independence.
        independent = max(Fraction((left[i]+right[j])*survivors-left[i]*right[j],
                                   survivors*denominator) for i,j in scores)
        rebate = cap-independent
        assert rebate == (Fraction(62816,5599125) if cap_hit == 10015 else Fraction(832,74655))
        actual_target = literal_integer(t)
        print(f"t={t:3}: delta=0 cap={cap} pair=(22,185) independence misses {rebate} n={actual_target}")


if __name__ == "__main__":
    main()
