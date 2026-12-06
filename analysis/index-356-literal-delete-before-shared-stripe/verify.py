#!/usr/bin/env python3
"""Independent bounded replay of the #331 -> #356 mixed charge."""
import argparse
import ast
import json
from fractions import Fraction
from hashlib import sha1
from itertools import product
from math import gcd, lcm
from pathlib import Path

PHASE = (1, 0)
MIX = (405, 3)
PAIR = (31, 271)
BASE = (125, 125)
DOMAINS = {34: (0, 3, 7), 109: (2, 5, 7), 130: (5, 7, 8)}
NATIVE = {
    34: (131, 13, 31, 9405461468003061),
    109: (70, 22, 185, 39105236012402669),
    130: (42, 22, 185, 23045409012775412),
}
ORDERS = {11: (5, 5), 151: (25, 25), 163: (81, 3), 31: (15, 1),
          271: (15, 3), 251: (125, 25), 2251: (125, 125)}


def source_literals(text):
    return {node.targets[0].id: node.value for node in ast.parse(text).body
            if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)}


def authenticate(source_dir):
    anchors = json.loads(Path(__file__).with_name("ANCHORS.json").read_text())
    contents = {}
    for entry in anchors["sources"]:
        name = entry["source_filename"]
        data = (source_dir / name).read_bytes()
        git_blob = sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
        assert git_blob == entry["git_blob"], name
        contents[name] = data.decode()
    native = source_literals(contents["323-native67.py"])
    for key in ("BASE", "MIX", "PHASE", "PAIR"):
        assert ast.literal_eval(native[key]) == globals()[key]
    fixed = source_literals(contents["356-lift75.py"])
    assert ast.literal_eval(fixed["NATIVE"]) == NATIVE
    menu = ast.literal_eval(source_literals(contents["356-verify75.py"])["MENU"])
    assert all(domain in menu[r] for r, domain in DOMAINS.items())
    print(f"Authenticated {len(contents)} source blobs")


def order(base, p):
    return next(j for j in range(1, p) if pow(base, j, p) == 1)


def axis(p, period, start, step):
    value, ratio = pow(start, step[0], p), pow(start, step[1], p)
    powers = []
    for _ in range(period):
        powers.append(value)
        value = value * ratio % p
    return powers


def row(p, target):
    nx, ny = ORDERS[p]
    xs = axis(p, nx, 3, (PHASE[0], 2))
    ys = axis(p, ny, 5, (PHASE[1], 18))
    return lambda x, y: (xs[x % nx] + ys[y % ny]) % p == target


def stripe_count(cells):
    return tuple(sum(x % 5 == stripe for x, _ in cells) for stripe in range(5))


def guard_profile(width, specifications):
    masks = [row(p, t) for p, t in specifications]
    assert all(width % n == 0 for p, _ in specifications for n in ORDERS[p])
    return stripe_count([(x, y) for x, y in product(range(width), repeat=2)
                         if not any(mask(x, y) for mask in masks)])


def rectangle_check(width, domain, specifications, deleted_target, pair_targets):
    # Direct physical-coordinate loop. No weighted stripes or gcd join.
    nx, ny = lcm(MIX[0], width), lcm(MIX[1], width)
    conditions = specifications + ((163, deleted_target),) + tuple(zip(PAIR, pair_targets))
    xs = [[pow(3, 1 + 2*x, p) for x in range(nx)] for p, _ in conditions]
    ys = [[(pow(5, 18*y, p) - t) % p for y in range(ny)] for p, t in conditions]
    ps = [p for p, _ in conditions]
    total, pre, post = 0, 0, 0
    ng = len(specifications)
    for x in range(nx):
        if x % 9 not in domain:
            continue
        targets = [(-z[x]) % p for z, p in zip(xs, ps)]
        for y in range(ny):
            total += 1
            if ys[-2][y] != targets[-2] and ys[-1][y] != targets[-1]:
                continue
            if any(ys[i][y] == targets[i] for i in range(ng)):
                continue
            pre += 1
            post += ys[ng][y] != targets[ng]
    return total, pre, post


def check():
    assert {p: (order(9, p), order(pow(5, 18, p), p)) for p in ORDERS} == ORDERS
    assert all(all(size % n == 0 for size, n in zip(MIX, ORDERS[p]))
               for p in (163, *PAIR))
    assert (gcd(25, MIX[0]), gcd(25, MIX[1])) == (5, 1)
    assert (gcd(BASE[0], MIX[0]), gcd(BASE[1], MIX[1])) == (5, 1)
    two = ((11, 10), (151, 0))
    four = two + ((251, 209), (2251, 0))
    by_width = {25: (two, (120, 95, 95, 95, 120)),
                125: (four, (2960, 2345, 2345, 2345, 2955))}
    for width, (specifications, expected) in by_width.items():
        assert guard_profile(width, specifications) == expected
        print(f"guard {width}: {expected}")
    for r, domain in DOMAINS.items():
        t, u, v, representative = NATIVE[r]
        assert tuple(representative % p for p in (11, 151, 163, 31, 271, 251, 2251, 133)) == (
            10, 0, t, u, v, 209, 0, r)
        assert len(set(domain)) == 3 and 4 not in domain
        assert all(pow(5, 18, p) == 1 for p in (7, 19))
        assert all((pow(3, 1+2*x, p) + 1 - representative) % p
                   for x in domain for p in (7, 19))
        cells = [(x, y) for x, y in product(range(MIX[0]), range(MIX[1])) if x % 9 in domain]
        row31, row271, row163 = row(31, u), row(271, v), row(163, t)
        raw = [c for c in cells if row31(*c) or row271(*c)]
        retained = [c for c in raw if not row163(*c)]
        before, after = stripe_count(raw), stripe_count(retained)
        discarded = stripe_count([c for c in cells if row163(*c)])
        assert len(cells) == 405 and before == (18, 18, 0, 0, 54)
        assert after == ((18, 18, 0, 0, 53) if r == 34 else (18, 17, 0, 0, 52))
        assert discarded == ((1,) * 5 if r == 34 else (2,) * 5)
        print(f"native {r}: deleted={discarded} raw={before} retained={after}")
        for width, (specifications, live) in by_width.items():
            ncells = len(cells) * width**2 // 5
            pre = sum(a*b for a, b in zip(live, before))
            post = sum(a*b for a, b in zip(live, after))
            assert rectangle_check(width, domain, specifications, t, (u, v)) == (ncells, pre, post)
            actual = Fraction(post, ncells)
            independent_stripe = Fraction(sum(live)*sum(after), width**2 * len(cells))
            independent_deletion = Fraction(pre, ncells) * (1 - Fraction(sum(discarded), len(cells)))
            assert post == ({34: 10230, 109: 10015, 130: 10015} if width == 25
                            else {34: 252105, 109: 246805, 130: 246805})[r]
            assert actual > independent_stripe
            assert (actual > independent_deletion) == (r == 34)
            print(f"  {width}: rectangle={post}/{ncells}, actual={actual}, "
                  f"stripe_undercharge={actual-independent_stripe}, "
                  f"signed_deletion_error={actual-independent_deletion}")
    print("PASS bounded mixed-charge controls")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-dir", type=Path)
    args = parser.parse_args()
    if args.source_dir is not None:
        authenticate(args.source_dir)
    check()
