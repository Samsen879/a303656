#!/usr/bin/env python3
"""Select and audit one further owner/sign sector of the frozen j=9 inventory."""
import argparse
from bisect import bisect_left
from functools import lru_cache
from hashlib import sha256
from itertools import product
from json import dumps, loads
from math import gcd, prod
from pathlib import Path

import check_owner35 as frozen

CLOSED = (35, 17)
TARGET = (35, 1)
LANE_SHA = "5f4760dc3cbd6fad89712a00436b7f0031918a9e2bde226039898bfded38347b"


def encode_rows(rows):
    return "".join(",".join(map(str, row))+"\n" for row in rows).encode("ascii")


def digest(rows):
    return sha256(encode_rows(rows)).hexdigest()


def split_mark(E, ell):
    power = 1
    while E % ell == 0:
        power *= ell
        E //= ell
    return power, E % ell


def make_primary_masks(native):
    @lru_cache(maxsize=None)
    def passing_p(ell, power, unit):
        # This E representative preserves both the removed prime power and
        # the remaining unit modulo ell, so frozen.local_read is unchanged.
        return {p for p in range(ell)
                if frozen.local_read(power*unit, p, ell, *native)}

    def masks(E, first, step):
        result = {}
        for ell in frozen.SQUARES:
            power, unit = split_mark(E, ell)
            passes = passing_p(ell, power, unit)
            period = ell//gcd(step, ell)
            entries = tuple(j for j in range(period) if (first+step*j) % ell in passes)
            result[ell] = entries, period
        return result
    return masks


def cleared_masks(E, first, step, native):
    """Independent inverse-free local test in the original radicands."""
    N, A, H, g, sigma = native
    masks = {}
    for ell, squares in frozen.SQUARES.items():
        power, unit = split_mark(E, ell)
        n = frozen.exact_div(N, power) % ell
        period = ell//gcd(step, ell)
        entries = []
        for j in range(period):
            p = (first+step*j) % ell
            den = unit*p % ell
            if den == 0:
                continue
            num = (g*n-13*H*E*p*den) % ell
            lower = (sigma*den**2-num**2) % ell
            upper = (lower+52*A*den**2) % ell
            if lower in squares and upper in squares:
                entries.append(j)
        masks[ell] = tuple(entries), period
    return masks


def independent_crt(masks, wheel):
    """Direct CRT with one idempotent coefficient per wheel period."""
    periods = [masks[q][1] for q in wheel]
    period = prod(periods)
    weights = [period//m * pow(period//m, -1, m) for m in periods]
    offsets = sorted(sum(x*w for x, w in zip(choice, weights)) % period
                     for choice in product(*(masks[q][0] for q in wheel)))
    frozen.check(len(offsets) == len(set(offsets)), "alternative wheel repeated an address")
    return offsets, period


def clipped_visits(offsets, period, count):
    full, tail = divmod(count, period)
    return full*len(offsets)+bisect_left(offsets, tail)


def wheel_plan(masks, wheel, independent=False):
    if any(not entries for entries, _ in masks.values()):
        return (), 1
    if independent:
        return independent_crt(masks, wheel)
    return frozen.wheel_offsets(masks[q] for q in wheel)


def prediction(rows, F, masks_for):
    visits = [0, 0]
    for s, first, step, count in rows:
        masks = masks_for(F*s, first, step)
        for ix, wheel in enumerate((frozen.WHEEL, frozen.ALT_WHEEL)):
            offsets, period = wheel_plan(masks, wheel)
            visits[ix] += clipped_visits(offsets, period, count)
    return visits


def survivors(count, masks, wheel, alternate):
    offsets, period = wheel_plan(masks, wheel, alternate)
    tail = [(set(entries), stride) for p, (entries, stride) in masks.items() if p not in wheel]
    if alternate:
        return sorted(j for start in offsets for j in range(start, count, period)
                      if all(j % stride in entries for entries, stride in tail))
    result = []
    for base in range(0, count, period) if offsets else ():
        for start in offsets:
            j = base+start
            if j >= count:
                break
            if all(j % stride in entries for entries, stride in tail):
                result.append(j)
    return result


def reconstruct_inventory(packets, F, P, height_e):
    menu = frozen.bounded_menu(packets, frozen.LOW_S+1, frozen.WIDE_S)
    frozen.check(len(menu) == 3260 and
                 menu == [s for s in frozen.bounded_products(packets, frozen.WIDE_S)
                          if s > frozen.LOW_S] and all(P % s == 0 for s in menu),
                 "wrong frozen known-divisor inventory")
    table = {(i, t): [r for s in menu if (r := frozen.lane(s, F*s, i, t, height_e)) is not None]
             for i, t in frozen.TABLE}
    lane_sha = digest((i,t,*row) for (i,t), rows in table.items() for row in rows)
    frozen.check(lane_sha == LANE_SHA, "frozen lane digest mismatch")
    return menu, table


def audit(rows, owner_stock, F, native, masks_for):
    address_rows, lane_rows = [], []
    fold = 1
    visit_counts = [0, 0]
    for s, first, step, count in rows:
        masks = masks_for(F*s, first, step)
        other_masks = cleared_masks(F*s, first, step, native)
        frozen.check(masks == other_masks, f"cleared-square masks differ for s={s}")
        idx = survivors(count, masks, frozen.WHEEL, False)
        idx_alt = survivors(count, other_masks, frozen.ALT_WHEEL, True)
        frozen.check(idx == idx_alt and
                     all(0 <= j < count for j in idx) and len(idx) == len(set(idx)),
                     f"independent wheel or bounds disagree for s={s}")
        p_rows = [(s, j, first+step*j) for j in idx]
        for _, _, p in p_rows:
            frozen.check(gcd(p, owner_stock) == 1, f"nonunit stock intersection at s={s}, p={p}")
            fold = fold*p % owner_stock
        for ix, (wheel, local) in enumerate(((frozen.WHEEL, masks), (frozen.ALT_WHEEL, other_masks))):
            offsets, period = wheel_plan(local, wheel, ix == 1)
            visit_counts[ix] += clipped_visits(offsets, period, count)
        address_rows.extend(p_rows)
        lane_rows.append([s, first, step, count, len(idx), digest(p_rows)])
    factors = [p for _, _, p in address_rows]
    frozen.check(prod(factors) % owner_stock == fold and gcd(fold, owner_stock) == 1,
                 "direct product and modular gcd disagree")
    frozen.check(lane_rows and address_rows, "missing independent control")
    # A unit product would still be a unit after omission. The expected
    # survivor and lane addresses, not the final gcd alone, bind completeness.
    omitted_sha = digest(address_rows[:-1])
    frozen.check(omitted_sha != digest(address_rows), "last-address omission was undetected")
    return lane_rows, address_rows, fold, visit_counts, omitted_sha


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps", type=Path)
    parser.add_argument("handoff", type=Path)
    parser.add_argument("--estimate-only", action="store_true")
    args = parser.parse_args()
    h = loads(frozen.pin(args.handoff.read_bytes(), frozen.HANDOFF))
    packets, N, A, H, g, sigma, F, P, R, height_e, height_k = frozen.stock_inputs(args.caps.read_bytes(), h)
    native = N, A, H, g, sigma
    frozen.check(all(q < frozen.FLOOR and frozen.trial_prime(q) for q in frozen.SQUARES), "bad selector primes")
    menu, table = reconstruct_inventory(packets, F, P, height_e)
    masks_for = make_primary_masks(native)
    estimates = []
    for (i, t), rows in table.items():
        if (i,t) != CLOSED:
            visits = prediction(rows, F, masks_for)
            estimates.append([i, t, len(rows), sum(r[3] for r in rows), *visits])
    owner, tag, *_ = choice = min(estimates, key=lambda row: (row[-2]+row[-1], row[0], row[1]))
    frozen.check((owner, tag) == TARGET, "predicted sector differs from the fixed receipt target")
    result = {"selection_metric": "primary plus alternate clipped wheel visits",
              "lane_inventory_sha256": LANE_SHA, "known_divisor_sha256": digest((s,) for s in menu),
              "known_divisors": len(menu), "previously_verified": list(CLOSED),
              "predictions": estimates, "selected": choice}
    if not args.estimate_only:
        modulus = R[owner]
        rows = table[owner, tag]
        lanes, addresses, fold, visits, omitted_sha = audit(rows, modulus, F, native, masks_for)
        frozen.check(visits == choice[-2:] and len(lanes) == choice[2],
                     "audit coverage disagrees with the selected inventory")
        s, j, p = addresses[0]
        E, e = F*s, F*s*p
        frozen.check(P % s == 0 and height_e[0] <= e <= height_e[1] and
                     e % 96 == tag and e % frozen.PHASE == frozen.ROOTS[tag] and
                     p % frozen.ORDERS[owner] == 1 and
                     all(frozen.local_read(E, p, q, *native) for q in frozen.SQUARES) and
                     N % e != 0 and modulus % p != 0 and e % 96 != 17,
                     "bad signed projection control")
        lower, flags = frozen.exact_read(frozen.ADVERSE_E, *native, *height_k, *height_e)
        frozen.check(flags == (False, False) and lower % 3**5 == 3**4,
                     "bad original exact-quotient control")
        result.update(selected_stock_sha256=frozen.hex_sha(modulus), selected_stock_bits=modulus.bit_length(),
                      survivor_count=len(addresses), survivor_sha256=digest(addresses),
                      omitting_last_survivor_sha256=omitted_sha, last_survivor=list(addresses[-1]),
                      modular_fold_hex=format(fold, "x"), stock_fold_gcd=gcd(fold, modulus),
                      independent_per_address_gcds=1, per_lane=lanes,
                      native_projection_control={"s":s, "j":j, "p":p, "tag":tag,
                                                 "stock_gcd":gcd(p,modulus), "exact_quotient":False},
                      nominal_high_s_bounds=[frozen.LOW_S+1, frozen.WIDE_S],
                      archived_exact_quotient_nonsquare_control=frozen.ADVERSE_E,
                      open_sectors=[list(key) for key in frozen.TABLE if key not in (CLOSED, (owner,tag))])
    print(dumps(result, sort_keys=True, separators=(",", ":")))


if __name__ == "__main__":
    main()
