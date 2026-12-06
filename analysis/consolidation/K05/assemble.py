#!/usr/bin/env python3
"""Reassemble the frozen K05 bounds. All decisions use integers and Fraction."""
import argparse
import json
from collections import Counter
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import subprocess
import sys


HERE = Path(__file__).resolve().parent
SCALE = 10**18
COEFF_SCALE = 10**24
M = 3220063
N = 216 * M
U = F(7, 4)
K7 = F(5599846886281208898725427468173385767431556053,
       5417061162504744415522843213079608981933593750)


def load(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def ticks(value, scale, strict=False):
    numerator = value.numerator * scale
    if strict:
        return numerator // value.denominator + 1
    return -(-numerator // value.denominator)


def total(parts):
    return sum(parts.values(), F())


def prorate(parts, value):
    denominator = total(parts)
    return {key: item * value / denominator for key, item in parts.items()}


def require_equal(label, actual, expected):
    if actual != expected:
        raise ValueError(f"{label}: computed {actual}; published/frozen {expected}")


def local_166(data):
    raw = data["166"]
    h = 10**7
    inverse = F(10769, 9040)
    norm = F(raw["split_product"], raw["scale"]) * F(891, 500) * F(513, 512) / 3
    factor = inverse * norm * F(h, h - 1)**2
    parts = {
        "166_finite": inverse * F(raw["finite_tail"], raw["scale"]),
        "166_inert": factor * F(205, 24 * isqrt(h)),
        "166_split": factor * F(11, 10 * h),
    }
    require_equal("#166 replay exact_upper", total(parts), F(raw["x5_exact_upper"]))
    return parts


def tail_238():
    t, d, pi3 = 10**7, 3833, 332398
    g = F(339970117, 10**9) * F(946808, 10**6) * F(891, 500) * F(513, 512) / 3
    g *= F(t, t - 1)**2
    small = (F(11, 5) * (F(81057, 100000) * d + F(9, 4) + F(219, 250))
             + F(9, 64) * (F(5, 4) + F(9, 2))) / t
    positive, endpoint = F(230, 73 * d), F(16 * pi3, t * d)
    require_equal("#238 W", small + positive - endpoint,
                  F(15305854750480927, 11192360000000000000))
    return {
        "238_finite": F(10980334048499900119, COEFF_SCALE),
        "238_small": g * small,
        "238_large": g * positive,
        "238_endpoint": -g * endpoint,
    }


def phase_238(data, tail):
    inverse = F(15007470831624601, 14371504259765625)
    c0 = F(273, 10**6)
    k_by_slice = {}
    for k_r, residues in data["238"]:
        for r in residues:
            if r in k_by_slice:
                raise ValueError(f"#238 duplicate residue {r}")
            k_by_slice[r] = F(k_r)
    require_equal("#238 slice set", sorted(k_by_slice), list(range(216)))
    require_equal("#238 eligibility classes", len(data["238"]), 114)
    odds = {r: c0 * inverse * k for r, k in k_by_slice.items()}
    values = {r: x / (1 + x) for r, x in odds.items()}
    worst = max(values.values())
    require_equal("#238 maximizers", [r for r in sorted(values) if values[r] == worst],
                  list(range(11, 216, 12)))
    terms = tail | {"238_headroom": c0 - total(tail)}
    return prorate(terms, sum(values.values()) / 216), prorate(terms, worst)


def tail_after_fresh(tail):
    rounded = F(ticks(total(tail), SCALE), SCALE)
    require_equal("#238 complete coefficient ceiling", rounded, F(272962975397210, SCALE))
    c_parts = tail | {
        "326_rounding": rounded - total(tail),
        "326_cheap": -F(483167440949741586, COEFF_SCALE),
        "326_exact": -F(707733677133521834, COEFF_SCALE),
    }
    require_equal("#326 C", total(c_parts), F(271772074279126736580, COEFF_SCALE))
    c_parts["327_deleted"] = -F(759407019371064967, COEFF_SCALE)
    e = F(291803558458345998, COEFF_SCALE)
    return c_parts, e


def fresh_327(tail, e):
    c0 = F(273, 10**6)
    alpha, beta = e / (1 - e), total(tail) / (1 - e)
    average, maximum = F(227803047565269, SCALE), F(230534015944024, SCALE)
    x = alpha + (beta / c0) * maximum / (1 - maximum)
    increment = x / (1 + x) - e
    return tuple({"327_constant": e} | prorate(tail, term)
                 for term in (increment * average / maximum, increment))


def derivative_refunds(tail, e):
    a = 1 / (1 - e)
    beta = a * total(tail)
    r_min = beta * F(2268000, M) / a
    r_max = r_min * F(1575, 1095)
    a_max = K7 * (1 + F(926977884, 10**12))
    slope = r_min * U * (U - 1)**2 / (a * (r_max + U) * (U - 1 + r_max * (U * a_max - 1))**2)
    even_slack, odd_slack = F(759, 10**9), F(1285, 10**9)
    minima = [(31529377, F(479, 500), F(251, 250), even_slack),
              (51873836, F(467, 500), F(401, 400), odd_slack)]
    for j, ell, b, slack in minima:
        if F(j, 43 * 10**12) / (ell * b*b) <= slack:
            raise ValueError(f"#2056 finite gate failed for J={j}")
    result = [int(slack * K7 * slope * SCALE) for slack in (even_slack, odd_slack)]
    require_equal("#2056 decrements", result, [149656799, 253371525])
    return result


def physical_versions(data, tail, e):
    scores = data["1529_slice_scores"]
    even_counts = data["2056_even_counts"]
    require_equal("score and parity slice counts", (len(scores), len(even_counts)), (216, 216))
    require_equal("#1529 total score", sum(scores), 155940044968311763172)
    require_equal("#1529 worst slice score", max(scores), 730590323972772871)
    require_equal("#2056 even winner count", sum(even_counts), 356478558)
    if any(not 0 <= v <= M for v in even_counts):
        raise ValueError("#2056 invalid physical even count")
    be, bo = derivative_refunds(tail, e)

    def base(rs):
        ground = F(sum(scores[r] for r in rs), len(rs) * M * 10**15)
        # The frozen scores integrate the nonlinear envelope and its directed grid.
        return {"327_constant": e} | prorate(tail, ground - e)

    all_slices = list(range(216))
    even, odd = all_slices[::2], all_slices[1::2]
    first_worst = max(all_slices, key=scores.__getitem__)
    require_equal("#1529 tied worst", [r for r in all_slices if scores[r] == scores[first_worst]],
                  [71, 179])

    def corrected(rs):
        count = sum(even_counts[r] for r in rs)
        size = len(rs) * M
        return base(rs) | {
            "2056_even_refund": -F(be * count, size * SCALE),
            "2056_odd_refund": -F(bo * (size - count), size * SCALE),
        }

    even_worst, odd_worst = (max(group, key=lambda r: total(corrected([r])))
                            for group in (even, odd))
    require_equal("#2056 maximum even and odd representatives", (even_worst, odd_worst), (118, 71))
    require_equal("#2056 tied worst", [r for r in all_slices
                                     if total(corrected([r])) == total(corrected([odd_worst]))],
                  [71, 179])

    # #1592 preserves these exact slice scores and adds a separate finite transfer.
    stop_error = F(3107461996, SCALE)
    discount = F(243, 250)
    w, order_cutoff, log_x = 3 * 2**364, 2**448, 2**1279
    error = (F(18480 + 160000 * order_cutoff * 1920 + 25000 * w * order_cutoff, log_x)
             + F(50000 * 677, order_cutoff) + F(3, 2**421))
    powers = (100 + 10 * 2**257 - 2**1275,
              7 + 2**734 - 2**1279, 6 + 3 * 2**733 - 2**1280)
    b = 217 * (F(11, 10) * 216)**2
    if not (max(powers) < -421 and error < F(1, 2**400)
            and (27 * b * (F(45360 * 372, w) + F(144, 2**400)))**8 * w**5 < stop_error**24):
        raise ValueError("#1592 frozen stopping inequalities failed")
    return {
        "1529-global": base(all_slices),
        "1529-worst": base([first_worst]),
        "1592-global": base(all_slices) | {"1592_transfer": (1 + discount) * stop_error / 2,
                                        "1592_normalization": F(2, SCALE)},
        "1592-even": base([max(even, key=scores.__getitem__)]) | {
            "1592_transfer": stop_error, "1592_normalization": F(1, SCALE)},
        "1592-odd": base([max(odd, key=scores.__getitem__)]) | {
            "1592_transfer": discount * stop_error, "1592_normalization": F(1, SCALE)},
        "2056-global": corrected(all_slices),
        "2056-even": corrected([even_worst]),
        "2056-odd": corrected([odd_worst]),
    }


def integer_root(value, power):
    low, high = 0, 1 << ((value.bit_length() + power - 1) // power)
    while low + 1 < high:
        middle = (low + high) // 2
        if middle**power <= value:
            low = middle
        else:
            high = middle
    return low


def finite_2091(s, tail, e, original_head, joint_refund):
    prefix, split_bound = F(101, 100), F(23, 2)
    a, beta = 1 / (1 - e), total(tail) / (1 - e)
    t = F(80, 2**24)
    a_max = K7 * (1 + F(926977884, 10**12))
    theta = (U - 1) / (U * a_max - 1)
    r = beta / (a * (F(1095, 1575) / F(2268000, M)))
    lam = F(23, 4)
    d = (lam - 1) * r
    if not (0 < d < theta < U and ((lam - 1)**2 / (4 * lam))**2
            < (U - d) / (U + r) * ((theta - d) / (theta + r))**2):
        raise ValueError("#2091 inherited soft threshold comparison failed")
    if F(225, 8) * t * split_bound > lam * beta:
        raise ValueError("#2091 physical soft threshold comparison failed")

    x = 2**s
    z = 7 * 2**(s - 5)
    y, w = 512 * z, integer_root(z**3, 4)
    cutoff = integer_root(z*z, 3) // 8192
    log_lower = F(69, 100) * (s - 3)
    ell = max(F(128), F(25, 36) * (s - 1))
    log_mod = F(104, 69) * (z + w) + F(50, 69) * z
    if not (8704**3 * cutoff**3 >= z*z and 1024 * cutoff <= z
            and z >= 3**70 and y >= 3**76 and log_lower + F(69, 100) * 9 > 82
            and log_lower >= 78 and w >= isqrt(z)
            and split_bound**2 >= F(51, 50) * F(101293, 100000) * ell
            and F(x, 32) > 100 + 10 * 2**33 + 220 and F(x, 2) > log_mod + 230
            and x > 2 * log_mod + 230 and x > log_mod + 70):
        raise ValueError(f"#2091 s={s} frozen cutoff, Euler or endpoint gate failed")
    c = F(2 * x, 3)
    phi = F(135, 8) * ell / c
    if phi >= F(1, 16):
        raise ValueError(f"#2091 s={s} period error gate failed")
    v_phi = F(225, 10**6) * phi
    root_grid = 2**300
    root = F(isqrt(v_phi.numerator * root_grid**2 // v_phi.denominator) + 1, root_grid)
    eps, den = F(1, 2**220), 1 + F(1, SCALE)
    square = den / t**2
    mixed = 2 * den / t
    tail_factor = square * F(2500, 24649)
    parts = {
        "2091_near": 24 * tail_factor * prefix * F(517, integer_root(z*z, 3)),
        "2091_far": 24 * tail_factor * prefix * F(113, 20 * integer_root(y**4, 7)),
        "2091_deep_old": 24 * tail_factor * F(5, w),
        "2091_deep_new": 24 * tail_factor * F(5, 4*z),
        "2091_overflow": tail_factor * F(3936, 25*z),
        "2091_prefix": square * (20000 * (1 + F(25, 18) * s) + 512) / c,
        "2091_period": square * phi,
        "2091_square_endpoints": square * 3 * eps,
    }
    square_err, signed = total(parts), mixed * (root + 3 * eps)
    payment = ticks(square_err + signed, SCALE)
    expected = {117: (817791309, 878555, 818669863), 118: (528430338, 621233, 529051570)}
    require_equal(f"#2091 s={s} charge", (ticks(square_err, SCALE), ticks(signed, SCALE), payment),
                  expected[s])
    # Reuse the exact underlying head and carry its published strict margin separately.
    if s == 117:
        head = original_head | {"2060_joint": -F(joint_refund, N * SCALE)}
        want = 224201493278458
    else:
        head = original_head
        want = 224201827084073
    strict_head = ticks(total(head), SCALE, strict=True)
    require_equal(f"#2091 frozen head s={s}", strict_head, want)
    return head | parts | {
        "2091_head_margin": F(strict_head, SCALE) - total(head),
        "2091_signed": mixed * root,
        "2091_signed_endpoints": mixed * 3 * eps,
        "2091_normalization": F(2, SCALE),
    }


def calculations(data):
    old_tail = tail_238()
    phase_global, phase_worst = phase_238(data, old_tail)
    tail, e = tail_after_fresh(old_tail)
    fresh_global, fresh_worst = fresh_327(tail, e)
    versions = physical_versions(data, tail, e)
    local = local_166(data)
    return versions | {
        "166-local": local,
        "238-global": phase_global,
        "238-worst": phase_worst,
        "327-global": fresh_global,
        "327-worst": fresh_worst,
        "2091-117": finite_2091(117, tail, e, versions["1529-global"], data["2060_joint_refund"]),
        "2091-118": finite_2091(118, tail, e, versions["2056-global"], data["2060_joint_refund"]),
    }


def check_locations(metadata, repo):
    cache = {}

    def get(location):
        pr, path = location["pr"], location["path"]
        rev = metadata["source_heads"][str(pr)]
        key = (rev, path)
        if key not in cache:
            cache[key] = subprocess.check_output(
                ["git", "-C", str(repo), "show", f"{rev}:{path}"]
            ).decode("utf-8").splitlines()
        lines = cache[key]
        first, last = location["lines"]
        if not 1 <= first <= last <= len(lines):
            raise ValueError(f"invalid line range {rev}:{path}:{first}-{last}")
        return "\n".join(lines[first - 1:last])

    count = 0
    for premise in metadata["premises"]:
        quote = premise["statement"]
        require_equal(f"verbatim source {premise['id']}", get(quote), quote["verbatim"])
        for proof in premise["proof_locations"]:
            get(proof)
        count += 1
    print(f"K05 premise validator: {count} verbatim statements; 0 errors; 0 quote warnings.",
          file=sys.stderr)


def fixed(value, places):
    scale = 10**places
    units, decimal = divmod(abs(value.numerator) * scale // value.denominator, scale)
    sign = "-" if value < 0 else ""
    return f"{sign}{units}.{decimal:0{places}d}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit exact raw terms, bounds, and signed shares")
    parser.add_argument("--terms", action="store_true", help="display each term in ppm and as a share")
    parser.add_argument("--check-quotes", metavar="REPO", type=Path, help="check pinned Git source lines")
    args = parser.parse_args()
    sys.set_int_max_str_digits(0)
    metadata = load("premises.json")
    data = load("inputs.json")
    result = calculations(data)
    if args.check_quotes:
        check_locations(metadata, args.check_quotes)

    outcomes = {}
    failures = 0
    used = Counter()
    for bound in metadata["bounds"]:
        label, key, scale = bound["id"], bound["calculation"], bound["scale"]
        parts = result[key]
        raw = total(parts)
        rounding = bound["rounding"]
        if rounding == "verified ceiling":
            computed = ticks(raw, scale)
        elif rounding in ("strict ceiling", "strict headline"):
            computed = ticks(raw, scale, strict=True)
        else:
            raise ValueError(f"unrecognized rounding mode {rounding}")
        published = F(int(bound["numerator"]), scale)
        match = F(computed, scale) == published
        failures += not match
        all_parts = parts | {"publication_margin": published - raw}
        used.update(all_parts)
        outcomes[label] = {
            "match": match, "published": str(published), "computed": str(F(computed, scale)),
            "raw": str(raw), "terms": {k: {"value": str(v), "share": str(v / published)}
                                      for k, v in all_parts.items()},
        }
        if not args.json:
            status = "MATCH" if match else "MISMATCH"
            print(f"{label}: {status} computed={computed}/{scale} published={bound['numerator']}/{scale}")
            if args.terms:
                for name, value in sorted(all_parts.items(), key=lambda kv: -abs(kv[1])):
                    print(f"  {name:24} {fixed(value * 10**6, 12):>20} ppm  "
                          f"{fixed(value / published * 100, 12):>18}%")
    require_equal("term metadata coverage", sorted(used), sorted(metadata["terms"]))
    main_gap = F(224202369437801, SCALE) - F(ticks(total(result["2091-117"]), SCALE), SCALE)
    require_equal("#2091 s=117 headroom against #2057 cap", main_gap, F(57489478, SCALE))
    if args.json:
        print(json.dumps(outcomes, indent=2))
    return int(bool(failures))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, subprocess.CalledProcessError) as error:
        print(f"ERROR {error}", file=sys.stderr)
        sys.exit(1)
