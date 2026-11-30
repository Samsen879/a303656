#!/usr/bin/env python3
"""Standalone native pencil refinement, allowing every nonzero coefficient ratio.

The only native input beyond orders and phase eligibility is concurrence of
zero lines in physical exponent coordinates. No 17th-power coefficient test
is used. Every integer calculation below is exact and standard-library only.
"""
from collections import Counter
from itertools import combinations
from math import isqrt, lcm
import json
import time

ROWS = {
    103: [17, 17], 239: [119, 119], 307: [17, 17], 443: [221, 221],
    919: [153, 51], 1123: [561, 187], 1327: [663, 221], 1531: [85, 85],
    1667: [833, 833], 1871: [17, 935], 2143: [1071, 119],
    2551: [75, 425], 3571: [1785, 595], 4591: [135, 17],
    4999: [2499, 119], 6427: [3213, 17], 8263: [4131, 27],
    9283: [4641, 119], 10099: [5049, 561], 10711: [5355, 595],
    16831: [2805, 935], 17851: [1785, 425], 19891: [9945, 221],
    23563: [1309, 1309], 27847: [4641, 221], 28051: [4675, 4675],
    33151: [16575, 5525], 35803: [5967, 663],
}


def order(a, p):
    x, n = a % p, 1
    while x != 1:
        x, n = x * a % p, n + 1
    return n


def orbit(a, p):
    answer, x = [], 1
    while not answer or x != 1:
        answer.append(x)
        x = x * a % p
    return answer


def all_unit_capacity(points, p):
    # Every multiplicity >=2 forces the ratio t to arise from one pair.
    candidates = {1}
    for i, (x, y) in enumerate(points):
        for xx, yy in points[i + 1:]:
            if y != yy:
                t = (xx - x) * pow(y - yy, -1, p) % p
                if t:
                    candidates.add(t)
    best = 1
    for t in candidates:
        counts = Counter((x + t * y) % p for x, y in points)
        best = max(best, max((v for u, v in counts.items() if u), default=0))
    return best


start = time.monotonic()
data, single = [], []
for p, (A, B) in ROWS.items():
    assert p % 4 == 3 and all(p % d for d in range(2, isqrt(p) + 1))
    assert [order(9, p), order(pow(5, 18, p), p)] == [A, B]
    if A % 17 or B % 17:
        single.append((p, "x" if A % 17 == 0 else "y"))
        continue
    o3, o5 = order(3, p), order(5, p)
    assert o3 % 289 and o5 % 289
    alpha = pow(3, (o3 // 17) * pow(o3 // 17, -1, 17), p)
    beta = pow(5, (o5 // 17) * pow(o5 // 17, -1, 17), p)
    H = orbit(alpha, p)
    assert len(H) == 17 and beta in H
    direction = H.index(beta)
    ids, label = {}, 0
    for a in range(1, p):
        if a not in ids:
            for h in H:
                ids[a * h % p] = label
            label += 1
    m = max(Counter((ids[u], ids[(1 - u) % p]) for u in range(2, p)).values())
    eligibility = []
    for c in range(2):
        for d in range(18):
            ratio = -pow(5, d, p) * pow(pow(3, c, p), -1, p) % p
            eligibility.append(pow(ratio, lcm(A, B), p) == 1)
    points = [(pow(alpha, r * v % 17, p), pow(beta, v, p))
              for r in (5, 11) for v in range(1, 17)]
    assert len(set(points)) == 32
    cap = all_unit_capacity(points, p)
    data.append({"p": p, "r": direction, "global_m": m,
                 "all_unit_restricted_m": cap, "eligible": eligibility})

assert single == [(2551, "y"), (4591, "y"), (8263, "x")]
assert len(data) == 25 and sum(r["global_m"] for r in data) == 67
phases = []
for c in range(2):
    for d in range(18):
        cost = {}
        for row in data:
            if row["eligible"][18 * c + d]:
                r = row["r"]
                cost[r] = min(cost.get(r, 100), row["global_m"])
        upper = 49 + 67 + sum(max(0, 15 - m) for m in cost.values())
        phases.append({"phase": [c, d], "upper": upper, "cost": cost})
assert [(r["phase"], r["upper"]) for r in phases if r["upper"] >= 289] == [([1, 0], 291)]
exceptional = next(r for r in phases if r["phase"] == [1, 0])
cost = exceptional["cost"]
assert set(range(1, 17)) - set(cost) == {5, 11}
assert 291 - min(15 - m for m in cost.values()) == 282
assert 67 - sum(cost.values()) == 32

# Enumerate the actual axis geometry independently, including padded lines.
D = set(cost)
pencil = {(r * v % 17, v) for r in D for v in range(17)}
assert len(pencil) == 225
holes = Counter()
dangerous = []
for x in range(17):
    for ys in combinations(range(17), 2):
        uncovered = {(u, v) for u in range(17) for v in range(17)
                     if (u, v) not in pencil and u != x and v not in ys}
        holes[len(uncovered)] += 1
        if len(uncovered) <= 32:
            assert x == 0 and 0 in ys and len(uncovered) == 30
            assert uncovered <= {(r * v % 17, v) for r in (5, 11) for v in range(1, 17)}
            dangerous.append((x, ys))
assert dict(holes) == {30: 16, 44: 152, 43: 224, 55: 1456, 56: 448, 57: 16}
restricted_cost = {}
for row in data:
    if row["eligible"][18]:
        r = row["r"]
        restricted_cost[r] = min(restricted_cost.get(r, 100), row["all_unit_restricted_m"])
remaining = sum(r["all_unit_restricted_m"] for r in data) - sum(restricted_cost.values())
assert remaining == 28 and 30 - remaining == 2
assert min(289 - r["upper"] for r in phases if r["phase"] != [1, 0]) == 9

# A cover is possible for an actually different line configuration.
parallel_cover = {(u, v) for x in range(17) for u, v in ((x, y) for y in range(17))}
assert len(parallel_cover) == 289
out = {"status": "PASS", "block_rows": list(ROWS), "row_data": data,
       "exceptional_phase": [1, 0], "ordinary_phase_min_survivors": 9,
       "omitted_direction_upper": 282, "global_remaining_capacity": 32,
       "axis_holes_histogram": dict(holes), "dangerous_axis_holes": 30,
       "all_unit_remaining_capacity": 28, "all_phase_survivors_lower": 2,
       "total": 289, "artificial_parallel_line_cover": len(parallel_cover),
       "seconds": time.monotonic() - start,
       "scope": "Every coefficient ratio t is allowed for nonzero rows; no power or phase-coset restriction."}
print(json.dumps(out, indent=2))
