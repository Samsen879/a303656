#!/usr/bin/env python3
"""Audit the final original fixed-U j=9 high-s owner-29/tag-1 sector."""
import argparse
from collections import Counter
from json import dumps,loads
from math import gcd,lcm,prod
from pathlib import Path

import audit_next_sector as core
import audit_owner29_tag17 as plan
import audit_owner32_tag1 as tiles
import audit_owner33_tag17 as wheel
import check_owner35 as frozen

TARGET = (29,1)
PRIOR_SHA = "673805117ace616efca7557297424d94a435af5b5e57fc8ca66d8b9d826bd55a"
LANE_COUNT,RAW_COUNT = 422,8884312020
VISITS = [17872989,40836939]


def predecessor(path):
    old = loads(frozen.pin(path.read_bytes(),PRIOR_SHA))
    frozen.check(old["target"] == [30,1] and old["stock_fold_gcd"] == 1 and
                 old["known_divisor_sha256"] == tiles.DIVISOR_SHA and old["lane_inventory_sha256"] == core.LANE_SHA and
                 old["still_open"] == [[29,1]] and old["ledger"] ==
                 {"before_open":[[29,1],[30,1]],"closed_now":[30,1],"after_open":[[29,1]]} and
                 [29,1,LANE_COUNT,RAW_COUNT,*VISITS] in old["exact_workload_rank"],
                 "predecessor does not certify the singleton open sector")
    return old["still_open"]


def check_lane(row,F,native,height_e,height_k):
    N,_,H,g,sigma = native
    s,first,step,count = row
    E = F*s
    last = first+step*(count-1)
    e0,e1 = E*first,E*last
    lo = max(frozen.FLOOR,frozen.ceil_div(height_e[0],E))
    hi = height_e[1]//E
    phase = frozen.PHASE
    frozen.check(count > 0 and first-step < lo <= first <= last <= hi < last+step
                 and height_e[0] <= e0 <= e1 <= height_e[1]
                 and height_k[0]*e1 <= N <= height_k[1]*e0
                 and step == plan.STEP and first % frozen.ORDERS[29] == 1 and g % phase == 0,
                 f"wrong physical bounds or original signed lane at s={s}")
    for e in (e0,e1):
        trace = 13*(H % phase)*(e % phase)
        frozen.check(e % 96 == 1 and e % phase == frozen.ROOTS[1]
                     and (sigma-trace*trace) % phase == 3**18,
                     f"wrong inherited tag-1 or j=9 residue at s={s}")
    return e0,e1


def audit(rows,F,native,modulus,height_e,height_k):
    read_masks = core.make_primary_masks(native)
    points,records,partition = [],[],[]
    shape = Counter()
    fold,visits = 1,[0,0]
    moving,stale,neighbors = None,None,None
    for row in rows:
        s,first,step,count = row
        E = F*s
        e0,e1 = check_lane(row,F,native,height_e,height_k)
        if neighbors is None:
            before,after = e0-E*step,e1+E*step
            if 0 < before < height_e[0] and height_e[1] < after:
                frozen.check(height_k[1]*before < native[0] < height_k[0]*after,
                             "actual exterior neighbor did not fail the quotient cut")
                neighbors = [s,before,e0,e1,after]
        masks = read_masks(E,first,step)
        residues = [(first+step*j) % 19 for j in range(19)]
        direct = tuple(j for j,p in enumerate(residues) if frozen.local_read(E,p,19,*native))
        fixed = frozen.local_read(E,1,17,*native)
        frozen.check(first % 17 == 1 and step % 17 == 0 and masks[17] == (((0,) if fixed else ()),1)
                     and gcd(step,19) == 1 and len(set(residues)) == 19 and masks[19] == (direct,19),
                     f"wrong actual constant-17 or moving-19 test at s={s}")
        shape["fixed17_pass" if fixed else "fixed17_fail"] += 1
        shape["live" if all(js for js,_ in masks.values()) else "empty_mask"] += 1
        js,qs,work,_ = wheel.clipped_survivors(masks,count,wheel.PRIMARY,False)
        other,cover = plan.alternate(E,first,step,count,native,masks)
        frozen.check(js == other and len(set(js)) == len(js) and all(0 <= j < count for j in js),
                     f"independent complete-lane and tiled populations differ at s={s}")
        if moving is None or stale is None:
            mm,ss = plan.mask_controls(E,row,js,cover,masks,native)
            moving,stale = moving or mm,stale or ss
        segment = [(s,j,first+step*j) for j in js]
        for _,j,p in segment:
            frozen.check(gcd(p,modulus) == 1, f"nonunit reduced-stock address at s={s}, j={j}, p={p}")
            fold = fold*p % modulus
        points.extend(segment)
        records.append([*row,len(segment),core.digest(segment),qs,work,cover])
        partition.extend((s,lo,hi) for lo,hi,*_ in cover)
        visits[0] += work
        visits[1] += sum(tile[3] for tile in cover)
    exact = prod(p for _,_,p in points)
    frozen.check([tuple(r[:4]) for r in records] == rows and len(rows) == LANE_COUNT
                 and sum(r[3] for r in records) == sum(hi-lo for _,lo,hi in partition) == RAW_COUNT
                 and sum(r[4] for r in records) == len(points) and visits == VISITS
                 and exact % modulus == fold and gcd(exact,modulus) == gcd(fold,modulus) == 1,
                 "raw lanes, exact work or stock fold differ")
    lengths = {s:count for s,_,_,count in rows}
    dropped = next((point for point in points if 0 < point[1] < lengths[point[0]]-1),None)
    frozen.check(dropped is not None and moving and stale and neighbors,"missing native adverse controls")
    s,j,_ = dropped
    gap,overlap = [(0,j),(j+1,lengths[s])],[(0,j+1),(j,lengths[s])]
    fewer = [point for point in points if point != dropped]
    sha,fewer_sha = core.digest(points),core.digest(fewer)
    lane_sha,drop_lane_sha = core.digest(rows),core.digest(rows[:-1])
    frozen.check(tiles.covers(lengths[s],[(0,j),(j,lengths[s])]) and
                 not tiles.covers(lengths[s],gap) and not tiles.covers(lengths[s],overlap)
                 and len(fewer) == len(points)-1 and sha != fewer_sha and lane_sha != drop_lane_sha
                 and gcd(prod(p for _,_,p in fewer),modulus) == 1,
                 "genuine gap, overlap or omission was not distinguished")
    return dict(per_lane=records,lane_shape=shape,raw_tiles=len(partition),partition_sha256=core.digest(partition),
                wheel_visits=visits,survivor_count=len(points),survivor_sha256=sha,
                omitting_survivor_sha256=fewer_sha,omitted_survivor=dropped,omitted_survivor_product_gcd=1,
                sector_lane_sha256=lane_sha,omitting_last_lane_sha256=drop_lane_sha,omitted_last_lane=rows[-1],
                gap_intervals=gap,overlap_intervals=overlap,moving_19_control=moving,stale_19_tile_control=stale,
                physical_neighbor_control=neighbors,stock_individual_gcd=1,stock_fold_gcd=1,
                fold_hex=format(fold,"x")),points


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps",type=Path)
    parser.add_argument("handoff",type=Path)
    parser.add_argument("prior_receipt",type=Path)
    args = parser.parse_args()
    before = predecessor(args.prior_receipt)
    handoff = loads(frozen.pin(args.handoff.read_bytes(),frozen.HANDOFF))
    packets,N,A,H,g,sigma,F,P,R,height_e,height_k = frozen.stock_inputs(args.caps.read_bytes(),handoff)
    native = N,A,H,g,sigma
    order = frozen.ORDERS[29]
    frozen.check(order == 2448 == 144*17 and plan.STEP == lcm(order,frozen.MODULUS) and
                 all(q < frozen.FLOOR and frozen.trial_prime(q) for q in frozen.SQUARES),
                 "wrong native order, step, or selector primes")
    menu,table = core.reconstruct_inventory(packets,F,P,height_e)
    modulus = R[29]
    frozen.check(core.digest((s,) for s in menu) == tiles.DIVISOR_SHA and
                 frozen.hex_sha(modulus) == plan.STOCK_SHA,"wrong reduced stock or exact divisor inventory")
    result,points = audit(table[TARGET],F,native,modulus,height_e,height_k)
    s,j,p = points[0]
    E,e = F*s,F*s*p
    frozen.check(P % s == 0 and height_e[0] <= e <= height_e[1] and
                 height_k[0]*e <= N <= height_k[1]*e and e % 96 == 1 and e % frozen.PHASE == frozen.ROOTS[1]
                 and p % order == 1 and all(frozen.local_read(E,p,q,*native) for q in frozen.SQUARES)
                 and N % e != 0 and modulus % p != 0,"wrong native tag-1 projection control")
    ms,_,bad,_,good,_ = result["moving_19_control"]
    frozen.check(bad % 17 == good % 17 == 1 and not frozen.local_read(F*ms,bad,19,*native) and
                 frozen.local_read(F*ms,good,19,*native),"bad actual moving-19 countercontrol")
    lower,flags = frozen.exact_read(frozen.ADVERSE_E,*native,*height_k,*height_e)
    frozen.check(flags == (False,False) and lower % 3**5 == 3**4,"wrong archived exact-square control")
    result.update(target=TARGET,raw_lanes=LANE_COUNT,raw_addresses=RAW_COUNT,known_divisors=len(menu),
                  known_divisor_sha256=tiles.DIVISOR_SHA,lane_inventory_sha256=core.LANE_SHA,
                  prior_owner30_tag1_receipt_sha256=PRIOR_SHA,owner_order=order,lane_step=plan.STEP,
                  reduced_stock_sha256=plan.STOCK_SHA,reduced_stock_bits=modulus.bit_length(),
                  native_projection_control=[s,j,p,1],archived_nonsquare_divisor=frozen.ADVERSE_E,
                  source_pins=dict(order_caps_sha256=frozen.CAPS,signed_handoff_sha256=frozen.HANDOFF,
                                   exact_N_hex_sha256=frozen.hex_sha(N),physical_e_inclusive=list(height_e),
                                   physical_k_endpoint_hex_sha256=[frozen.hex_sha(k) for k in height_k]),
                  ledger=dict(before_open=before,closed_now=list(TARGET),after_open=[]),still_open=[])
    print(dumps(result,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
