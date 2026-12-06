#!/usr/bin/env python3
"""Audit the full fixed-U j=9 high-s owner-32/tag-1 sector."""
import argparse
from collections import Counter
from json import dumps, loads
from math import gcd, prod
from pathlib import Path

import audit_next_sector as core
import audit_owner33_tag17 as wheel
import check_owner35 as frozen

TARGET = (32, 1)
PRIOR_SHA = "b48395007eb48213bc7685f70355b3852790a2a6546b8095371d940a291cc497"
DIVISOR_SHA = "d16d6485c1faa29eaad86035a49e183a042e41ce0b8d00bac42b06bba22d1e41"
STOCK_SHA = "d62c22055a99693716c7bd67cd4ebf0073bf6a0744f851d9e79945996a304837"
LANE_COUNT, RAW_COUNT = 141, 802194407

# In this owner, 17 is constant and 19 moves. The cleared path places
# the moving test inside its CRT and reads each tile at its actual origin.
ALT_WHEELS = ((19,), (19, 11), (19, 11, 23), (19, 23, 37),
              (19, 11, 23, 37), (19, 11, 23, 37, 47))


def verify_prior(path):
    r = loads(frozen.pin(path.read_bytes(), PRIOR_SHA))
    opened = {tuple(row) for row in r["still_open"]}
    frozen.check(r["target"] == [33,17] and r["stock_fold_gcd"] == 1 and
                 r["known_divisor_sha256"] == DIVISOR_SHA and r["lane_inventory_sha256"] == core.LANE_SHA
                 and opened == {(i,t) for i,t in frozen.TABLE if i in (29,30,31,32)} and
                 len(r["still_open"]) == 8, "wrong immediate predecessor scope")
    return opened


def covers(count, tiles):
    cursor = 0
    for lo, hi in tiles:
        if lo != cursor or not lo < hi <= count:
            return False
        cursor = hi
    return cursor == count


def check_endpoints(row, F, N, e_height, k_height):
    s, first, step, count = row
    E = F*s
    p_lo = max(frozen.FLOOR, frozen.ceil_div(e_height[0], E))
    p_hi = e_height[1]//E
    last = first+step*(count-1)
    e0, e1 = E*first, E*last
    frozen.check(count > 0 and first-step < p_lo <= first <= last <= p_hi < last+step and
                 e_height[0] <= e0 <= e1 <= e_height[1] and
                 k_height[0]*e1 <= N <= k_height[1]*e0 and
                 e0 % 96 == 1 and e0 % frozen.PHASE == frozen.ROOTS[1] and
                 first % frozen.ORDERS[32] == 1 and step % frozen.MODULUS == 0 and
                 step % frozen.ORDERS[32] == 0 and step % 19 != 0,
                 f"wrong owner-32 lane, incl. heights, at s={s}")


def shifted_masks(masks, shift):
    return {q:(tuple(sorted((j-shift) % period for j in entries)),period)
            for q,(entries,period) in masks.items()}


def cleared_tiles(E, first, step, count, native, masks):
    mid = count//2
    tiles = [(0,mid),(mid,count)] if mid else [(0,count)]
    frozen.check(covers(count, tiles), "tiles do not partition the full lane")
    all_indices, receipt = [], []
    for lo, hi in tiles:
        cleared = core.cleared_masks(E, first+step*lo, step, native)
        frozen.check(cleared == shifted_masks(masks, lo),
                     "cleared-denominator masks disagree at the independently shifted origin")
        idx, primes, visits, _ = wheel.clipped_survivors(cleared, hi-lo, ALT_WHEELS, True)
        all_indices.extend(lo+j for j in idx)
        receipt.append([lo,hi,primes,visits,len(idx)])
    return all_indices, receipt


def varying_19_control(row, indices, masks):
    s, first, step, count = row
    if not indices:
        return None
    mask, period = masks[19]
    # A unit address that fails the mod-19 test shares this lane
    # with a point that passes all tests.
    bad = next((j for j in range(min(count,period))
                if j not in mask and (first+step*j) % 19), None)
    if bad is None:
        return None
    good = indices[0]
    return [s, bad, first+step*bad, good, first+step*good, list(mask)]


def audit(rows, F, native, modulus, e_height, k_height):
    N = native[0]
    masks_for = core.make_primary_masks(native)
    records, points, partitions = [], [], []
    shape = Counter()
    visit_totals = [0, 0]
    fold = 1
    moving = None
    for row in rows:
        s, first, step, count = row
        check_endpoints(row, F, N, e_height, k_height)
        E = F*s
        primary = masks_for(E, first, step)
        frozen.check(primary[17][1] == 1 and first % 17 == 1 and primary[19][1] == 19,
                     f"wrong fixed or moving owner-32 gate at s={s}")
        shape["fixed17_pass" if primary[17][0] else "fixed17_fail"] += 1
        shape["all_masks_nonempty" if all(js for js,_ in primary.values()) else "empty_mask"] += 1
        indices, primes, visits, _ = wheel.clipped_survivors(primary, count, wheel.PRIMARY, False)
        alternate, tiles = cleared_tiles(E, first, step, count, native, primary)
        frozen.check(indices == alternate and len(indices) == len(set(indices)) and
                     all(0 <= j < count for j in indices), f"independent tile coverage differs at s={s}")
        if moving is None:
            moving = varying_19_control(row, indices, primary)
        visit_totals[0] += visits
        visit_totals[1] += sum(tile[3] for tile in tiles)
        partitions.extend((s,lo,hi) for lo,hi,*_ in tiles)
        addresses = [(s,j,first+step*j) for j in indices]
        for _, j, p in addresses:
            frozen.check(gcd(p, modulus) == 1, f"nonunit actual stock: s={s}, j={j}, p={p}")
            fold = fold*p % modulus
        points.extend(addresses)
        records.append([*row,len(addresses),core.digest(addresses),primes,visits,tiles])
    frozen.check([tuple(row[:4]) for row in records] == rows and len(records) == LANE_COUNT and
                 sum(row[3] for row in records) == RAW_COUNT and
                 sum(hi-lo for _,lo,hi in partitions) == RAW_COUNT and
                 sum(row[4] for row in records) == len(points), "raw sector coverage differs")
    exact_product = prod(p for _,_,p in points)
    frozen.check(exact_product % modulus == fold and gcd(exact_product,modulus) == gcd(fold,modulus) == 1,
                 "whole stock gcd or direct-product mismatch")

    lengths = {s:count for s,_,_,count in rows}
    interior = next((point for point in points if 0 < point[1] < lengths[point[0]]-1), None)
    frozen.check(moving is not None and interior is not None, "no genuine moving or gap control")
    gap_s, gap_j, gap_p = interior
    size = lengths[gap_s]
    broken = [(0,gap_j),(gap_j+1,size)]
    overlap = [(0,gap_j+1),(gap_j,size)]
    truncated_points = [point for point in points if point != interior]
    survivor_sha = core.digest(points)
    truncated_sha = core.digest(truncated_points)
    row_sha, dropped_row_sha = core.digest(rows), core.digest(rows[:-1])
    frozen.check(not covers(size,broken) and not covers(size,overlap) and covers(size,[(0,gap_j),(gap_j,size)])
                 and len(truncated_points) == len(points)-1 and survivor_sha != truncated_sha and
                 row_sha != dropped_row_sha and gcd(prod(p for _,_,p in truncated_points),modulus) == 1,
                 "a real gap, overlap or omission escaped the controls")
    result = dict(per_lane=records, lane_shape=shape, wheel_visits=visit_totals,
                  raw_tiles=len(partitions), partition_sha256=core.digest(partitions),
                  moving_19_control=moving, survivor_count=len(points), survivor_sha256=survivor_sha,
                  omitted_real_survivor=interior, omitting_real_survivor_sha256=truncated_sha,
                  gap_intervals=broken, overlap_intervals=overlap, omitted_survivor_product_gcd=1,
                  omitting_last_lane_sha256=dropped_row_sha, omitted_last_lane=rows[-1],
                  sector_lane_sha256=row_sha, reduced_stock_gcd=1, individual_stock_gcd=1,
                  fold_hex=format(fold,"x"))
    return result, points


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps", type=Path)
    parser.add_argument("handoff", type=Path)
    parser.add_argument("prior_receipt", type=Path)
    args = parser.parse_args()
    opened = verify_prior(args.prior_receipt)
    handoff = loads(frozen.pin(args.handoff.read_bytes(), frozen.HANDOFF))
    packets,N,A,H,g,sigma,F,P,R,height_e,height_k = frozen.stock_inputs(args.caps.read_bytes(),handoff)
    native = N,A,H,g,sigma
    frozen.check(frozen.ORDERS[32] == 7344 == 432*17 and
                 all(q < frozen.FLOOR and frozen.trial_prime(q) for q in frozen.SQUARES),
                 "wrong owner order or selector primes")
    menu, table = core.reconstruct_inventory(packets,F,P,height_e)
    frozen.check(core.digest((s,) for s in menu) == DIVISOR_SHA, "prior bounded stock inventory changed")
    modulus = R[32]
    frozen.check(frozen.hex_sha(modulus) == STOCK_SHA, "wrong reduced owner-32 stock")
    result, points = audit(table[TARGET],F,native,modulus,height_e,height_k)
    s,j,p = points[0]
    E,e = F*s,F*s*p
    frozen.check(P % s == 0 and height_e[0] <= e <= height_e[1] and
                 height_k[0]*e <= N <= height_k[1]*e and e % 96 == 1 and e % frozen.PHASE == frozen.ROOTS[1]
                 and p % frozen.ORDERS[32] == 1 and all(frozen.local_read(E,p,q,*native) for q in frozen.SQUARES)
                 and N % e != 0 and modulus % p != 0, "bad native signed projection control")
    ms,_,bad,_,good,_ = result["moving_19_control"]
    frozen.check(bad % 17 == good % 17 == 1 and not frozen.local_read(F*ms,bad,19,*native)
                 and frozen.local_read(F*ms,good,19,*native), "wrong moving-gate countercontrol")
    lower, flags = frozen.exact_read(frozen.ADVERSE_E,*native,*height_k,*height_e)
    frozen.check(flags == (False,False) and lower % 3**5 == 3**4, "wrong native exact-square control")
    result.update(target=TARGET, prior_owner33_tag17_receipt_sha256=PRIOR_SHA,
                  known_divisors=len(menu), known_divisor_sha256=DIVISOR_SHA,
                  lane_inventory_sha256=core.LANE_SHA, raw_lanes=LANE_COUNT, raw_addresses=RAW_COUNT,
                  reduced_stock_sha256=frozen.hex_sha(modulus), reduced_stock_bits=modulus.bit_length(),
                  native_projection_control=[s,j,p,1], archived_nonsquare_divisor=frozen.ADVERSE_E,
                  still_open=sorted(opened-{TARGET}))
    print(dumps(result,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
