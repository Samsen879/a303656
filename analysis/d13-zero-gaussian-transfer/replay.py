#!/usr/bin/env python3
"""Replay the native D13 Gaussian transfer, physical separation and count bound."""

from collections import Counter
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path
from sys import argv

ROOT = Path(__file__).resolve().parent
PINS = loads((ROOT / "sources.json").read_bytes())


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def read_pin(role, path):
    data = Path(path).read_bytes()
    check(sha256(data).hexdigest() == PINS["inputs"][role]["sha256"], role + " changed")
    return data


def hx(n):
    return sha256(format(n, "x").encode("ascii")).hexdigest()


def exact(n, d):
    q, r = divmod(n, d)
    check(r == 0, "inexact division")
    return q


def ceil(n, d):
    return -((-n) // d)


def norm(z):
    x, y = z
    return x*x + y*y


def mul(z, w):
    a, b = z
    c, d = w
    return a*c - b*d, a*d + b*c


def conj(z):
    return z[0], -z[1]


def divide(z, w):
    return tuple(exact(x, norm(w)) for x in mul(z, conj(w)))


def unit_key(z):
    a, b = z
    return min((a, b), (-b, a), (-a, -b), (b, -a))


def prime(p):
    return p >= 2 and all(p % x for x in range(2, isqrt(p)+1))


def physical_intervals(U, A, S, j, L0, L1, t0, t1):
    alpha = 52*A

    def ends(L, sign, d):
        p = L*L + alpha
        lo = (isqrt(p) + sign*L) // d
        q = d*lo - sign*L
        check(0 <= q and q*q <= p < (q+d)**2, "radical endpoint")
        return lo, lo + (q*q != p)

    f_a = ends(L1, -1, 26*j)[1], ends(L0, -1, 26*j)[0]
    f_d = ceil(S, j*t1), S//(j*t0)
    g_b = ends(L0, 1, 2*j)[1], ends(L1, 1, 2*j)[0]
    g_t = ceil(t0, j), t1//j
    boxes = []
    for first, second in ((f_a, f_d), (g_b, g_t)):
        check(0 < first[0] <= first[1] and 0 < second[0] <= second[1], "physical box")
        boxes.append(tuple(x*x + y*y for x, y in zip(first, second)))
    f, g = boxes
    return boxes, ((U - 13*j*j*f[1], U - 13*j*j*f[0]),
                   (ceil(j*j*g[0], 13)-U, j*j*g[1]//13-U))


def trial_packet(n, marker_primes, j):
    # Certified rational support of a larger packet. This sieves primes,
    # not possible Gaussian representations or original-stock addresses.
    cutoff = 2**16
    sieve = bytearray(b"\x01") * cutoff
    sieve[:2] = b"\x00\x00"
    for p in range(2, isqrt(cutoff-1)+1):
        if sieve[p]:
            sieve[p*p::p] = bytes(1 + (cutoff-1-p*p)//p)
    small = [p for p in range(cutoff) if sieve[p]]
    primorial = prod(small)
    support = gcd(n, primorial)
    remainder = n
    known = {}
    for p in small:
        if support % p == 0:
            exponent = 0
            while remainder % p == 0:
                remainder //= p
                exponent += 1
            known[p] = exponent
    for p in marker_primes:
        if p >= cutoff:
            remainder = exact(remainder, p)
            known[p] = 1
    packet = prod(p**e for p, e in known.items())
    check(packet*remainder == n and gcd(packet, remainder) == 1
          and gcd(primorial, remainder) == 1 and 2*packet < j*j, "count packet")
    count = remainder
    for _ in range(4):
        count = isqrt(count)
    check(count**16 <= remainder < (count+1)**16, "candidate count root")
    return {
        "prime_cutoff_exclusive": cutoff,
        "known_factors": sorted(known.items()),
        "packet_bits": packet.bit_length(),
        "remainder_bits": remainder.bit_length(),
        "remainder_sha256": hx(remainder),
        "count_upper_bound_bits": count.bit_length(),
        "count_upper_bound_sha256": hx(count),
        "covers_both_original_slots_combined": True,
    }


def replay(axes, bridge, phase_path, upstream):
    m, h = 22610, 22609
    j, B = 3**h, 3**92378
    g = 3*j
    A, S = (B-g)//2, (B+g)//2
    phase = run_path(str(phase_path))
    val, cyc, bound_t = (phase[name] for name in ("valuation", "cyclo", "bound_t"))
    U, L, M, T, V, d, t, a, b = phase["anchor"](axes[0], A, S, B, g)
    expected_tag = 1694572635
    check(U % 2**32 == expected_tag and hx(U) == upstream["U_h"], "frozen receiver")
    check(a*b == A and d*t == S and L < 0 < T < V, "source axes")
    check(L*L+T*T == 26*(U-B) and M*M-L*L == 52*A
          and V*V-T*T == 52*S, "source squares")

    F, G = cyc(15504), exact(cyc(139536), 5302369)
    N = exact(S, g*F*G)
    tau = 3124
    e, k = exact(d, 3**(m-tau)*F), exact(t, 3**tau*G)
    check(e*k == N and (val(d, 3), val(t, 3)) == (m-tau, tau), "literal e*k=N")

    total = U*U-g*g
    n = exact(total, 8)
    R = exact(b*b+t*t-169*(a*a+d*d), 26)
    H, Hminus = a*t+b*d, a*t-b*d
    check(0 < Hminus < H and R*R+H*H == total
          and R*R+Hminus*Hminus == U*U-B*B and val(H, 3) == tau, "both Gaussian norms")
    C = divide((R, H), (-2, 2))
    check(gcd(*C) == 17 and val(n, 17) == 2 and val(U-g, 2) == 1
          and val(U+g, 2) == 2 and val(U-g, 17) == 2 and (U+g) % 17 != 0, "anchor content")
    check(A % 17 != 0 and F % 17 != 0 and G % 17 != 0
          and (val(S, 17), val(N, 17), val(e, 17), val(k, 17)) == (2, 2, 1, 1),
          "actual 17 allocation")
    stock_controls = []
    for q in (0, 1, 2):
        eq, kq = exact(e, 17)*17**q, exact(k, 17)*17**(2-q)
        check(eq*kq == N and (val(eq, 17), val(kq, 17)) == (q, 2-q), "true stock allocation")
        plus = ((g*F*eq, G*kq), (G*eq, g*F*kq))
        for (d0, t0), tau0 in zip(plus, (0, m)):
            check(d0*t0 == S and (val(d0, 3), val(t0, 3)) == (m-tau0, tau0),
                  "literal zero-phase plus stock")
        stock_controls.append({"v17_e_k": [q, 2-q], "F_k_mod96": kq % 96,
                               "literal_both_zero_phase_plus_stocks": True})

    check([row["F_k_mod96"] for row in stock_controls] == [17, 1, 17],
          "balanced 17 is the sole F-headed stock control")

    L0, L1 = (int(s, 16) for s in bridge["bridge"])
    beta = 26*(U-B)
    t0 = bound_t(beta-L0*L0, S)[1]
    t1 = bound_t(beta-L1*L1, S)[0]
    check(L < L0 < L1 < 0 and t < t0 <= t1, "control outside original bridge")
    cuts = {"L": list(map(hx, (L0, L1))), "t": list(map(hx, (t0, t1)))}
    check(cuts == upstream["original_cuts"], "upstream physical cuts")
    yboxes, rboxes = physical_intervals(U, A, S, j, L0, L1, t0, t1)
    separation = []
    for J, ys, rs, old in zip(("F", "G"), yboxes, rboxes, upstream["Y_and_R_directed_bounds"]):
        lo, hi = rs
        check(0 < lo < hi and hi*hi < total and J == old["J"]
              and list(map(hx, ys)) == old["Y_h"] and list(map(hx, rs)) == old["R_h"],
              "both reconstructed signed R endpoints")
        span_H = isqrt(total-lo*lo) + 1 - isqrt(total-hi*hi)
        chord2 = (hi-lo)**2 + span_H**2
        check(438*chord2 <= 2*total < 439*chord2, "integer separation constant")
        separation.append({"J": J, "R_hex_sha256": list(map(hx, rs)), "chord2_sha256": hx(chord2),
                           "separation_multiplier_floor": 438, "ternary_power": 2*h})

    factors = ((2, 5), (5, -34), (353, 912), (1237, 1942))
    marker_primes = tuple(map(norm, factors))
    check(marker_primes == (29, 1181, 956353, 5301533)
          and all(prime(p) and val(n, p) == 1 for p in marker_primes),
          "four genuine marker primes")
    packet = 17**2 * prod(marker_primes)
    check(2*packet < j*j, "uniform small packet separation")
    records, keys = [], set()
    for side, start in enumerate(((4, -1), (1, 0), (4, 1))):
        for mask in range(16):
            D = start
            for i, factor in enumerate(factors):
                if mask >> i & 1:
                    D = mul(D, factor)
            transfer = mul(divide(C, D), conj(D))
            key = unit_key(transfer)
            check(norm(transfer) == n and key not in keys, "real distinct Gaussian unit class")
            keys.add(key)
            content = gcd(*transfer)
            check(content == (17 if side == 1 else 1), "primitive restriction control")
            fixed = mul((-2, 2), transfer)
            depth = max(val(x, 3) for x in fixed)
            check(depth < h, "unexpected deep survivor")
            records.append({"17_side": side, "mask": mask, "content": content,
                            "max_v3": depth, "unit_key_sha256": list(map(hx, key))})
    distribution = Counter(row["max_v3"] for row in records)
    check(distribution == {1: 32, 2: 11, 3: 4, 3124: 1}
          and len(keys) == 48, "packet histogram")
    count = trial_packet(n, marker_primes, j)
    return {
        "published_upstream_head": PINS["published_upstream_head"],
        "frozen_main": PINS["frozen_main"],
        "receiver_tag": expected_tag, "receiver_sha256": hx(U),
        "original_cuts": cuts, "physical_separation": separation,
        "odd_norm_bits": n.bit_length(),
        "two_base_transfer_norm_cap_bits": isqrt(n).bit_length(),
        "true_nonprimitive_control": {
            "tau": tau, "content": gcd(*C), "v17_e_k": [1, 1],
            "e_k_product_sha256": hx(e*k), "matches_frozen_U": True,
            "inside_target_bridge": False,
        },
        "zero_phase_plus_stock_controls": stock_controls,
        "counts": {"all": 48, "primitive": 32, "nonprimitive": 16, "deep": 0},
        "packet_histogram": dict(distribution), "classes": records,
        "factorization_free_count_bound": count,
    }


if __name__ == "__main__":
    if len(argv) != 5:
        raise SystemExit("usage: replay.py AXES.json BRIDGE.json PHASE.py UPSTREAM.json")
    read_pin("phase", argv[3])
    result = replay(loads(read_pin("axes", argv[1])), loads(read_pin("bridge", argv[2])),
                    argv[3], loads(read_pin("upstream_receipt", argv[4])))
    print(dumps(result, sort_keys=True, separators=(",", ":")))
