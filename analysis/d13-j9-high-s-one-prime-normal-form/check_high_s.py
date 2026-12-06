#!/usr/bin/env python3
"""Check the original stock split, both height cuts and one exact adverse divisor."""
import argparse
from ast import literal_eval
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile

CAPS = "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
HANDOFF = "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65"
COMMON = "47593b43b9001c0b91a80c76a91ccd1394d0e0c363806c3e520d0c57cd2a545e"
RECEIVER = "c686c22548706a5d53181d3f872c4e4558633696e5c46bac7bc1a76e72b8d88d"
AXES = "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"
BRIDGE = "a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6"
STOCK = "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6"

ORDERS = {29: 2448, 30: 2736, 31: 5168, 32: 7344, 33: 8208, 35: 46512}
SMALL = {29: (1326817, 689735055169), 32: (1069228162081,),
         33: (2084833,), 35: (3650447809,)}
MARKS = (797493430081, 18989666581892763852612577, 55432752090077377)
FLOOR = 296728550909
LOW_S, WIDE_S = 1588372, 471315330545295571
ADVERSE_E = 6065816916062199861209125813070686788456503315399162885777


def check(ok, reason):
    if not ok:
        raise ValueError(reason)


def pin(raw, expected):
    check(sha256(raw).hexdigest() == expected, f"wrong SHA-256, expected {expected}")
    return raw


def hex_sha(x):
    return sha256(format(x, "x").encode("ascii")).hexdigest()


def exact_div(a, b):
    q, r = divmod(a, b)
    check(r == 0, "nonexact division")
    return q


def phi3(n):
    # Factor only the small cyclotomic index, never any residual stock.
    primes = []
    left, d = n, 2
    while d*d <= left:
        if left % d == 0:
            primes.append(d)
            while left % d == 0:
                left //= d
        d += 1
    if left > 1:
        primes.append(left)
    num, den = 1, 1
    for size in range(len(primes)+1):
        part = prod(3**(n//prod(ds))-1 for ds in combinations(primes, size))
        if size % 2:
            den *= part
        else:
            num *= part
    return exact_div(num, den)


def unpack(caps):
    # Follow the single nested predecessor through the hash-pinned common bridge.
    raw = pin(caps, CAPS)
    for _ in range(10):
        with ZipFile(BytesIO(raw)) as archive:
            names = [name for name in archive.namelist() if name.endswith(".zip")]
            check(len(names) == 1, "ambiguous predecessor")
            raw = archive.read(names[0])
    with ZipFile(BytesIO(pin(raw, COMMON))) as archive:
        stock_zip = archive.read("D13_fixed_U_linked_slopes_13adic.zip")
        receiver_zip = pin(archive.read("D13_fixed_U_shallow_top_complement.zip"), RECEIVER)
    with ZipFile(BytesIO(stock_zip)) as archive:
        raw = pin(archive.read("compact_stock.txt"), STOCK)
        stock = [(int(p, 16), a) for p, a in literal_eval(raw.decode("ascii"))]
    with ZipFile(BytesIO(receiver_zip)) as archive:
        axes = loads(pin(archive.read("axes.json"), AXES))
        bridge = loads(pin(archive.read("bridge_case.json"), BRIDGE))
    return stock, axes[0], bridge


def receiver(axis):
    base, g = 3**92378, 3**22610
    A, S = (base-g)//2, (base+g)//2
    a = int(axis["a_hex"], 16)
    d = axis["q"] * 3**axis["ell"] * prod(phi3(j) for j in axis["J"])
    b, t = exact_div(A, a), exact_div(S, d)
    ll, lr = b-13*a, t-13*d
    x, y = exact_div(3*ll+2*lr, 26), exact_div(3*lr-2*ll, 26)
    U = base+2*(x*x+y*y)
    check(hex_sha(U) == axis["expected_U_hex_sha256"] and U % 2**32 == 1694572635,
          "wrong fixed receiver")
    return A, g, exact_div(S, g), 26*(U-base)


def k_floor_ceil(L, sigma, g, N0):
    # Unique positive k where g*k - 13*N0/k = sqrt(sigma-L^2).
    radicand = sigma-L*L
    check(L < 0 and radicand > 0, "wrong signed endpoint")
    def at_most(k):
        v = g*k*k-13*N0
        return v <= 0 or v*v <= radicand*k*k
    S = g*N0
    k = (isqrt(radicand)+isqrt(radicand+52*S))//(2*g)
    if at_most(k+1):
        k += 1
    check(at_most(k) and not at_most(k+1), "wrong quotient boundary")
    v = g*k*k-13*N0
    equal = v >= 0 and v*v == radicand*k*k
    return k, k+(not equal)


def exact_archive(caps, handoff):
    stock, axis, bridge = unpack(caps)
    A, g, N0, sigma = receiver(axis)
    f = [p**a for p, a in stock]
    H = f[34]*f[36]
    N = exact_div(N0, H)
    q, p2, p3 = MARKS
    F, C = q*p3, f[28]*p2
    P = prod(f[:28])*prod(p for seq in SMALL.values() for p in seq)
    before_marks = {i: exact_div(f[i], prod(SMALL.get(i, ()))) for i in ORDERS}
    marks_product = q*p2*p3
    stock_R = prod(before_marks.values())
    reduced = {i: exact_div(v, gcd(v, marks_product)) for i, v in before_marks.items()}
    R = prod(reduced.values())
    check(N0 == prod(f) and N == F*P*R*C and stock_R == marks_product*R
          and gcd(R, marks_product) == 1 and gcd(P, F*R) == 1
          and gcd(C, F*P*R) == 1, "wrong exact stock split or marked multiplicities")
    for i, j in combinations(ORDERS, 2):
        check(gcd(reduced[i], reduced[j]) == 1, "overlapping owners")
    for i, order in ORDERS.items():
        check(phi3(order) % reduced[i] == 0 and gcd(order, reduced[i]) == 1,
              f"wrong order for residual block {i}")
    check(handoff["receiver_U_tag"] == 1694572635 and handoff["phase"] == 9
          and hex_sha(N) == handoff["original_N_sha256"], "wrong j=9 archive")
    L0, L1 = (int(x, 16) for x in bridge["bridge"])
    low_k = k_floor_ceil(L0, sigma, g, N0)[1]
    high_k = k_floor_ceil(L1, sigma, g, N0)[0]
    low_e, high_e = -(-N//high_k), N//low_k
    check([low_e, high_e] == handoff["e_inclusive"] and handoff["denominator"] == F
          and handoff["prime_floor"] == FLOOR, "wrong inherited height or floor")
    check((high_e//(F*FLOOR**2), high_e//(F*FLOOR)) == (LOW_S, WIDE_S),
          "wrong two-prime and one-prime cutoffs")

    # Recheck phase roots on the actual radicand, and the implications for s.
    Q = 3**19
    roots = {1: 390121420, 17: 772140047}
    check(g % Q == 0 and sigma % 3 == 1, "wrong phase normalization")
    for tag, root in roots.items():
        check(root % 3 == tag % 3 and (sigma-(13*H*root)**2) % Q == 3**18
              and gcd(13*H*2*root, 3) == 1, "wrong signed j=9 root")
    crt_rows = []
    for i, order in ORDERS.items():
        shared = gcd(order, 32*Q)
        row = []
        for tag, root in roots.items():
            target = root + Q*((tag-root)*pow(Q, -1, 32) % 32)
            check(target % 96 == tag, "phase and sign disagree")
            row.append(target*pow(F, -1, shared) % shared)
        crt_rows.append((i, shared, *row))
    check(crt_rows == [(29,144,49,113), (30,144,49,113), (31,16,1,1),
                       (32,432,49,113), (33,432,49,113), (35,144,49,113)],
          "wrong signed owner CRT compatibility")

    # A literal archived divisor. It is a j=2 local control, not a j=9 candidate.
    e = ADVERSE_E
    k, s = exact_div(N, e), gcd(e, P)
    check(low_e <= e <= high_e and low_k <= k <= high_k and gcd(e, C) == 1
          and s == 137213152757453504378975397521 and e == F*s and e % 96 == 17
          and s > WIDE_S, "wrong archived exact pure-marked adverse row")
    trace = g*k-13*H*e
    lower = sigma-trace*trace
    upper = lower+52*A
    check(0 < trace and 0 < lower < upper and lower % 3**5 == 3**4,
          "wrong signs or local j=2 depth on archived row")
    check(e % Q != roots[17], "adverse row unexpectedly passes j=9")
    for value in (lower, upper):
        root = isqrt(value)
        check(root*root < value < (root+1)**2, "archived adverse radicand is square")
    print(f"receiver=1694572635 low_s={LOW_S} wide_s={WIDE_S}")
    print(f"owner CRT (label, modulus, tag-1 residue, tag-17 residue): {crt_rows}")
    print(f"archived exact divisor: e={e} s={s} u=1 tag=17 local-j=2 both-square-tests=reject")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("order_caps", type=Path)
    parser.add_argument("handoff", type=Path)
    args = parser.parse_args()
    exact_archive(args.order_caps.read_bytes(), loads(pin(args.handoff.read_bytes(), HANDOFF)))


if __name__ == "__main__":
    main()
