#!/usr/bin/env python3
"""Replay the original fixed-U j=9 high-s owner-30/tag-1 sector."""
import argparse
from collections import Counter
from json import dumps,loads
from math import gcd,lcm,prod
from pathlib import Path

import audit_next_sector as core
import audit_owner29_tag17 as planning
import audit_owner30_tag17 as earlier30
import audit_owner32_tag1 as tiles
import audit_owner33_tag17 as wheel
import check_owner35 as frozen

TARGET = (30,1)
PRIOR_SHA = "7146c8f203deaf9870643427f25437b1511d2e0135cfcec567b0f217be39c87d"
LANE_COUNT,RAW_COUNT = 416,7949121285


def predecessor(path):
    r = loads(frozen.pin(path.read_bytes(),PRIOR_SHA))
    opened = {tuple(key) for key in r["still_open"]}
    frozen.check(r["target"] == [29,17] and r["stock_fold_gcd"] == 1 and
                 r["known_divisor_sha256"] == tiles.DIVISOR_SHA and
                 r["lane_inventory_sha256"] == core.LANE_SHA and
                 r["reduced_stock_sha256"] == planning.STOCK_SHA and
                 r["still_open"] == [[29,1],[30,1]],"bad pinned predecessor ledger")
    return opened


def rank_remaining(table,opened,F,read_masks):
    ranks = []
    for owner,tag in sorted(opened):
        rows = table[owner,tag]
        a,b = 0,0
        for s,first,step,count in rows:
            masks = read_masks(F*s,first,step)
            if any(not js for js,_ in masks.values()):
                continue
            a += planning.clipped_work(masks,count,wheel.PRIMARY)
            catalogue = earlier30.alternate_catalogue(step)
            for lo,hi in planning.pieces(count,masks):
                b += planning.clipped_work(tiles.shifted_masks(masks,lo),hi-lo,catalogue)
        ranks.append([owner,tag,len(rows),sum(r[3] for r in rows),a,b])
    ranks.sort(key=lambda row:(sum(row[-2:]),*row[:2]))
    frozen.check(tuple(ranks[0][:2]) == TARGET,"owner-30 tag 1 does not have the fewest exact visits")
    return ranks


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
                 and step == earlier30.STEP and first % frozen.ORDERS[30] == 1 and g % phase == 0,
                 f"wrong physical cuts or owner order at s={s}")
    for e in (e0,e1):
        trace = 13*(H % phase)*(e % phase)
        frozen.check(e % 96 == 1 and e % phase == frozen.ROOTS[1]
                     and (sigma-trace*trace) % phase == 3**18,
                     f"wrong original signed phase at s={s}")
    return e0,e1


def mask_controls(E,row,js,cover,masks,native):
    s,first,step,count = row
    moving,stale = None,None
    if not js:
        return moving,stale
    direct = masks[17][0]
    bad = next((j for j in range(min(count,17)) if j not in direct and (first+step*j) % 17),None)
    if bad is not None:
        p_bad,p_good = first+step*bad,first+step*js[0]
        frozen.check(not frozen.local_read(E,p_bad,17,*native) and frozen.local_read(E,p_good,17,*native)
                     and p_bad % 19 == p_good % 19 == 1,"moving mod-17 control lost its native geometry")
        moving = [s,bad,p_bad,js[0],p_good,list(direct)]
    if len(cover) == 2:
        lo,hi,*_ = cover[1]
        shifted = tiles.shifted_masks(masks,lo)[17][0]
        j = next((j for j in sorted(set(shifted)^set(direct)) if j < hi-lo),None)
        if j is not None:
            p = first+step*(lo+j)
            passed = frozen.local_read(E,p,17,*native)
            frozen.check(passed == (j in shifted) and passed != (j in direct),
                         "unshifted copy of the real moving mask was not distinguished")
            stale = [s,lo,j,p,passed,j in direct]
    return moving,stale


def audit(rows,F,native,modulus,height_e,height_k,read_masks,expected_visits):
    N = native[0]
    records,points,partition = [],[],[]
    shape = Counter()
    fold,visits = 1,[0,0]
    moving,stale,neighbors = None,None,None
    for row in rows:
        s,first,step,count = row
        E = F*s
        e0,e1 = check_lane(row,F,native,height_e,height_k)
        if neighbors is None:
            before,after = e0-E*step,e1+E*step
            if 0 < before < height_e[0] and after > height_e[1]:
                frozen.check(height_k[1]*before < N < height_k[0]*after,
                             "physical adverse neighboring quotient did not leave its signed box")
                neighbors = [s,before,e0,e1,after]
        masks = read_masks(E,first,step)
        residues = [(first+step*j) % 17 for j in range(17)]
        direct = tuple(j for j,p in enumerate(residues) if frozen.local_read(E,p,17,*native))
        fixed = frozen.local_read(E,1,19,*native)
        frozen.check(first % 19 == 1 and step % 19 == 0 and masks[19] == (((0,) if fixed else ()),1)
                     and gcd(step,17) == 1 and len(set(residues)) == 17 and masks[17] == (direct,17),
                     f"native 17/19 geometry differs at s={s}")
        shape["fixed19_pass" if fixed else "fixed19_fail"] += 1
        shape["live" if all(js for js,_ in masks.values()) else "empty_mask"] += 1
        js,qs,work,_ = wheel.clipped_survivors(masks,count,wheel.PRIMARY,False)
        ind,cover = planning.alternate(E,first,step,count,native,masks)
        frozen.check(js == ind and len(set(js)) == len(js) and all(0 <= j < count for j in js),
                     f"independent clipped survivor lists differ at s={s}")
        if moving is None or stale is None:
            mm,ss = mask_controls(E,row,js,cover,masks,native)
            moving,stale = moving or mm,stale or ss
        part = [(s,j,first+step*j) for j in js]
        for _,j,p in part:
            frozen.check(gcd(p,modulus) == 1,f"nonunit actual stock at s={s}, j={j}, p={p}")
            fold = fold*p % modulus
        points.extend(part)
        records.append([*row,len(part),core.digest(part),qs,work,cover])
        partition.extend((s,lo,hi) for lo,hi,*_ in cover)
        visits[0] += work
        visits[1] += sum(tile[3] for tile in cover)
    exact = prod(p for _,_,p in points)
    frozen.check([tuple(r[:4]) for r in records] == rows and len(rows) == LANE_COUNT and
                 sum(r[3] for r in rows) == sum(hi-lo for _,lo,hi in partition) == RAW_COUNT and
                 sum(r[4] for r in records) == len(points) and visits == expected_visits
                 and exact % modulus == fold and gcd(exact,modulus) == gcd(fold,modulus) == 1,
                 "raw coverage, exact ranking work or stock product differs")
    lengths = {s:count for s,_,_,count in rows}
    omitted = next((point for point in points if 0 < point[1] < lengths[point[0]]-1),None)
    frozen.check(omitted is not None and moving and stale and neighbors,"missing actual adverse controls")
    s,j,_ = omitted
    gap,overlap = [(0,j),(j+1,lengths[s])],[(0,j+1),(j,lengths[s])]
    fewer = [point for point in points if point != omitted]
    sha,fewer_sha = core.digest(points),core.digest(fewer)
    row_sha,dropped_sha = core.digest(rows),core.digest(rows[:-1])
    frozen.check(tiles.covers(lengths[s],[(0,j),(j,lengths[s])]) and
                 not tiles.covers(lengths[s],gap) and not tiles.covers(lengths[s],overlap) and
                 len(fewer) == len(points)-1 and sha != fewer_sha and row_sha != dropped_sha and
                 gcd(prod(p for _,_,p in fewer),modulus) == 1,"genuine omission control failed")
    return dict(per_lane=records,lane_shape=shape,raw_tiles=len(partition),partition_sha256=core.digest(partition),
                wheel_visits=visits,survivor_count=len(points),survivor_sha256=sha,
                sector_lane_sha256=row_sha,omitting_last_lane_sha256=dropped_sha,omitted_last_lane=rows[-1],
                omitting_survivor_sha256=fewer_sha,omitted_survivor=omitted,omitted_survivor_product_gcd=1,
                gap_intervals=gap,overlap_intervals=overlap,moving_17_control=moving,stale_17_tile_control=stale,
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
    order = frozen.ORDERS[30]
    frozen.check(order == 2736 == 144*19 and earlier30.STEP == lcm(order,frozen.MODULUS) and
                 all(q < frozen.FLOOR and frozen.trial_prime(q) for q in frozen.SQUARES),
                 "wrong native order, step or selector primes")
    menu,table = core.reconstruct_inventory(packets,F,P,height_e)
    modulus = R[30]
    frozen.check(core.digest((s,) for s in menu) == tiles.DIVISOR_SHA and
                 frozen.hex_sha(modulus) == earlier30.STOCK_SHA,"wrong reduced stock or divisor inventory")
    read_masks = core.make_primary_masks(native)
    ranked = rank_remaining(table,before,F,read_masks)
    result,points = audit(table[TARGET],F,native,modulus,height_e,height_k,read_masks,ranked[0][-2:])
    s,j,p = points[0]
    E,e = F*s,F*s*p
    frozen.check(P % s == 0 and height_e[0] <= e <= height_e[1] and
                 height_k[0]*e <= N <= height_k[1]*e and e % 96 == 1 and e % frozen.PHASE == frozen.ROOTS[1]
                 and p % order == 1 and all(frozen.local_read(E,p,q,*native) for q in frozen.SQUARES)
                 and N % e != 0 and modulus % p != 0,"bad native signed projection control")
    lower,flags = frozen.exact_read(frozen.ADVERSE_E,*native,*height_k,*height_e)
    frozen.check(flags == (False,False) and lower % 3**5 == 3**4,"wrong archived exact-square control")
    result.update(target=TARGET,raw_lanes=LANE_COUNT,raw_addresses=RAW_COUNT,known_divisors=len(menu),
                  known_divisor_sha256=tiles.DIVISOR_SHA,lane_inventory_sha256=core.LANE_SHA,
                  prior_owner29_tag17_receipt_sha256=PRIOR_SHA,owner_order=order,lane_step=earlier30.STEP,
                  exact_workload_rank=ranked,reduced_stock_sha256=earlier30.STOCK_SHA,
                  reduced_stock_bits=modulus.bit_length(),native_projection_control=[s,j,p,1],
                  archived_nonsquare_divisor=frozen.ADVERSE_E,
                  source_pins=dict(order_caps_sha256=frozen.CAPS,signed_handoff_sha256=frozen.HANDOFF,
                                   exact_N_hex_sha256=frozen.hex_sha(N),
                                   physical_e_inclusive=list(height_e),
                                   physical_k_endpoint_hex_sha256=[frozen.hex_sha(k) for k in height_k]),
                  ledger=dict(before_open=sorted(before),closed_now=list(TARGET),after_open=sorted(before-{TARGET})),
                  still_open=sorted(before-{TARGET}))
    print(dumps(result,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
