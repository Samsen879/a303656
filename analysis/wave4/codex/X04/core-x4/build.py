"""Construct one target in the widest shift-free gap of a single dyadic interval."""
from bisect import bisect_left, bisect_right
from heapq import heappop, heappush
import json
from math import gcd, isqrt
from pathlib import Path

X = 2**1200
M = 1802509632
T = 3**23 + 5**10
BASE_A, BASE_B = 2999277057, 13524230097
K = 32


def powers(base, limit):
    terms = [1]
    while terms[-1]*base <= limit:
        terms.append(terms[-1]*base)
    return terms


def widest_gap(threes, fives):
    cuts = {X, 2*X}
    for a in threes:
        lo = bisect_left(fives, X-a)
        hi = bisect_right(fives, 2*X-a)
        cuts.update(a+b for b in fives[lo:hi])
    cuts = sorted(cuts)
    return max(zip(cuts, cuts[1:]), key=lambda gap: gap[1]-gap[0])


def top_shifts(limit, threes, fives):
    heap = []
    for c, a in enumerate(threes):
        d = bisect_right(fives, limit-a)-1
        if d >= 0:
            heappush(heap, (-a-fives[d], c, d))
    tops = []
    while len(tops) < K:
        negative, c, d = heappop(heap)
        s = -negative
        if not tops or s != tops[-1][0]:
            tops.append((s, c, d))
        if d:
            heappush(heap, (-threes[c]-fives[d-1], c, d-1))
    return tops


def is_prime(p):
    return p >= 2 and all(p % q for q in range(2, isqrt(p)+1))


def norm_mod_square(u, p):
    squares = {b*b % p: b for b in range(p)}
    for a in range(p):
        b = squares.get((u-a*a) % p)
        if b is not None:
            if a == 0:
                a, b = b, a
            delta = (u-a*a-b*b)//p
            return a+p*(delta*pow(2*a, -1, p) % p), b
    raise AssertionError("unit without a two-square lift")


def main():
    threes, fives = powers(3, 2*X), powers(5, 2*X)
    left, right = widest_gap(threes, fives)
    tops = top_shifts(left, threes, fives)
    assert tops[-1][0] > T
    aa, bb, modulus = BASE_A % M, BASE_B % M, M
    witnesses = []
    for s, c, d in tops:
        p = next(p for p in range(3, 10001, 4)
                 if gcd(p, modulus*(s-T)) == 1 and is_prime(p))
        u, v = norm_mod_square(s+p-T, p)
        q = p*p
        inverse = pow(modulus, -1, q)
        aa += modulus*((u-aa)*inverse % q)
        bb += modulus*((v-bb)*inverse % q)
        modulus *= q
        witnesses.append({"c": c, "d": d, "p": p})

    need = max(0, left+1-T-bb*bb)
    root = isqrt(need)
    root += root*root < need
    a = aa+modulus*max(0, (root-aa+modulus-1)//modulus)
    n = T+a*a+bb*bb
    assert left < n < right
    assert n % M == 1646879206
    result = {"n": n, "a": a, "b": bb, "c": 23, "d": 10,
              "left": left, "right": right, "modulus": modulus,
              "top_failures": witnesses}
    Path(__file__).with_name("certificate.json").write_text(json.dumps(result, indent=2)+"\n")
    print(f"constructed 1 target; digits={len(str(n))}; CRT bits={modulus.bit_length()}; "
          f"gap bits={(right-left).bit_length()}")


if __name__ == "__main__":
    main()
