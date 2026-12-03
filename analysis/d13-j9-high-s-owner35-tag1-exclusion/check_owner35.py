#!/usr/bin/env python3
"""Exact bounded high-s inventory and owner 35, signed tag 17 stock exclusion."""
import argparse
from ast import Assign, Name, literal_eval, parse
from bisect import bisect_left, bisect_right
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile

from check_high_s import (
    ADVERSE_E, CAPS, FLOOR, HANDOFF, LOW_S, MARKS, ORDERS, SMALL, WIDE_S,
    check, exact_div, hex_sha, k_floor_ceil, phi3, pin, receiver, unpack,
)

PROOF = "5efc8aa928224b913881caca51c09f2f3ac7511492dabf8c6352fce7694b163b"
OWNER, TAG = 35, 17
PHASE = 3**19
MODULUS = 32*PHASE
ROOTS = {1: 390121420, 17: 772140047}
WHEEL = (11, 41, 47)
TESTS = (23, 31, 37, 61, 79, 89)
ALT_WHEEL = (23, 37, 61)
LATE = (17, 19)
TABLE = tuple((i, t) for i in ORDERS for t in ROOTS)


def ceil_div(n, d):
    return -(-n//d)


def pocklington_rows(caps):
    raw = pin(caps, CAPS)
    for _ in range(9):
        with ZipFile(BytesIO(raw)) as archive:
            names = [name for name in archive.namelist() if name.endswith(".zip")]
            check(len(names) == 1, "ambiguous predecessor")
            raw = archive.read(names[0])
    with ZipFile(BytesIO(raw)) as archive:
        source = pin(archive.read("verify_divisor_gap.py"), PROOF)
    definitions = [
        node.value for node in parse(source).body
        if isinstance(node, Assign) and any(
            isinstance(t, Name) and t.id == "proof_rows" for t in node.targets
        )
    ]
    check(len(definitions) == 1, "wrong archived Pocklington table")
    return literal_eval(definitions[0])


def trial_prime(n):
    return n == 2 or (n > 2 and n % 2 == 1 and
                      all(n % j for j in range(3, isqrt(n)+1, 2)))


def exact_packets(caps, stock):
    extras = [(p, 1) for values in SMALL.values() for p in values]
    packets = stock[:28] + extras
    check(len(packets) == 33 and len({p for p, _ in packets}) == 33
          and [a for _, a in packets] == [2]+[1]*32, "wrong known-stock factors")
    small = [p for p, _ in stock[:18]+extras]
    check(all(trial_prime(p) for p in small), "failed small prime check")
    proven = set(small)
    for n, *fs in pocklington_rows(caps):
        for q in fs:
            if q not in proven:
                check(q < 10**6 and trial_prime(q), "unproved Pocklington child")
                proven.add(q)
        f = prod(fs)
        check(n > 1 and len(fs) == len(set(fs)) and (n-1) % f == 0 and f*f > n
              and pow(2, n-1, n) == 1
              and all(gcd(pow(2, (n-1)//q, n)-1, n) == 1 for q in fs),
              "failed known-stock Pocklington row")
        proven.add(n)
    check(all(p in proven for p, _ in packets), "incomplete prime proof for P")
    return sorted(packets)


def bounded_products(packets, top):
    values = [1]
    for p, ex in packets:
        powers = [p**a for a in range(ex+1)]
        values = [v*q for v in values for q in powers if v*q <= top]
    return sorted(values)


def bounded_menu(packets, bottom, top):
    # Round-robin split keeps the smaller primes distributed across the lists.
    left = bounded_products(packets[::2], top)
    right = bounded_products(packets[1::2], top)
    menu = []
    for a in left:
        lo = bisect_left(right, ceil_div(bottom, a))
        hi = bisect_right(right, top//a)
        menu.extend(a*b for b in right[lo:hi])
    menu.sort()
    check(len(menu) == len(set(menu)), "duplicate divisor in the split")
    return menu


def stock_inputs(caps, handoff):
    stock, axis, bridge = unpack(caps)
    packets = exact_packets(caps, stock)
    A, g, N0, sigma = receiver(axis)
    f = [p**a for p, a in stock]
    H = f[34]*f[36]
    N = exact_div(N0, H)
    q, p2, p3 = MARKS
    F, C = q*p3, f[28]*p2
    P = prod(p**a for p, a in packets)
    raw = {i: exact_div(f[i], prod(SMALL.get(i, ()))) for i in ORDERS}
    marked = q*p2*p3
    R = {i: exact_div(v, gcd(v, marked)) for i, v in raw.items()}
    rem = prod(R.values())
    check(N0 == prod(f) and N == F*P*rem*C and prod(raw.values()) == marked*rem
          and gcd(rem, marked) == 1 and gcd(P, F*rem) == 1
          and gcd(C, F*P*rem) == 1, "wrong complementary allocation")
    for i, j in combinations(ORDERS, 2):
        check(gcd(R[i], R[j]) == 1, "overlapping reduced stock owners")
    for i, order in ORDERS.items():
        check(phi3(order) % R[i] == 0 and gcd(R[i], order) == 1,
              f"wrong cyclotomic order data for {i}")
    L0, L1 = (int(x, 16) for x in bridge["bridge"])
    lo_k = k_floor_ceil(L0, sigma, g, N0)[1]
    hi_k = k_floor_ceil(L1, sigma, g, N0)[0]
    lo_e, hi_e = ceil_div(N, hi_k), N//lo_k
    check([lo_e, hi_e] == handoff["e_inclusive"] and handoff["denominator"] == F
          and handoff["receiver_U_tag"] == 1694572635 and handoff["phase"] == 9
          and hex_sha(N) == handoff["original_N_sha256"] and handoff["prime_floor"] == FLOOR,
          "wrong fixed receiver, height, or quotient")
    check((hi_e//(F*FLOOR**2), hi_e//(F*FLOOR)) == (LOW_S, WIDE_S),
          "wrong raw bounds")
    check(g % PHASE == 0 and sigma % 3 == 1, "wrong phase constants")
    for t, r in ROOTS.items():
        check(r % 3 == t % 3 and (sigma-(13*H*r)**2) % PHASE == 3**18
              and gcd(26*H*r, 3) == 1, "wrong exact j=9 root")
    return packets, N, A, H, g, sigma, F, P, R, (lo_e, hi_e), (lo_k, hi_k)


def join(r, m, t, n):
    d = gcd(m, n)
    if (t-r) % d:
        return None
    step = m*(n//d)
    root = r+m*(((t-r)//d)*pow(m//d, -1, n//d) % (n//d))
    return root % step, step


def lane(s, E, owner, tag, height_e):
    if gcd(E, MODULUS) != 1:
        return None
    target, _ = join(ROOTS[tag], PHASE, tag % 32, 32)
    joined = join(target*pow(E, -1, MODULUS) % MODULUS, MODULUS, 1, ORDERS[owner])
    if joined is None:
        return None
    r, step = joined
    lo, hi = max(FLOOR, ceil_div(height_e[0], E)), height_e[1]//E
    check(hi < FLOOR**2, "high-s lane violates the square floor")
    first = lo+(r-lo) % step
    if first > hi:
        return None
    count = (hi-first)//step+1
    last = first+step*(count-1)
    check(first-step < lo <= first <= last <= hi < last+step
          and E*first % 96 == tag and E*first % PHASE == ROOTS[tag]
          and first % ORDERS[owner] == 1, "incorrect inclusive lane")
    return s, first, step, count


def local_read(E, p, ell, N, A, H, g, sigma):
    # For a true prime p in the lane, p is a unit modulo ell. For exact e|N
    # the quotient after removing the ell part of E is the original k.
    if p % ell == 0:
        return False
    power = 1
    v = E
    while v % ell == 0:
        v //= ell
        power *= ell
    n = exact_div(N, power)
    T = (g % ell)*(n % ell)*pow((v*p) % ell, -1, ell) - 13*(H % ell)*(E*p % ell)
    lo = (sigma-T*T) % ell
    hi = (lo+52*A) % ell
    return lo in SQUARES[ell] and hi in SQUARES[ell]


SQUARES = {ell: {r*r % ell for r in range(ell)} for ell in WHEEL+TESTS+LATE}


def index_mask(E, first, step, ell, native):
    period = ell//gcd(step, ell)
    return [j for j in range(period)
            if local_read(E, first+step*j, ell, *native)], period


def wheel_offsets(masks):
    allowed, period = [0], 1
    for values, m in masks:
        check(gcd(period,m) == 1, "wheel periods must be coprime")
        inv = pow(period, -1, m)
        allowed = [a+period*((b-a)*inv % m) for a in allowed for b in values]
        period *= m
    return sorted(allowed), period


def surviving_indices(E, first, step, count, native, wheel):
    late = [index_mask(E, first, step, ell, native) for ell in LATE]
    check(all(period == 1 for _, period in late), "owner 35 lost a forced late gate")
    if any(not entries for entries, _ in late):
        return
    masks = {ell: index_mask(E, first, step, ell, native) for ell in WHEEL+TESTS}
    allowed, period = wheel_offsets(masks[ell] for ell in wheel)
    tail = [(set(entries), stride) for ell, (entries, stride) in masks.items() if ell not in wheel]
    if any(not entries for entries, _ in tail):
        return
    for base in range(0, count, period):
        for offset in allowed:
            j = base+offset
            if j >= count:
                break
            if all(j % stride in entries for entries, stride in tail):
                yield j


def exact_read(e, N, A, H, g, sigma, lo_k, hi_k, lo_e, hi_e):
    """Used only for literal exact divisors, with integer square and sign reads."""
    k = exact_div(N, e)
    check(lo_e <= e <= hi_e and lo_k <= k <= hi_k, "wrong exact height")
    trace = g*k-13*H*e
    lo = sigma-trace*trace
    hi = lo+52*A
    check(trace > 0 and 0 < lo < hi, "wrong exact trace or radicand signs")
    roots = tuple(isqrt(x) for x in (lo, hi))
    return lo, tuple(x == r*r for x, r in zip((lo, hi), roots))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps", type=Path)
    parser.add_argument("handoff", type=Path)
    parser.add_argument("--cross-check", action="store_true", help="require per-lane agreement with a second wheel")
    parser.add_argument("--emit-lanes", action="store_true", help="append all owner-35/tag-17 lanes")
    args = parser.parse_args()
    caps = args.caps.read_bytes()
    handoff = loads(pin(args.handoff.read_bytes(), HANDOFF))
    packets, N, A, H, g, sigma, F, P, R, height_e, height_k = stock_inputs(caps, handoff)
    native = N, A, H, g, sigma
    check(all(ell < FLOOR and trial_prime(ell) for ell in SQUARES),
          "selector prime is invalid at the inherited floor")
    menu = bounded_menu(packets, LOW_S+1, WIDE_S)
    check(menu == [s for s in bounded_products(packets, WIDE_S) if s > LOW_S],
          "independent bounded traversal disagrees")
    check(all(P % s == 0 for s in menu), "nondivisor in bounded menu")
    print("high-s inventory", len(menu), menu[0], menu[-1])
    rows = {}
    inventory_hash = sha256()
    for owner, tag in TABLE:
        rows[owner, tag] = [r for s in menu
                            if (r := lane(s, F*s, owner, tag, height_e)) is not None]
        rs = rows[owner, tag]
        for r in rs:
            inventory_hash.update((",".join(map(str, (owner, tag, *r)))+"\n").encode("ascii"))
        print("projection", owner, tag, len(rs), sum(n for _, _, _, n in rs))
    print("all projected lanes SHA-256", inventory_hash.hexdigest())

    modulus = R[OWNER]
    print("owner reduced modulus", OWNER, modulus.bit_length(), hex_sha(modulus))
    fold, factors, control = 1, [], None
    for s, first, step, count in rows[OWNER, TAG]:
        E = F*s
        indices = list(surviving_indices(E, first, step, count, native, WHEEL))
        if args.cross_check:
            check(indices == list(surviving_indices(E, first, step, count, native, ALT_WHEEL)),
                  f"alternate wheel disagrees for s={s}")
        for j in indices:
            p = first+step*j
            if control is None:
                control = (s, p, j)
            fold = fold*p % modulus
            factors.append(p)
    d = gcd(fold, modulus)
    check(prod(factors) % modulus == fold, "direct product disagrees")
    print("owner/sign exact stock fold", OWNER, TAG, len(factors), d, hex_sha(fold))
    check(d == 1, "a surviving projection meets stock; resolve its exact divisibility and squares")
    check(control is not None, "no native projection control")
    s, p, j = control
    E = F*s
    check(s == 17*193*577 and P % s == 0 and gcd(E, 17**2) == 17,
          "wrong marked positive known-stock allocation")
    check(E*p % 96 == TAG and E*p % PHASE == ROOTS[TAG]
          and height_e[0] <= E*p <= height_e[1] and p % ORDERS[OWNER] == 1
          and all(local_read(E, p, ell, *native) for ell in SQUARES),
          "wrong native allocation control")
    check(modulus % p != 0 and N % (E*p) != 0, "projection control unexpectedly exact")
    check(E*p % 96 != 1, "wrong tag mutation did not fail")
    print("native local allocation", s, p, j, "stock=reject opposite-tag=reject")
    lower, square_flags = exact_read(ADVERSE_E, *native, *height_k, *height_e)
    check(ADVERSE_E % 96 == 17 and lower % 3**5 == 3**4 and square_flags == (False, False),
          "wrong archived exact j=2 quotient or square reads")
    print("archived exact j=2 quotient", ADVERSE_E, "both-squares=reject")
    if args.emit_lanes:
        print("s,first,step,count")
        for r in rows[OWNER,TAG]:
            print(",".join(map(str,r)))


if __name__ == "__main__":
    main()
