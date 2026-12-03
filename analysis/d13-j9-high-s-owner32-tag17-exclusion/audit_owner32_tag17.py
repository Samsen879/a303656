#!/usr/bin/env python3
"""Replay the whole fixed-U j=9 high-s owner-32/tag-17 sector."""
import argparse
from collections import Counter
from json import dumps, loads
from math import gcd, prod
from pathlib import Path

import audit_next_sector as core
import audit_owner32_tag1 as tiles
import audit_owner33_tag17 as wheel
import check_owner35 as frozen

TARGET = (32, 17)
PRIOR_SHA = "e58f9a7114423ddc86de52063905ac78ea1852ecddf7a25823bf12f82b9eca68"
LANE_COUNT, RAW_COUNT = 108, 2808305974


def predecessor(path):
    r = loads(frozen.pin(path.read_bytes(), PRIOR_SHA))
    opened = {tuple(key) for key in r["still_open"]}
    expected = {(i,t) for i,t in frozen.TABLE if i in (29,30,31)} | {TARGET}
    frozen.check(r["target"] == [32,1] and r["reduced_stock_gcd"] == 1 and
                 r["known_divisor_sha256"] == tiles.DIVISOR_SHA and
                 r["lane_inventory_sha256"] == core.LANE_SHA and
                 r["reduced_stock_sha256"] == tiles.STOCK_SHA and
                 len(r["still_open"]) == 7 and opened == expected, "predecessor scope or stock mismatch")
    return opened


def check_lane(row, F, N, e_height, k_height):
    s, first, step, count = row
    E = F*s
    last = first+step*(count-1)
    e_first, e_last = E*first, E*last
    lower_p = max(frozen.FLOOR, frozen.ceil_div(e_height[0], E))
    upper_p = e_height[1]//E
    frozen.check(count > 0 and first-step < lower_p <= first <= last <= upper_p < last+step
                 and e_height[0] <= e_first <= e_last <= e_height[1]
                 and k_height[0]*e_last <= N <= k_height[1]*e_first
                 and e_first % 96 == 17 and e_first % frozen.PHASE == frozen.ROOTS[17]
                 and first % frozen.ORDERS[32] == 1
                 and step % frozen.MODULUS == step % frozen.ORDERS[32] == 0,
                 f"wrong physical or signed lane for s={s}")


def audit(rows, F, native, modulus, e_height, k_height):
    masks_for = core.make_primary_masks(native)
    records, points, partitions = [], [], []
    shape = Counter()
    fold, visits = 1, [0, 0]
    moving, shifted = None, None
    for row in rows:
        s, first, step, count = row
        E = F*s
        check_lane(row, F, native[0], e_height, k_height)
        masks = masks_for(E, first, step)
        residues_19 = [(first+step*j) % 19 for j in range(19)]
        direct_19 = tuple(j for j, p in enumerate(residues_19)
                          if frozen.local_read(E,p,19,*native))
        frozen.check(first % 17 == 1 and step % 17 == 0 and masks[17][1] == 1
                     and gcd(step,19) == 1 and len(set(residues_19)) == 19
                     and masks[19] == (direct_19,19), f"incorrect native 17/19 mask at s={s}")
        shape["fixed17_pass" if masks[17][0] else "fixed17_fail"] += 1
        shape["live" if all(entries for entries,_ in masks.values()) else "empty_mask"] += 1
        primary, primes, work, _ = wheel.clipped_survivors(masks,count,wheel.PRIMARY,False)
        tiled, cert = tiles.cleared_tiles(E,first,step,count,native,masks)
        frozen.check(primary == tiled and len(set(primary)) == len(primary)
                     and all(0 <= j < count for j in primary),
                     f"full-lane and independently cleared tiled reads differ at s={s}")
        # Check whether the actual second tile would be changed if its
        # moving mask were copied unshifted from the first tile.
        if shifted is None and primary:
            for lo,hi,*_ in cert[1:]:
                actual = tiles.shifted_masks(masks,lo)[19][0]
                changed = set(actual)^set(direct_19)
                j = next((j for j in sorted(changed) if j < hi-lo), None)
                if j is not None:
                    p = first+step*(lo+j)
                    passed = frozen.local_read(E,p,19,*native)
                    frozen.check(passed == (j in actual) and passed != (j in direct_19),
                                 "unshifted mask mutation not distinguished")
                    shifted = [s,lo,j,p,passed,j in direct_19]
                    break
        if moving is None:
            moving = tiles.varying_19_control(row,primary,masks)
        partitions.extend((s,lo,hi) for lo,hi,*_ in cert)
        visits[0] += work
        visits[1] += sum(tile[3] for tile in cert)
        addresses = [(s,j,first+step*j) for j in primary]
        for _,j,p in addresses:
            frozen.check(gcd(p,modulus) == 1, f"nonunit stock at s={s}, j={j}, p={p}")
            fold = fold*p % modulus
        points.extend(addresses)
        records.append([*row,len(addresses),core.digest(addresses),primes,work,cert])
    frozen.check([tuple(row[:4]) for row in records] == rows
                 and len(rows) == LANE_COUNT and sum(row[3] for row in rows) == RAW_COUNT
                 and sum(hi-lo for _,lo,hi in partitions) == RAW_COUNT
                 and sum(row[4] for row in records) == len(points), "incomplete frozen lane coverage")
    direct = prod(p for _,_,p in points)
    frozen.check(direct % modulus == fold and gcd(direct,modulus) == gcd(fold,modulus) == 1,
                 "exact stock product disagrees with the fold")

    lengths = {s:count for s,_,_,count in rows}
    interior = next((point for point in points if 0 < point[1] < lengths[point[0]]-1),None)
    frozen.check(interior and moving and shifted, "missing native mask or omission controls")
    s,j,_ = interior
    count = lengths[s]
    gap = [(0,j),(j+1,count)]
    overlap = [(0,j+1),(j,count)]
    omitted = [point for point in points if point != interior]
    point_sha, omit_sha = core.digest(points),core.digest(omitted)
    lane_sha, omit_lane_sha = core.digest(rows),core.digest(rows[:-1])
    frozen.check(tiles.covers(count,[(0,j),(j,count)]) and not tiles.covers(count,gap)
                 and not tiles.covers(count,overlap) and len(omitted) == len(points)-1
                 and point_sha != omit_sha and lane_sha != omit_lane_sha
                 and gcd(prod(p for _,_,p in omitted),modulus) == 1, "missing gap/omission rejection")
    return dict(per_lane=records, lane_shape=shape, wheel_visits=visits, raw_tiles=len(partitions),
                partition_sha256=core.digest(partitions), survivor_count=len(points),
                survivor_sha256=point_sha, omitting_survivor_sha256=omit_sha, omitted_survivor=interior,
                omitted_survivor_product_gcd=1, gap_intervals=gap, overlap_intervals=overlap,
                sector_lane_sha256=lane_sha, omitting_last_lane_sha256=omit_lane_sha,
                omitted_last_lane=rows[-1], moving_19_control=moving,
                unshifted_19_retile_control=shifted, stock_fold_gcd=1,
                stock_individual_gcd=1, fold_hex=format(fold,"x")), points


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps", type=Path)
    parser.add_argument("handoff", type=Path)
    parser.add_argument("prior_receipt", type=Path)
    args = parser.parse_args()
    opened = predecessor(args.prior_receipt)
    handoff = loads(frozen.pin(args.handoff.read_bytes(),frozen.HANDOFF))
    packets,N,A,H,g,sigma,F,P,R,height_e,height_k = frozen.stock_inputs(args.caps.read_bytes(),handoff)
    native = N,A,H,g,sigma
    frozen.check(frozen.ORDERS[32] == 7344 == 432*17 and
                 all(q < frozen.FLOOR and frozen.trial_prime(q) for q in frozen.SQUARES),
                 "wrong native order or selector primes")
    menu, table = core.reconstruct_inventory(packets,F,P,height_e)
    modulus = R[32]
    frozen.check(core.digest((s,) for s in menu) == tiles.DIVISOR_SHA and
                 frozen.hex_sha(modulus) == tiles.STOCK_SHA, "changed divisor or reduced stock bytes")
    result, points = audit(table[TARGET],F,native,modulus,height_e,height_k)
    s,j,p = points[0]
    E,e = F*s,F*s*p
    frozen.check(P % s == 0 and height_e[0] <= e <= height_e[1] and
                 height_k[0]*e <= N <= height_k[1]*e and e % 96 == 17
                 and e % frozen.PHASE == frozen.ROOTS[17] and p % frozen.ORDERS[32] == 1
                 and all(frozen.local_read(E,p,q,*native) for q in frozen.SQUARES)
                 and N % e != 0 and modulus % p != 0, "wrong native signed projection control")
    ms,_,bad,_,good,_ = result["moving_19_control"]
    frozen.check(bad % 17 == good % 17 == 1 and
                 not frozen.local_read(F*ms,bad,19,*native) and
                 frozen.local_read(F*ms,good,19,*native), "bad native varying mod-19 control")
    lower, flags = frozen.exact_read(frozen.ADVERSE_E,*native,*height_k,*height_e)
    frozen.check(flags == (False,False) and lower % 3**5 == 3**4, "wrong exact-square adverse control")
    result.update(target=TARGET, raw_lanes=LANE_COUNT, raw_addresses=RAW_COUNT, known_divisors=len(menu),
                  known_divisor_sha256=tiles.DIVISOR_SHA, lane_inventory_sha256=core.LANE_SHA,
                  reduced_stock_sha256=tiles.STOCK_SHA, reduced_stock_bits=modulus.bit_length(),
                  prior_owner32_tag1_receipt_sha256=PRIOR_SHA,
                  native_projection_control=[s,j,p,17], archived_nonsquare_divisor=frozen.ADVERSE_E,
                  still_open=sorted(opened-{TARGET}))
    print(dumps(result,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
