"""Regenerate the finite D13 (1,17) route incidence without running archived code."""
from argparse import ArgumentParser
from ast import literal_eval
from functools import cache
from hashlib import sha256
from io import BytesIO
from itertools import combinations_with_replacement
import json
from math import gcd, isqrt, prod
from pathlib import Path
import re
from zipfile import ZipFile


PINS = json.loads(Path(__file__).with_name("SOURCE-PINS.json").read_bytes())


def require(condition, label):
    if not condition:
        raise ValueError(label)


def digest(raw):
    return sha256(raw).hexdigest()


def pinned(raw, expected, label):
    require(digest(raw) == expected, f"{label}: SHA-256 mismatch")
    return raw


def member(raw, name):
    with ZipFile(BytesIO(raw)) as z:
        require(z.namelist().count(name) == 1, f"{name}: absent or ambiguous ZIP member")
        return z.read(name)


def raw_members(path):
    entry = PINS["raw"]
    raw = pinned(path.read_bytes(), entry["sha256"], path.name)
    return {name: pinned(member(raw, name), h, name) for name, h in entry["members"].items()}


def nested(root, path):
    for name in path:
        root = member(root, name)
    return root


def decoded_ancestry(path):
    entry = PINS["ancestry"]
    raw = pinned(path.read_bytes(), entry["sha256"], path.name)
    return {label: pinned(nested(raw, spec["path"]), spec["sha256"], label)
            for label, spec in entry["members"].items()}


def literal_direct(source, pattern):
    m = re.search(pattern, source.decode(), flags=re.MULTILINE)
    require(m is not None, f"absent pinned literal {pattern}")
    return tuple(map(int, m.groups()))


@cache
def cyclotomic3(n):
    # Independently evaluate 3^n - 1 = product of Phi_d(3), d | n.
    divisors = {d for i in range(1, isqrt(n) + 1) if n % i == 0 for d in (i, n // i)}
    value, remainder = divmod(3**n - 1, prod(cyclotomic3(d) for d in divisors if d < n))
    require(remainder == 0, "inexact cyclotomic division")
    return value


def gate_inputs(old, anchors):
    big_exp, g_exp = literal_direct(old["top_source"], r"^B, C = 3\*\*(\d+), 3\*\*(\d+)$")
    big_b, g = 3**big_exp, 3**g_exp
    norm_a, stock_full = (big_b - g) // 2, (big_b + g) // 2

    # Evaluate only the literal first anchor and check its archived commitment.
    f = json.loads(old["axes"])[0]
    az = int(f["a_hex"], 16)
    dz = f["q"] * 3**f["ell"] * prod(cyclotomic3(j) for j in f["J"])
    bz, rem_a = divmod(norm_a, az)
    tz, rem_d = divmod(stock_full, dz)
    require(rem_a == rem_d == 0, "anchor divisor mismatch")
    left, right = bz - 13 * az, tz - 13 * dz
    x, rem_x = divmod(3 * left + 2 * right, 26)
    y, rem_y = divmod(3 * right - 2 * left, 26)
    require(rem_x == rem_y == 0, "anchor coordinates are nonintegral")
    u_anchor = big_b + 2 * (x*x + y*y)
    require(digest(format(u_anchor, "x").encode()) == f["expected_U_hex_sha256"]
            and u_anchor % 2**32 == anchors[0], "first anchor commitment mismatch")
    sigma = 26 * (u_anchor - big_b)

    powers = [int(p, 16)**e for p, e in literal_eval(old["compact_stock"].decode())]
    n0 = stock_full // g
    require(len(powers) == 37 and prod(powers) == n0, "original stock product mismatch")
    h = powers[34] * powers[36]
    q, = literal_direct(old["mixed_source"], r"^q=(\d+)$")
    _, p3 = literal_direct(old["mixed_source"], r"^p2,p3=(\d+),(\d+)$")
    lo_e, hi_e = literal_direct(old["weighted_source"], r"^assert ez==\((\d+),\s*(\d+)\)$")
    return g, n0 // h, h, norm_a, sigma, q, p3, lo_e, hi_e


def gates_for(params, e):
    g, n, h, a, sigma = params
    gates, decoded = {}, []
    for p in (7, 11, 13, 17, 19):
        require(gcd(e, p) == 1, f"the original (1,17) denominator is not a unit at {p}")
        c = g * n * pow(e, -1, p) % p
        d, l, r = (13 * h * e) % p, sigma % p, (sigma + 52 * a) % p
        squares = {(t * t) % p for t in range(p)}
        accepted, inverses = [], []
        for u in range(1, p):
            inv = pow(u, -1, p)
            inverses.append(inv)
            t = (c * inv - d * u) % p
            left, right = (l - t*t) % p, (r - t*t) % p
            if left in squares and right in squares:
                accepted.append(u)
        gates[p] = set(accepted)
        decoded.append((p, c, d, l, r, inverses, accepted))
    return gates, decoded


def route_table(stock_orders, threshold):
    floor = {i: 1 + order * ((threshold + order - 2) // order)
             for i, order in stock_orders}
    orders = dict(stock_orders)
    keys = sorted(orders)
    return [([i], orders[i], floor[i]) for i in keys] + [
        ([i, j], gcd(orders[i], orders[j]), floor[i] * floor[j])
        for i, j in combinations_with_replacement(keys, 2)]


def signed_window(row, phase, e, lo_e, hi_e, h, sigma):
    sign = row["key"][1]
    require(row["key"] == [1, 17], "wrong signed rank row")
    m = 3**(2*phase + 1)
    stride = 32*m
    slope = (13*h) % m
    target = (sigma - 3**(2*phase)) * pow(slope*slope, -1, m) % m

    # Lift by testing the three children at each level instead of a Newton step.
    root = sign % 3
    power = 3
    require(root*root % power == target % power, "wrong initial signed root")
    while power < m:
        roots = [root + digit*power for digit in range(3)
                 if (root + digit*power)**2 % (3*power) == target % (3*power)]
        require(len(roots) == 1, "signed root does not lift uniquely")
        root, = roots
        power *= 3
    e_class = root + m*((sign - root)*pow(m, -1, 32) % 32)
    require(e_class % 96 == sign, "wrong physical sign class")
    u_class = e_class * pow(e, -1, stride) % stride
    lo_u, hi_u = (lo_e+e-1)//e, hi_e//e
    first_u = lo_u + (u_class - lo_u) % stride
    size = (hi_u-first_u)//stride + 1
    require(size > 0 and row["physical"] == [lo_u, hi_u]
            and row["native"] == [first_u, stride, size], "signed physical rank mismatch")
    last_u = first_u + stride*(size-1)
    require(e*(first_u-stride) < lo_e <= e*first_u <= e*last_u <= hi_e < e*(last_u+stride),
            "signed physical endpoint/neighbor mismatch")
    require(all(x % 96 == sign and (sigma - (slope*x)**2) % m == 3**(2*phase)
                for x in (e*first_u, e*last_u)), "endpoint phase or sign mismatch")
    return {
        "phase": phase, "signClass": sign, "factorE": e, "lowE": lo_e, "highE": hi_e,
        "phaseMod": m, "phaseSlope": slope, "phaseSigma": sigma % m, "phaseTarget": target,
        "phaseRoot": root, "eClass": e_class, "uClass": u_class,
        "expectedPrevE": e*(first_u-stride), "expectedFirstE": e*first_u,
        "expectedLastE": e*last_u, "expectedNextE": e*(last_u+stride),
        "clipWidth": row["clip_width"], "expectedClips": row["clips"],
    }


def projection(row, routes, gates):
    a, b, n = row["native"]
    lo, hi = row["physical"]
    require(lo <= a <= a + b*(n-1) <= hi < a+b*n and a < lo+b, "native interval mismatch")
    require(323323 < n and all(floor < lo and b*323 % mod == 0 for _, mod, floor in routes),
            "projection period or floor is invalid")

    def passes(x, primes):
        u = a + b*x
        return all(u % p in gates[p] for p in primes)

    residues = range(323)
    active = [r for r in residues if passes(r, (17, 19))]
    rows = [[r for r in active if (a+b*r) % mod == 1] for _, mod, _ in routes]
    live = sorted({r for rr in rows for r in rr})

    # Direct scan of exactly one finite prefix period, with no native index scan.
    fiber = {r: [] for r in live}
    for x in range(323323):
        if passes(x, (7, 11, 13, 17, 19)):
            t, r = divmod(x, 323)
            if r in fiber:
                fiber[r].append(t)
    require(all(fiber.values()), "a compatible lane lacks an early lift")
    union = [(edge, rr) for (edge, _, _), rr in zip(routes, rows) if rr]
    require([edge for edge, _ in union] == row["cover"]["edges"], "stock edge projection mismatch")
    require(all(set(edge) & set(row["cover"]["blocks"]) for edge, _ in union), "published cover misses edge")
    return rows, [(r, r + 323*fiber[r][0]) for r in live], list(fiber.items())


def lean_list(xs):
    return "[" + ", ".join(lean_list(x) if isinstance(x, (tuple, list)) else str(x) for x in xs) + "]"


def emit(row, stock, orders, threshold, rules, decoded_gates, incidence, witnesses, fibers, signed):
    print("-- Generated by pinned read-only route extraction.\nimport RouteKernel\n")
    print("namespace NativeD13Sign17\n\nopen RouteKernel\n")
    print("def stock : List StockCover.Block := [")
    print(",\n".join(f"  ⟨{i}, 0x{value}⟩" for i, value in stock))
    print("]\n")
    print("def orders : List (Nat × Nat) := [" + ", ".join(f"({i}, {m})" for i,m in orders) + "]")
    for name, val in zip(("firstU", "stepU", "nativeSize", "lowU", "highU", "primeFloor"),
                         (*row["native"], *row["physical"], threshold)):
        print(f"def {name} : Nat := {val}")
    for name, val in signed.items():
        print(f"def {name} : Nat := {val}")
    print("def gates : List Gate := [")
    print(",\n".join("  ⟨" + ", ".join(map(str, g[:-2])) + ", " + lean_list(g[-2]) + "⟩" for g in decoded_gates))
    print("]\n")
    print(f"def expectedGates : List (List Nat) := {lean_list([g[-1] for g in decoded_gates])}")
    print("def expectedRoutes : List Route := [")
    print(",\n".join(f"  ⟨{lean_list(ids)}, {m}, {floor}⟩" for ids,m,floor in rules))
    print("]\n")
    print(f"def expectedIncidence : List (List Nat) := {lean_list(incidence)}")
    print("def earlyWitnesses : List (Nat × Nat) := ["
          + ", ".join(f"({r}, {x})" for r,x in witnesses) + "]")
    print("def expectedFibers : List (Nat × List Nat) := [")
    print(",\n".join(f"  ({r}, {lean_list(ks)})" for r,ks in fibers))
    print("]")
    print(f"def expectedEdges : List (List Nat) := {lean_list(row['cover']['edges'])}")
    print(f"def selected : List Nat := {lean_list(row['cover']['blocks'])}")
    print(f"def stockBits : Nat := {row['cover']['modulus_bits']}\n")
    print("end NativeD13Sign17")


def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("raw", type=Path)
    p.add_argument("ancestry", type=Path)
    args = p.parse_args()
    raw, old = raw_members(args.raw), decoded_ancestry(args.ancestry)
    require(PINS["ancestry"]["sha256"].encode() in raw["PUBLIC_INPUTS.txt"], "missing upstream pin")
    rank = json.loads(raw["rank.json"])
    plan = json.loads(raw["evidence/main_plan.json"])
    shared = [r for r in rank["windows"] if r["key"] == PINS["shared_stock_plan_key"]]
    target = [r for r in rank["windows"] if r["key"] == PINS["rank_key"]]
    require(rank["phase"] == plan["phase"] == PINS["rank_phase"] and len(target) == len(shared) == 1
            and shared == plan["whole_windows"]
            and plan["rank_sha256"] == digest(raw["rank.json"]), "wrong original rank row or stock plan")
    row = target[0]
    stock = json.loads(raw["evidence/main/stocks.json"])
    require(len(stock) == len(plan["stock_blocks"]), "wrong stock length")
    for (i, value), (j, order, bits, h) in zip(stock, plan["stock_blocks"]):
        require(i == j and order > 0 and int(value, 16).bit_length() == bits
                and digest(value.encode()) == h, "stock ID, order or byte pin mismatch")
    orders = [(i, order) for i, order, _, _ in plan["stock_blocks"]]
    g,n,h,a,sigma,q,p3,lo_e,hi_e = gate_inputs(old, rank["anchors"])
    e = q*p3
    signed = signed_window(row, rank["phase"], e, lo_e, hi_e, h, sigma)
    threshold = isqrt(isqrt(hi_e // q)) + 1
    rules = route_table(orders, threshold)
    require(len(rules) == 27, "wrong number of routes")
    gates, decoded = gates_for((g,n,h,a,sigma), e)
    rows, witnesses, fibers = projection(row, rules, gates)
    emit(row, stock, orders, threshold, rules, decoded, rows, witnesses, fibers, signed)


if __name__ == "__main__":
    main()
