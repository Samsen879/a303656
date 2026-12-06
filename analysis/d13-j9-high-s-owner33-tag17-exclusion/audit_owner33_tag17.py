#!/usr/bin/env python3
"""Audit the full, frozen high-s owner-33/tag-17 one-prime sector."""
import argparse
from collections import Counter
from json import dumps, loads
from math import gcd, prod
from pathlib import Path

import audit_next_sector as core
import check_owner35 as frozen

TARGET = (33, 17)
PRIOR_SHA = "f44a92ef774843bc49bff1b6f51051e6db4ee1d8978ecb25ed50cd98499fa005"
DIVISOR_SHA = "d16d6485c1faa29eaad86035a49e183a042e41ce0b8d00bac42b06bba22d1e41"
STOCK_SHA = "9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878"
RAW_COUNT = 2512694805
LANE_COUNT = 101

# The second catalogue always incorporates the moving mod-17 selector
# on a live lane. Mod 19 is forced by the owner order and stays a tail test.
PRIMARY = ((11,), (11, 23), (23, 31, 37), (11, 23, 31, 37),
           (23, 31, 37, 61), (11, 23, 31, 37, 61))
INDEPENDENT = ((17,), (17, 11), (17, 11, 23), (17, 23, 37),
               (17, 11, 23, 37), (17, 11, 23, 37, 47))


def choose_wheel(masks, count, catalogue):
    def score(wheel):
        admitted = prod(len(masks[q][0]) for q in wheel)
        period = prod(masks[q][1] for q in wheel)
        return admitted*(2+count//period), wheel
    return min(catalogue, key=score)


def clipped_survivors(masks, count, catalogue, independent):
    if any(not entries for entries, _ in masks.values()):
        return [], [], 0, 0
    wheel = choose_wheel(masks, count, catalogue)
    periods = [masks[q][1] for q in wheel]
    frozen.check(len(set(periods)) == len(periods) and periods == list(wheel),
                 "wheel selected a nonmoving or repeated selector")
    offsets, period = core.wheel_plan(masks, wheel, independent)
    frozen.check(len(offsets) == prod(len(masks[q][0]) for q in wheel) and
                 period == prod(periods) and len(set(offsets)) == len(offsets) and
                 all(0 <= j < period for j in offsets),
                 "invalid wheel residues or period")
    tests = sorted(((set(entries), stride) for q, (entries, stride) in masks.items()
                    if q not in wheel), key=lambda row: 10000*len(row[0])//row[1])
    if independent:
        # Direct CRT idempotents, then each arithmetic progression separately.
        indices = sorted(j for off in offsets for j in range(off, count, period)
                         if all(j % stride in keep for keep, stride in tests))
    else:
        # Incremental CRT, then visit the complete periods and clipped tail.
        indices = []
        for base in range(0, count, period):
            for off in offsets:
                j = base+off
                if j >= count:
                    break
                if all(j % stride in keep for keep, stride in tests):
                    indices.append(j)
    return indices, list(wheel), core.clipped_visits(offsets, period, count), len(offsets)


def verify_prior(path):
    old = loads(frozen.pin(path.read_bytes(), PRIOR_SHA))
    frozen.check(old["target"] == [33, 1] and old["stock_fold_gcd"] == 1 and
                 old["known_divisor_sha256"] == DIVISOR_SHA and
                 old["lane_inventory_sha256"] == core.LANE_SHA and
                 old["reduced_stock_sha256"] == STOCK_SHA,
                 "prior owner-33 receipt has the wrong identity")
    expected = set(frozen.TABLE)-{(35, 1), (35, 17), (33, 1)}
    open_sectors = {tuple(key) for key in old["still_open"]}
    frozen.check(len(old["still_open"]) == 9 and expected == open_sectors and TARGET in open_sectors,
                 "wrong predecessor open-sector scope")
    return open_sectors


def check_endpoints(row, F, N, e_height, k_height):
    s, first, step, count = row
    E = F*s
    low_p = max(frozen.FLOOR, frozen.ceil_div(e_height[0], E))
    high_p = e_height[1]//E
    last = first+step*(count-1)
    e0, e1 = E*first, E*last
    frozen.check(count > 0 and first-step < low_p <= first <= last <= high_p < last+step and
                 e_height[0] <= e0 <= e1 <= e_height[1] and
                 k_height[0]*e1 <= N <= k_height[1]*e0 and
                 e0 % 96 == 17 and e0 % frozen.PHASE == frozen.ROOTS[17] and
                 first % frozen.ORDERS[33] == 1 and step % frozen.MODULUS == 0 and
                 step % frozen.ORDERS[33] == 0 and step % 17 != 0,
                 f"wrong exact clipping or signed lane at s={s}")


def audit(rows, F, native, modulus, e_height, k_height):
    N = native[0]
    masks_for = core.make_primary_masks(native)
    records, points = [], []
    shape = Counter()
    fold, visits, offsets = 1, [0, 0], [0, 0]
    for row in rows:
        s, first, step, count = row
        check_endpoints(row, F, N, e_height, k_height)
        E = F*s
        primary = masks_for(E, first, step)
        cleared = core.cleared_masks(E, first, step, native)
        frozen.check(primary == cleared and primary[17][1] == 17 and
                     primary[19][1] == 1 and first % 19 == 1,
                     f"owner-specific congruence mismatch at s={s}")
        shape["forced19_pass" if primary[19][0] else "forced19_fail"] += 1
        shape["live" if all(js for js, _ in primary.values()) else "empty_mask"] += 1
        js, w, work, build = clipped_survivors(primary, count, PRIMARY, False)
        js_alt, w_alt, work_alt, build_alt = clipped_survivors(cleared, count, INDEPENDENT, True)
        frozen.check(js == js_alt and len(js) == len(set(js)) and all(0 <= j < count for j in js),
                     f"independent clipped population differs at s={s}")
        visits[0] += work
        visits[1] += work_alt
        offsets[0] += build
        offsets[1] += build_alt
        section = [(s,j,first+step*j) for j in js]
        for _, j, p in section:
            frozen.check(gcd(p, modulus) == 1, f"nonunit actual stock intersection s={s}, j={j}, p={p}")
            fold = fold*p % modulus
        points.extend(section)
        records.append([*row, len(section), core.digest(section), w, w_alt, work, work_alt])
    factors = [p for _, _, p in points]
    whole_product = prod(factors)
    frozen.check([tuple(r[:4]) for r in records] == rows and
                 len(records) == LANE_COUNT and sum(r[3] for r in records) == RAW_COUNT and
                 sum(r[4] for r in records) == len(points) and
                 whole_product % modulus == fold and gcd(whole_product, modulus) == gcd(fold, modulus) == 1,
                 "sector coverage or whole stock product is wrong")
    frozen.check(points and gcd(prod(factors[:-1]), modulus) == 1,
                 "missing omission countercontrol")
    point_sha = core.digest(points)
    clipped_sha = core.digest(points[:-1])
    rows_sha = core.digest(rows)
    dropped_lane_sha = core.digest(rows[:-1])
    frozen.check(point_sha != clipped_sha and rows_sha != dropped_lane_sha,
                 "a truncated replay matched the complete address digest")
    return dict(per_lane=records, shape=shape, wheel_visits=visits, wheel_offsets_built=offsets,
                survivor_count=len(points), survivor_sha256=point_sha,
                last_survivor=points[-1], omitting_last_survivor_sha256=clipped_sha,
                sector_lane_sha256=rows_sha, omitted_last_lane=list(rows[-1]),
                omitting_last_lane_sha256=dropped_lane_sha, stock_fold_gcd=1,
                omitted_survivor_gcd=1, stock_individual_gcd=1, fold_hex=format(fold,"x")), points


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps", type=Path)
    parser.add_argument("handoff", type=Path)
    parser.add_argument("prior_receipt", type=Path)
    args = parser.parse_args()
    open_sectors = verify_prior(args.prior_receipt)
    handoff = loads(frozen.pin(args.handoff.read_bytes(), frozen.HANDOFF))
    packets, N, A, H, g, sigma, F, P, R, height_e, height_k = frozen.stock_inputs(args.caps.read_bytes(), handoff)
    native = N, A, H, g, sigma
    frozen.check(frozen.ORDERS[33] == 8208 == 432*19 and
                 all(q < frozen.FLOOR and frozen.trial_prime(q) for q in frozen.SQUARES),
                 "invalid selector floor or owner order")
    menu, table = core.reconstruct_inventory(packets, F, P, height_e)
    modulus = R[33]
    frozen.check(core.digest((s,) for s in menu) == DIVISOR_SHA and
                 frozen.hex_sha(modulus) == STOCK_SHA, "prior divisor or stock identity changed")
    result, points = audit(table[TARGET], F, native, modulus, height_e, height_k)
    s, j, p = points[0]
    E, e = F*s, F*s*p
    frozen.check(P % s == 0 and height_e[0] <= e <= height_e[1] and
                 height_k[0]*e <= N <= height_k[1]*e and e % 96 == 17 and
                 e % frozen.PHASE == frozen.ROOTS[17] and p % frozen.ORDERS[33] == 1
                 and all(frozen.local_read(E, p, q, *native) for q in frozen.SQUARES)
                 and N % e != 0 and modulus % p != 0, "bad native signed projection control")
    lower, flags = frozen.exact_read(frozen.ADVERSE_E, *native, *height_k, *height_e)
    frozen.check(flags == (False, False) and lower % 3**5 == 3**4, "bad exact-square adverse control")
    result.update(target=TARGET, prior_owner33_tag1_receipt_sha256=PRIOR_SHA,
                  known_divisors=len(menu), known_divisor_sha256=DIVISOR_SHA,
                  lane_inventory_sha256=core.LANE_SHA, reduced_stock_sha256=STOCK_SHA,
                  reduced_stock_bits=modulus.bit_length(), raw_addresses=RAW_COUNT,
                  raw_lanes=LANE_COUNT, native_projection_control=[s,j,p,17],
                  archived_nonsquare_divisor=frozen.ADVERSE_E,
                  still_open=sorted(open_sectors-{TARGET}))
    print(dumps(result,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
