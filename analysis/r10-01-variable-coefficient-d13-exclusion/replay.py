#!/usr/bin/env python3
"""Independent R10-01 audit using a pinned GitHub source and exact integers."""
import argparse
import ast
import base64
import hashlib
import io
import json
from functools import cache
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile

WRAPPER = "5dc64f1850b87a687104b5c842fd6874f1999b12d23c7b8fd83e16b06716866c"
ARCHIVE = "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
PINS = {
    "axes.json": "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88",
    "bridge_case.json": "a60a7ae7094cb9c1dad60493260b58ccf747b086c1ec0e853dc868e9268bd4f6",
    "compact_stock.txt": "5c72267850d42f0b53bb11bdc686ea5b2fddf702d5e3c26a7a9b30cff669eaf6",
}
PANEL_DIGEST = "ca3fe7d74e2abb41034e0dd337d7ecf50356f7fc8cf218ef36b36373b709ef7a"
FIRST_GAP = 662551


def require(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def int_sha(n):
    return sha(format(n, "x").encode("ascii"))


def exact(a, b):
    q, r = divmod(a, b)
    require(r == 0, "integer division")
    return q


def raw_from_wrapper(path):
    data = path.read_bytes()
    require(sha(data) == WRAPPER, "GitHub wrapper pin")
    w = json.loads(data)
    container = base64.b64decode("".join(w["base64"]), validate=True)
    require(sha(container) == w["sha256"] == ARCHIVE, "embedded ZIP pin")
    chain = (
        "mixed_p2p3_low_complete", "interpolated_phases", "mixed_and_phase49",
        "residual_classes", "inverse_square_axis", "signed_height_phase",
        "weighted_complement", "192bit_order_factors", "primitive_divisor_gap", "common_order_bridge",
    )
    for part in chain:
        with ZipFile(io.BytesIO(container)) as outer:
            container = outer.read(f"D13_fixed_U_{part}.zip")
    raw = {}
    with ZipFile(io.BytesIO(container)) as outer:
        for part, names in (("linked_slopes_13adic", ("axes.json", "compact_stock.txt")),
                            ("shallow_top_complement", ("bridge_case.json",))):
            with ZipFile(io.BytesIO(outer.read(f"D13_fixed_U_{part}.zip"))) as inner:
                for name in names:
                    raw[name] = inner.read(name)
    require({name: sha(data) for name, data in raw.items()} == PINS, "literal input pins")
    return raw


@cache
def phi3(n):
    smaller = {d for d in range(1, isqrt(n) + 1) if n % d == 0}
    divisors = smaller | {n // d for d in smaller}
    return exact(3**n - 1, prod(phi3(d) for d in sorted(divisors - {n})))


def multiplier(z, w):
    x, y = z
    u, v = w
    return x * u - y * v, x * v + y * u


def round_trace(R, S):
    # Compare the adjacent integers on the positive branch t>sqrt(13S).
    t = isqrt((R + 26 * S + isqrt(R * (R + 52 * S))) // 2)
    below = (t * t - 13 * S)**2 - R * t * t
    above = ((t + 1)**2 - 13 * S)**2 - R * (t + 1)**2
    require(t * t > 13 * S and below <= 0 < above, "exact physical endpoint bracket")
    return t, t + (below != 0)


def rebuild_source(raw):
    m = 22610
    g, B = 3**m, 3**92378
    A, S = exact(B - g, 2), exact(B + g, 2)
    stock = [int(h, 16)**e for h, e in ast.literal_eval(raw["compact_stock.txt"].decode())]
    F, G = stock[34], stock[36]
    N = exact(S, g * F * G)
    require((phi3(15504), phi3(139536)) == (F, 5302369 * G), "exact F/G")
    require(prod(stock) * g == S and F * G * N % 3 != 0 and S % 13 != 0, "stock product and axes units")
    row = json.loads(raw["axes.json"])[0]
    a = int(row["a_hex"], 16)
    b = exact(A, a)
    d = row["q"] * 3**row["ell"] * prod(phi3(n) for n in row["J"])
    t = exact(S, d)
    L, T, M, V = b - 13 * a, t - 13 * d, b + 13 * a, t + 13 * d
    ux, uy = exact(3 * L + 2 * T, 26), exact(3 * T - 2 * L, 26)
    U = B + 2 * (ux * ux + uy * uy)
    require(int_sha(U) == row["expected_U_hex_sha256"] ==
            "484b230801f38866727421baad031c45c6cd2df93d028325244f9c6b20de3adf", "full U")
    require((U.bit_length(), U % 2**32) == (146417, 1694572635), "receiver metadata")
    sigma, omega = 26 * (U - B), 26 * (U + B)
    require((L * L + T * T, M * M + V * V) == (sigma, omega), "two exact norms")
    require((M * M - L * L, V * V - T * T) == (52 * A, 52 * S), "ordered squares")
    require((exact(M-L,26), exact(M+L,2), exact(V-T,26), exact(V+T,2)) == (a,b,d,t),
            "four positive inverse cuts")
    require(min(a, b, d, t) > 0 and T > 0 and t % 3**3124 == 0 and t % 3**3125 != 0,
            "exact source axis and phase")
    e, k = exact(d, 3**(m - 3124) * F), exact(t, 3**3124 * G)
    require(e > 0 and k > 0 and e * k == N, "source F stock")
    C, omega0 = exact(sigma, 676), exact(omega, 136)
    bx, by = exact(5 * L + 12 * T, 338), exact(5 * T - 12 * L, 338)
    require(bx * bx + by * by == C and (3 * uy - 2 * ux) % 13 == 0 and T % 13 != 0,
            "source Gaussian orientation and canonical negative norm")
    require(gcd(C, omega) == 1 and gcd(M, V) == 34 and omega % 16 == 8, "disjoint support")
    L0, L1 = (int(x, 16) for x in json.loads(raw["bridge_case.json"])["bridge"])
    t0, t1 = round_trace(sigma - L0 * L0, S)[1], round_trace(sigma - L1 * L1, S)[0]
    require(L < L0 < L1 < 0 and t < t0 <= t1, "original ordering")
    require([int_sha(t0), int_sha(t1)] == [
        "5a21493be1eec9651aeba00aa72b5e931d6f92eb241d855eba391da88c9d2a69",
        "182258dcf2cf08595543836c6755483a020558518c9a4b5753350d388b9b2bf9",
    ], "both exact trace pins")
    require(3**4732 * G <= t1 < 3**4733 * G and 3**4729 * G * t0 <= S < 3**4730 * G * t0,
            "raw stock phase caps")
    require(all(not L0 <= value <= L1 for value in (L, -L, T, -T)), "no unit in signed window")
    residues = [C % p for p in (13, 17, 25)]
    require(residues == [11, 2, 20], "small denominator exclusions")
    hits = []
    for x in range(-5, 6):
        for y in range(-5, 6):
            if x * x + y * y == 25 and gcd(gcd(x, y), 5) == 1:
                Lnum, Tnum = multiplier((L, T), (x, y))
                if 5 * L0 <= Lnum <= 5 * L1:
                    hits.append([x, y, Lnum % 5, Tnum % 5])
    require(hits == [[3, -4, 3, 1]], "unique L-window denominator-five candidate is nonintegral")
    return {
        "U": U, "sigma": sigma, "Omega": omega, "Omega0": omega0, "C": C, "A": A, "S": S,
        "F": F, "G": G, "L0": L0, "L1": L1, "t0": t0, "t1": t1, "L": L, "T": T, "M": M, "V": V,
    }


def phase_candidates(p):
    """Index the norm-one circle by rational half-angle, with None at infinity."""
    circle = {None: (-1 % p, 0)}
    for angle in range(p):
        inverse = pow(1 + angle * angle, -1, p)
        circle[angle] = ((1 - angle * angle) * inverse % p, 2 * angle * inverse % p)
    require(len(set(circle.values())) == p + 1, "all projective source points")
    return circle


def prime_table(p, source):
    """Invert target-square incidences to find rejected n modulo p for each exponent residue."""
    L, T, M, V = (source[name] % p for name in ("L", "T", "M", "V"))
    require((L * L + T * T) % p and (M * M + V * V) % p, "seed units at all panel primes")
    circle = phase_candidates(p)
    angles = {phase: t for t, phase in circle.items()}
    targets = {}
    for angle, (x, y) in circle.items():
        value = (M * x - V * y)**2 % p
        targets.setdefault(value, []).append(angle)
    gap = (M * M - L * L) % p
    source_targets = {}
    for a, (x, y) in circle.items():
        if a not in (None, 0):
            matches = targets.get(((L * x - T * y)**2 + gap) % p, ())
            if matches:
                source_targets[a] = matches

    anchor_a, anchor_b = L * T % p, M * V % p
    all_nonzero = (1 << p) - 2
    even = all_nonzero if (anchor_a + anchor_b) % p else 0
    odd = sum(1 << j for j in range(1, p) if (anchor_a + j * j * anchor_b) % p) if even else 0
    good = [even if e % 2 == 0 else odd for e in range(p + 1)]
    inverse_targets = {a: pow(a, -1, p) for a in range(1, p)}

    for a, matches in source_targets.items():
        x, y = circle[a]
        power = (1, 0)
        for exponent in range(p + 1):
            if good[exponent]:
                halfangle = angles[power]
                if halfangle in (None, 0):
                    if halfangle in matches:
                        good[exponent] = 0
                else:
                    for target in matches:
                        if target not in (None, 0):
                            coefficient = -halfangle * inverse_targets[target] % p
                            good[exponent] &= ~(1 << coefficient)
            next_x, next_y = multiplier(power, (x, y))
            power = next_x % p, next_y % p
        require(power == (1, 0), "norm-one circle phase period")
    return good, (even, odd), circle, angles, source_targets


def gap_diagnostic(p, entry):
    table, anchors, circle, angles, source_targets = entry
    n = FIRST_GAP
    coefficient = n % p
    bit = 1 << coefficient
    require(not table[n % (p + 1)] & bit, f"claimed gap at {p}")
    if not coefficient:
        return ["degenerate"]
    if not anchors[n % 2] & bit:
        return ["divided_anchor"]
    for angle, possible in source_targets.items():
        z = circle[angle]
        power = (1, 0)
        for _ in range(n % (p + 1)):
            real, imag = multiplier(power, z)
            power = real % p, imag % p
        a = angles[power]
        output = None if a is None else -a * pow(coefficient, -1, p) % p
        if output in possible:
            return ["ordinary", angle]
    raise ArithmeticError(f"missing ordinary gap witness at {p}")


def panel_replay(source):
    panel = [p for p in range(3, 252, 4) if all(p % d for d in range(2, isqrt(p) + 1))]
    require(len(panel) == 29, "fixed panel size")
    P = prod(panel)
    require(P == 5315301274689538390141005286810134870531454394247194499, "fixed panel product")
    data = {p: prime_table(p, source) for p in panel}
    ordered = [(p, data[p][0]) for p in panel]
    first = {}
    for n in range(2, FIRST_GAP):
        for p, table in ordered:
            if (table[n % (p + 1)] >> (n % p)) & 1:
                first[str(n)] = p
                break
        else:
            raise ArithmeticError(f"uncovered order {n}")
    witness_digest = sha((json.dumps(first, sort_keys=True, separators=(",", ":")) + "\n").encode())
    require(witness_digest == PANEL_DIGEST and first["2"] == 11, "all first-witness bytes")
    gap = {str(p): gap_diagnostic(p, data[p]) for p in panel}
    require([p for p in gap if gap[p] == ["divided_anchor"]] == ["3", "71"] and
            sum(entry[0] == "ordinary" for entry in gap.values()) == 27, "complete first gap classification")
    return P, {"primes": panel, "P": str(P), "first_gap": FIRST_GAP, "accepted_count": len(first),
               "first_witness_sha256": witness_digest, "gap_reasons_and_ordinary_halfangles": gap}


def height_replay(source):
    omega0 = source["Omega0"]
    n = FIRST_GAP
    top, cost = 29**n, 4 * n * n * omega0
    K = isqrt((top - 1) // cost)
    require(cost * K * K < top <= cost * (K + 1)**2, "strict K29 bracket")
    require((K.bit_length(), int_sha(K)) == (
        1536103, "fb12bfa4083f0e52bf63ff7f49e26e23c8bc68794ab4b6fd5b32a6a92bc72671"
    ), "exact K29")
    require(29**30145 <= 30145**2 * omega0 and 29**30146 > 4 * 30146**2 * omega0,
            "natural family adjacent parity-aware tail")
    return {"K29_bits": K.bit_length(), "K29_hex_sha256": int_sha(K),
            "natural_tail": 30146, "lattice_tail": n}


def primitive(x, y, H):
    content = gcd(x, y, H)
    q = (x // content, y // content, H // content)
    require(q[2] > 0 and q[0]**2 + q[1]**2 == q[2]**2, "unit phase")
    return q


def mobius(phase, r, s):
    x, y, H = phase
    require(gcd(r, s) == 1 and r * r != s * s, "primitive nondegenerate coefficient")
    square_sum = r * r + s * s
    out = primitive(square_sum * x + 2 * r * s * H,
                    (s * s - r * r) * y, square_sum * H + 2 * r * s * x)
    require(gcd(H, out[2]) == gcd(H, r * s) == gcd(out[2], r * s), "denominator intersection control")
    height = (abs(r) + abs(s))**2
    require(H <= height * out[2] and out[2] <= height * H, "two-sided denominator height control")
    return out


def orbit_and_integer_controls(source):
    L, T, M, V, A, S = (source[key] for key in ("L", "T", "M", "V", "A", "S"))
    p, q = 340019, 173798
    h, x, y = p * p + q * q, p * p - q * q, -2 * p * q
    phase = primitive(x, y, h)
    require(phase == (85407175557, -118189244324, 145818665165), "actual primitive native phase")
    require(source["C"] % h == 0, "actual phase uses source support")
    Ln, Tn = (exact(v, h) for v in multiplier((L, T), (x, y)))
    require(Ln * Ln + Tn * Tn == source["sigma"], "actual negative integer circle")
    require(Ln < 0 < Tn and source["L0"] <= Ln <= source["L1"], "actual signed L window")
    ux, uy = exact(3 * Ln + 2 * Tn, 26), exact(3 * Tn - 2 * Ln, 26)
    require(ux * ux + uy * uy == 13 * source["C"], "original Gaussian inverse direction")
    bx, by = exact(5 * Ln + 12 * Tn, 338), exact(5 * Tn - 12 * Ln, 338)
    require(bx * bx + by * by == source["C"], "actual directed source has canonical support")
    t0, t1 = source["t0"], source["t1"]
    trace_slack = [Tn * t0 - (t0 * t0 - 13 * S), (t1 * t1 - 13 * S) - Tn * t1]
    require(min(trace_slack) > 0, "actual source respects both rounded trace cuts")

    a, b = multiplier((x, y), (x, y))
    h2 = h * h
    phase2 = primitive(a, b, h2)
    require(phase2[2] == h2, "actual primitive square")
    new2 = mobius(phase2, 3, 1)
    require(new2 == (3802211268154676706005, 10094209538929033788468, 10786560005093759814493),
            "actual natural n=2 output")
    require(h2 - 4 * 2309**3 == 21263083110453142918709, "strict n=2 old-orbit comparison")
    require(h * 2309**3 - 2412**3 == 1795084583347807175257, "strict increasing old-orbit comparison")
    retained = mobius(phase2, 2 * h2 + 1, h2)
    require(retained[2] % h2 == 0 and gcd(h2, source["Omega0"]) == 1, "adaptive family source support control")

    # Check signs against two actual algebraic collisions at a different source.
    collisions = []
    for m, r, s in ((1, 5711, 5505), (-1, 5505, 5711)):
        old = mobius((3, 4 * m, 5), 1103, 1000)
        new = mobius((-7, 24, 25), r, s)
        u, v = 1103 * s - 1000 * r, 1000 * s - 1103 * r
        require(old == new and (u if m == 1 else v) % 5 == 0, "signed collision and the appropriate divisor")
        collisions.append({"m": m, "coefficient": [r, s], "common_phase": new})

    controls = []
    for sign in (1, -1):
        Mp, Vp = (exact(v, 17) for v in multiplier((M, V), (15, 8 * sign)))
        require(min(Mp, Vp) > 0 and Mp * Mp + Vp * Vp == source["Omega"], "actual positive circle")
        E = exact(Mp * Mp - Ln * Ln - 52 * A, 2)
        require(E * sign < 0 and Vp * Vp - Tn * Tn - 52 * S == -2 * E, "exact signed coupling failure")
        cut_numerators = [Mp - Ln, Mp + Ln, Vp - Tn, Vp + Tn]
        cuts = [divmod(v, d) for v, d in zip(cut_numerators, [26, 2, 26, 2], strict=True)]
        remainders = [rem for _, rem in cuts]
        tt = exact(Vp + Tn, 2)
        if sign == 1:
            require(remainders == [4, 0, 20, 0] and tt > t1, "positive control original failed gates")
        else:
            dd = exact(Vp - Tn, 26)
            require(remainders == [0, 0, 0, 0] and dd < 0 and tt < t0 and gcd(dd, source["F"] * source["G"]) == 1,
                    "negative control original failed gates")
        controls.append({"positive_circle_relative_phase": [15, 8 * sign, 17],
                         "E_sign": -sign, "inverse_cut_remainders": remainders,
                         "literal_t_gate": "above_t1" if sign == 1 else "below_t0",
                         "original_stock_status": "noninteger_d" if sign == 1 else "negative_d"})
    return {"phase": phase, "native_L_T_hex_sha256": [int_sha(Ln), int_sha(Tn)],
            "native_positive_trace_slack_hex_sha256": [int_sha(v) for v in trace_slack],
            "actual_natural_n2_output": new2, "independent_signed_collision_controls": collisions,
            "integer_circle_controls": controls}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parent-json", type=Path, required=True)
    args = parser.parse_args()
    source = rebuild_source(raw_from_wrapper(args.parent_json))
    P, panel = panel_replay(source)
    require(P % 103 == 0 and (-2103) % 103 == 60, "old graph projective coefficient exclusions")
    require((2 - 1) * 1 - (2 + 1) * 2 == -5 and -5 % P != 0, "primitive coefficient normalization control")
    receipt = {
        "github_raw_commit": "34e9a45740dab59c18303239e30d568f2b555aa5",
        "wrapper_sha256": WRAPPER, "input_sha256": PINS, "U_hex_sha256": int_sha(source["U"]),
        "Omega0_hex_sha256": int_sha(source["Omega0"]),
        "physical_t_endpoints_hex_sha256": [int_sha(source["t0"]), int_sha(source["t1"])],
        "source_denominator_lower_bound": 29, "fixed_prime_panel": panel,
        "height": height_replay(source), "controls": orbit_and_integer_controls(source),
    }
    print(json.dumps(receipt, ensure_ascii=True, indent=2))


if __name__ == "__main__":
    main()
