#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/trees.py"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product
from math import prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "wave4" / "tools"))
import fibrekit as fk

PRIMES = (7, 11, 31, 43, 71, 211)
Q = (3, 5, 7)
N = prod(Q)
SIZES = [q*q for q in Q]
SUP = [sum(1 << Q.index(q) for q in fk.support(p)) for p in PRIMES]
# For each CRT digit precompute its contribution to a,b.
PART = [[(v//q * (N//q) * pow(N//q, -1, q),
          v % q * (N//q) * pow(N//q, -1, q)) for v in range(q*q)] for q in Q]
STATS = ("trueP", "positiveP", "trueH", "addH", "hitsH", "J", "pairsH", "covered")
ZERO = (F(0),)*len(STATS)


def vector_sum(vectors):
    return tuple(sum(col, F(0)) for col in zip(*vectors))


def positions(state):
    a = b = 0
    for j, digit in enumerate(state):
        if digit >= 0:
            u, v = PART[j][digit]
            a, b = a+u, b+v
    return a % N, b % N


def raw(c, z):
    data = [(h, g, set(fk.fibre(p, c, Z)))
            for p, Z in zip(PRIMES, z) for h, g in (fk.periods(p),)]
    for h, g, _ in data:
        assert N % h == N % g == 0
    masks = {}
    for state in product(*(range(d) for d in SIZES)):
        a, b = positions(state)
        masks[state] = sum(1 << j for j, (h, g, pts) in enumerate(data)
                           if (a % h, b % g) in pts)
    assert len(set(map(positions, masks))) == N**2
    U = F(fk.uncovered(c, dict(zip(PRIMES, z))), N*N)
    W = sum(F(len(pts), h*g) for h, g, pts in data)
    assert F(list(masks.values()).count(0), N*N) == U
    return masks, U, W


def solve(masks, U, W, delta, fixed_root=None):
    # For each possible revealed set and last digit,
    # assign exactly the labels whose final support digit was read.
    assigned = {(i, prior): sum(1 << j for j, s in enumerate(SUP)
                                if s & (1 << i) and s & ~(prior | (1 << i)) == 0)
                for i in range(3) for prior in range(8) if not prior >> i & 1}

    @lru_cache(None)
    def node(state, i):
        prior = sum(1 << j for j, v in enumerate(state) if v >= 0)
        step = assigned[i, prior]
        m = SIZES[i]
        kids = tuple(state[:i]+(val,)+state[i+1:] for val in range(m))
        hit = [(masks[tuple(max(0, d) for d in sub)] & step).bit_count()
               for sub in kids]
        T = F(sum(hit), m)
        A = F(sum(t > 0 for t in hit), m)
        B = max(F(0), (A-delta)/(1-delta))
        weight = [B/(m*A) if h else (1-B)/(m*(1-A)) for h in hit]
        assert sum(weight) == 1
        C = A*A/(4*delta*(1-delta))
        assert B <= C and A <= T
        cost = (C, B, A*A, T*T, T, A, F(sum(h*(h-1) for h in hit), m), F(0))
        return kids, weight, cost

    def combine(state, i, continuation):
        kids, weight, cost = node(state, i)
        if all(v >= 0 for v in kids[0]):
            # Record probability under the actual kernel of ANY hit, for all past rounds.
            return cost[:-1] + (sum(w for w, kid in zip(weight, kids) if masks[kid]),)
        out = list(cost)
        m = len(kids)
        for v, w in zip(continuation, weight):
            for j, item in enumerate(v):
                out[j] += item*w if j in (0, 1, 7) else item/m
        return tuple(out)

    @lru_cache(None)
    def fixed(state, order):
        kids, _, _ = node(state, order[0])
        return combine(state, order[0], [fixed(kid, order[1:]) for kid in kids]
                       if len(order) > 1 else ())

    def check(v):
        Qp, Bp, Qh, Ah, W0, J, P, covered = v
        assert Bp <= Qp and covered <= Bp
        assert W0 == W and J <= W and 2*(W-J) <= P
        assert W*W <= (W+P)*J and W*W <= 3*Ah and J*J <= 3*Qh
        assert Ah >= Qh and J >= 1-U

    allfixed = []
    variable = [[] for _ in range(4)]
    root = (-1,)*3
    for i in range(3):
        rest = list(permutations([j for j in range(3) if i != j]))
        kids, _, _ = node(root, i)
        for tail in rest:
            data = fixed(root, (i,)+tail)
            check(data)
            allfixed.append((data, (i,)+tail))
        for target in range(4):
            branch = [min((fixed(sub, ords)[target], k) for k, ords in enumerate(rest))[1]
                      for sub in kids]
            suffix = [fixed(sub, rest[k]) for sub, k in zip(kids, branch)]
            data = combine(root, i, suffix)
            check(data)
            variable[target].append((data, (i, sum(branch))))
    output = []
    for j in range(4):
        v, order = min(allfixed, key=lambda u: u[0][j])
        a, choices = min(variable[j], key=lambda u: u[0][j])
        assert v[j] >= a[j]
        output.append((v[j], a[j], ''.join(str(Q[ii]) for ii in order),
                       (Q[choices[0]], choices[1]), a))
    return output


def examples():
    for c in fk.CLASSES:
        zz = tuple((lambda a: a.index(max(a)))(fk.fibre_counts(p, c)) for p in PRIMES)
        yield c, zz


if __name__ == "__main__":
    strict = [0]*4
    for c, z in examples():
        masks, U, W = raw(c, z)
        print("parity", c, "targets", z, "W", W, "Haar free", U)
        for d in (F(1, 4), F(1, 2)):
            result = solve(masks, U, W, d)
            print("  delta", d)
            for j, (v, a, order, choices, stats) in enumerate(result):
                strict[j] += v > a
                print("   ", STATS[j], v, a, order, choices)
    print("strict", strict, "PASS")
