#!/usr/bin/env python3
"""Audit the original fixed-U j=9 high-s owner-29/tag-17 sector."""
import argparse
from collections import Counter
from json import dumps,loads
from math import gcd,lcm,prod
from pathlib import Path

import audit_next_sector as core
import audit_owner30_tag17 as prior
import audit_owner31_tag1 as cleared
import audit_owner32_tag1 as tiles
import audit_owner33_tag17 as wheel
import check_owner35 as frozen

TARGET = (29,17)
PRIOR_SHA = "860c626f01e502ff54f2a1a3370281b2e844137540ca13cdb6cac9c61962c30c"
STOCK_SHA = "9bc2a885f424dd618528565550f322d0db06b4720b1423cc2010f949f662a2c8"
LANE_COUNT,RAW_COUNT = 309,3687513529
STEP = 632270238048


def predecessor(path):
    r = loads(frozen.pin(path.read_bytes(),PRIOR_SHA))
    opened = {tuple(key) for key in r["still_open"]}
    frozen.check(r["target"] == [30,17] and r["stock_fold_gcd"] == 1 and
                 r["reduced_stock_sha256"] == prior.STOCK_SHA and
                 r["known_divisor_sha256"] == tiles.DIVISOR_SHA and
                 r["lane_inventory_sha256"] == core.LANE_SHA and
                 len(r["still_open"]) == 3 and opened == {(29,1),(29,17),(30,1)},
                 "wrong prior owner-30 stock or scope")
    return opened


def pieces(count, masks):
    mid = count//2
    return [(0,mid),(mid,count)] if mid and all(js for js,_ in masks.values()) else [(0,count)]


def clipped_work(masks,count,catalogue):
    chosen = wheel.choose_wheel(masks,count,catalogue)
    offsets,period = core.wheel_plan(masks,chosen)
    return core.clipped_visits(offsets,period,count)


def exact_work_ranking(table,opened,F,read_masks):
    ranks = []
    for owner,tag in sorted(opened):
        rows = table[owner,tag]
        count_a,count_b = 0,0
        for s,first,step,count in rows:
            masks = read_masks(F*s,first,step)
            if any(not js for js,_ in masks.values()):
                continue
            count_a += clipped_work(masks,count,wheel.PRIMARY)
            catalogue = prior.alternate_catalogue(step)
            for lo,hi in pieces(count,masks):
                count_b += clipped_work(tiles.shifted_masks(masks,lo),hi-lo,catalogue)
        ranks.append([owner,tag,len(rows),sum(r[3] for r in rows),count_a,count_b])
    ordered = sorted(ranks,key=lambda r:(sum(r[-2:]),*r[:2]))
    frozen.check(tuple(ordered[0][:2]) == TARGET,"selected sector is not least by exact clipped visits")
    return ordered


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
                 and height_e[0] <= e0 <= e1 <= height_e[1] and height_k[0]*e1 <= N <= height_k[1]*e0
                 and step == STEP and first % frozen.ORDERS[29] == 1 and g % phase == 0,
                 f"wrong original clipping or owner order at s={s}")
    for e in (e0,e1):
        trace = 13*(H % phase)*(e % phase)
        frozen.check(e % 96 == 17 and e % phase == frozen.ROOTS[17]
                     and (sigma-trace*trace) % phase == 3**18,
                     f"wrong signed depth-nine endpoint at s={s}")


def alternate(E,first,step,count,native,masks):
    bounds = pieces(count,masks)
    frozen.check(tiles.covers(count,bounds),"missing coverage in the alternate tiling")
    points,records = [],[]
    for lo,hi in bounds:
        read = cleared.cleared_masks_modular(E,first+step*lo,step,native)
        frozen.check(read == tiles.shifted_masks(masks,lo),"wrong independent cleared mask at tile origin")
        js,qs,visits,_ = wheel.clipped_survivors(read,hi-lo,prior.alternate_catalogue(step),True)
        points.extend(lo+j for j in js)
        records.append([lo,hi,qs,visits,len(js)])
    return points,records


def mask_controls(E,row,js,cover,masks,native):
    s,first,step,count = row
    moving = tiles.varying_19_control(row,js,masks)
    stale = None
    direct = masks[19][0]
    if js and len(cover) == 2:
        lo,hi,*_ = cover[1]
        shifted = tiles.shifted_masks(masks,lo)[19][0]
        j = next((j for j in sorted(set(shifted)^set(direct)) if j < hi-lo),None)
        if j is not None:
            p = first+step*(lo+j)
            passed = frozen.local_read(E,p,19,*native)
            frozen.check(passed == (j in shifted) and passed != (j in direct),
                         "unshifted copy of the actual moving gate was not distinguished")
            stale = [s,lo,j,p,passed,j in direct]
    return moving,stale


def audit(rows,F,native,modulus,height_e,height_k,read_masks,estimated):
    records,points,partition = [],[],[]
    shape = Counter()
    visits,fold = [0,0],1
    moving,stale = None,None
    for row in rows:
        s,first,step,count = row
        check_lane(row,F,native,height_e,height_k)
        E = F*s
        masks = read_masks(E,first,step)
        residues = [(first+step*j) % 19 for j in range(19)]
        direct = tuple(j for j,p in enumerate(residues) if frozen.local_read(E,p,19,*native))
        fixed = frozen.local_read(E,1,17,*native)
        frozen.check(first % 17 == 1 and step % 17 == 0 and masks[17] == (((0,) if fixed else ()),1)
                     and gcd(step,19) == 1 and len(set(residues)) == 19 and masks[19] == (direct,19),
                     f"native owner-29 fixed/moving gates differ at s={s}")
        shape["fixed17_pass" if fixed else "fixed17_fail"] += 1
        shape["live" if all(js for js,_ in masks.values()) else "empty_mask"] += 1
        js,qs,vis,_ = wheel.clipped_survivors(masks,count,wheel.PRIMARY,False)
        ind,cover = alternate(E,first,step,count,native,masks)
        frozen.check(js == ind and len(set(js)) == len(js) and all(0 <= j < count for j in js),
                     f"independent populations differ at s={s}")
        if moving is None or stale is None:
            mm,ss = mask_controls(E,row,js,cover,masks,native)
            moving,stale = moving or mm,stale or ss
        part = [(s,j,first+step*j) for j in js]
        for _,j,p in part:
            frozen.check(gcd(p,modulus) == 1,f"nonunit actual stock intersection s={s}, j={j}, p={p}")
            fold = fold*p % modulus
        points.extend(part)
        records.append([*row,len(part),core.digest(part),qs,vis,cover])
        partition.extend((s,lo,hi) for lo,hi,*_ in cover)
        visits[0] += vis
        visits[1] += sum(x[3] for x in cover)
    exact = prod(p for _,_,p in points)
    frozen.check([tuple(r[:4]) for r in records] == rows and len(rows) == LANE_COUNT and
                 sum(r[3] for r in rows) == sum(hi-lo for _,lo,hi in partition) == RAW_COUNT and
                 len(points) == sum(r[4] for r in records) and visits == estimated and
                 exact % modulus == fold and gcd(exact,modulus) == gcd(fold,modulus) == 1,
                 "incomplete frozen coverage, estimator disagreement, or stock product mismatch")
    lengths = {s:count for s,_,_,count in rows}
    omission = next((point for point in points if 0 < point[1] < lengths[point[0]]-1),None)
    frozen.check(omission is not None and moving and stale,"missing actual adverse or omission control")
    s,j,_ = omission
    gap,overlap = [(0,j),(j+1,lengths[s])],[(0,j+1),(j,lengths[s])]
    fewer = [point for point in points if point != omission]
    sha,fewer_sha = core.digest(points),core.digest(fewer)
    raw_sha,raw_short = core.digest(rows),core.digest(rows[:-1])
    frozen.check(tiles.covers(lengths[s],[(0,j),(j,lengths[s])]) and
                 not tiles.covers(lengths[s],gap) and not tiles.covers(lengths[s],overlap) and
                 len(fewer) == len(points)-1 and sha != fewer_sha and raw_sha != raw_short and
                 gcd(prod(p for _,_,p in fewer),modulus) == 1,"a real omission escaped its control")
    return dict(per_lane=records,lane_shape=shape,raw_tiles=len(partition),partition_sha256=core.digest(partition),
                wheel_visits=visits,survivor_count=len(points),survivor_sha256=sha,
                omitting_survivor_sha256=fewer_sha,omitted_survivor=omission,omitted_survivor_product_gcd=1,
                sector_lane_sha256=raw_sha,omitting_last_lane_sha256=raw_short,omitted_last_lane=rows[-1],
                gap_intervals=gap,overlap_intervals=overlap,moving_19_control=moving,stale_19_tile_control=stale,
                stock_individual_gcd=1,stock_fold_gcd=1,fold_hex=format(fold,"x")),points


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps",type=Path)
    parser.add_argument("handoff",type=Path)
    parser.add_argument("prior_receipt",type=Path)
    args = parser.parse_args()
    opened = predecessor(args.prior_receipt)
    handoff = loads(frozen.pin(args.handoff.read_bytes(),frozen.HANDOFF))
    packets,N,A,H,g,sigma,F,P,R,height_e,height_k = frozen.stock_inputs(args.caps.read_bytes(),handoff)
    native = N,A,H,g,sigma
    order = frozen.ORDERS[29]
    frozen.check(order == 2448 == 144*17 and STEP == lcm(order,frozen.MODULUS) and
                 all(q < frozen.FLOOR and frozen.trial_prime(q) for q in frozen.SQUARES),
                 "wrong owner order, signed step or selector primes")
    menu,table = core.reconstruct_inventory(packets,F,P,height_e)
    modulus = R[29]
    frozen.check(core.digest((s,) for s in menu) == tiles.DIVISOR_SHA and
                 frozen.hex_sha(modulus) == STOCK_SHA,"wrong bounded inventory or owner stock")
    read_masks = core.make_primary_masks(native)
    ranked = exact_work_ranking(table,opened,F,read_masks)
    result,points = audit(table[TARGET],F,native,modulus,height_e,height_k,read_masks,ranked[0][-2:])
    s,j,p = points[0]
    E,e = F*s,F*s*p
    frozen.check(P % s == 0 and height_e[0] <= e <= height_e[1] and
                 height_k[0]*e <= N <= height_k[1]*e and e % 96 == 17 and e % frozen.PHASE == frozen.ROOTS[17]
                 and p % order == 1 and all(frozen.local_read(E,p,q,*native) for q in frozen.SQUARES)
                 and N % e != 0 and modulus % p != 0,"invalid native signed projection control")
    ms,_,bad,_,good,_ = result["moving_19_control"]
    frozen.check(bad % 17 == good % 17 == 1 and not frozen.local_read(F*ms,bad,19,*native)
                 and frozen.local_read(F*ms,good,19,*native),"moving 19 control lost its native geometry")
    lower,flags = frozen.exact_read(frozen.ADVERSE_E,*native,*height_k,*height_e)
    frozen.check(flags == (False,False) and lower % 3**5 == 3**4,"wrong native exact-square control")
    result.update(target=TARGET,raw_lanes=LANE_COUNT,raw_addresses=RAW_COUNT,known_divisors=len(menu),
                  known_divisor_sha256=tiles.DIVISOR_SHA,lane_inventory_sha256=core.LANE_SHA,
                  prior_owner30_tag17_receipt_sha256=PRIOR_SHA,owner_order=order,lane_step=STEP,
                  exact_workload_rank=ranked,reduced_stock_sha256=STOCK_SHA,reduced_stock_bits=modulus.bit_length(),
                  native_projection_control=[s,j,p,17],archived_nonsquare_divisor=frozen.ADVERSE_E,
                  still_open=sorted(opened-{TARGET}))
    print(dumps(result,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
