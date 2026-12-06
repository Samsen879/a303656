#!/usr/bin/env python3
"""Audit the frozen fixed-U j=9 high-s owner-30/tag-17 sector."""
import argparse
from collections import Counter
from json import dumps,loads
from math import gcd,lcm,prod
from pathlib import Path

import audit_next_sector as core
import audit_owner31_tag1 as cleared
import audit_owner32_tag1 as tiles
import audit_owner33_tag17 as wheel
import check_owner35 as frozen

TARGET = (30,17)
PRIOR_SHA = "850956defdc74944022542346ca4b3d97c77cd70736eea022270e44104e9ebcf"
STOCK_SHA = "3dbb2024a03a3b6a9c964c844e06471a74bd83e25432e28ca212c59d7dfcc552"
LANE_COUNT, RAW_COUNT = 298,3299354201
STEP = 706654971936


def predecessor(path):
    prior = loads(frozen.pin(path.read_bytes(),PRIOR_SHA))
    opened = {tuple(key) for key in prior["still_open"]}
    frozen.check(prior["target"] == [31,17] and prior["stock_fold_gcd"] == 1 and
                 prior["reduced_stock_sha256"] == cleared.STOCK_SHA and
                 prior["known_divisor_sha256"] == tiles.DIVISOR_SHA and
                 prior["lane_inventory_sha256"] == core.LANE_SHA and
                 len(prior["still_open"]) == 4 and
                 opened == {(i,t) for i,t in frozen.TABLE if i in (29,30)},
                 "wrong prior owner-31 receipt or open scope")
    return opened


def alternate_catalogue(step):
    moving = [q for q in (17,19) if step % q]
    frozen.check(len(moving) == 1, "remaining-owner geometry must have one moving gate")
    q = moving[0]
    return ((q,), (q,11), (q,11,23), (q,23,37), (q,11,23,37),
            (q,11,23,37,47), (q,11,23,31,37), (q,11,23,31,61))


def rank_sectors(table, opened, F, read_masks):
    ranked = []
    for owner,tag in sorted(opened):
        rows = table[owner,tag]
        step = lcm(frozen.ORDERS[owner],frozen.MODULUS)
        paths = (wheel.PRIMARY,alternate_catalogue(step))
        bounds = [0,0]
        for s,first,d,count in rows:
            frozen.check(d == step,"wrong frozen phase step in workload calculation")
            masks = read_masks(F*s,first,d)
            if any(not entries for entries,_ in masks.values()):
                continue
            for ix,choices in enumerate(paths):
                used = wheel.choose_wheel(masks,count,choices)
                size = prod(len(masks[q][0]) for q in used)
                period = prod(masks[q][1] for q in used)
                bounds[ix] += size*(2+count//period)
        ranked.append([owner,tag,len(rows),sum(r[3] for r in rows),*bounds])
    ordered = sorted(ranked,key=lambda row:(sum(row[-2:]),*row[:2]))
    frozen.check(tuple(ordered[0][:2]) == TARGET, "selected sector does not have the least workload bound")
    return ordered


def lane_endpoints(row, F, native, height_e, height_k):
    N,_,H,g,sigma = native
    s,first,step,count = row
    E = F*s
    last = first+step*(count-1)
    e0,e1 = E*first,E*last
    p_lo = max(frozen.FLOOR,frozen.ceil_div(height_e[0],E))
    p_hi = height_e[1]//E
    phase = frozen.PHASE
    frozen.check(count > 0 and first-step < p_lo <= first <= last <= p_hi < last+step
                 and height_e[0] <= e0 <= e1 <= height_e[1]
                 and height_k[0]*e1 <= N <= height_k[1]*e0
                 and step == STEP and first % frozen.ORDERS[30] == 1 and g % phase == 0,
                 f"wrong actual heights, clipping or owner order at s={s}")
    for e in (e0,e1):
        trace = 13*(H % phase)*(e % phase)
        frozen.check(e % 96 == 17 and e % phase == frozen.ROOTS[17]
                     and (sigma-trace*trace) % phase == 3**18,
                     "bad original signed root at a lane endpoint")


def cleared_tiles(E,first,step,count,native,masks):
    mid = count//2
    live = all(entries for entries,_ in masks.values())
    pieces = [(0,mid),(mid,count)] if mid and live else [(0,count)]
    frozen.check(tiles.covers(count,pieces), "independent tiles missed part of a lane")
    positions,record = [],[]
    for lo,hi in pieces:
        local = cleared.cleared_masks_modular(E,first+step*lo,step,native)
        frozen.check(local == tiles.shifted_masks(masks,lo),
                     "independent polynomial clears differ at the actual tile origin")
        js,qs,work,_ = wheel.clipped_survivors(local,hi-lo,alternate_catalogue(step),True)
        positions.extend(lo+j for j in js)
        record.append([lo,hi,qs,work,len(js)])
    return positions,record


def audit(rows,F,native,modulus,height_e,height_k,read_masks):
    records,points,parts = [],[],[]
    shape = Counter()
    visits = [0,0]
    moving,stale = None,None
    fold = 1
    for row in rows:
        s,first,step,count = row
        lane_endpoints(row,F,native,height_e,height_k)
        E = F*s
        masks = read_masks(E,first,step)
        residues = [(first+step*j) % 17 for j in range(17)]
        direct = tuple(j for j,p in enumerate(residues) if frozen.local_read(E,p,17,*native))
        fixed = frozen.local_read(E,1,19,*native)
        frozen.check(first % 19 == 1 and step % 19 == 0 and
                     masks[19] == (((0,) if fixed else ()),1) and
                     gcd(step,17) == 1 and len(set(residues)) == 17 and masks[17] == (direct,17),
                     f"actual fixed/moving gate mismatch at s={s}")
        shape["fixed19_pass" if fixed else "fixed19_fail"] += 1
        shape["live" if all(entries for entries,_ in masks.values()) else "empty_mask"] += 1
        js,primes,work,_ = wheel.clipped_survivors(masks,count,wheel.PRIMARY,False)
        alt,partition = cleared_tiles(E,first,step,count,native,masks)
        frozen.check(js == alt and len(set(js)) == len(js) and all(0 <= j < count for j in js),
                     "whole-lane and independent tiled populations disagree")
        if moving is None and js:
            bad = next((j for j in range(min(count,17)) if j not in direct and residues[j]),None)
            if bad is not None:
                bad_p,good_p = first+step*bad,first+step*js[0]
                frozen.check(not frozen.local_read(E,bad_p,17,*native) and
                             frozen.local_read(E,good_p,17,*native) and bad_p % 19 == good_p % 19 == 1,
                             "wrong native moving 17 countercontrol")
                moving = [s,bad,bad_p,js[0],good_p,list(direct)]
        if stale is None and js and len(partition) == 2:
            lo,hi,*_ = partition[1]
            shifted = tiles.shifted_masks(masks,lo)[17][0]
            changed = set(shifted)^set(direct)
            j = next((j for j in sorted(changed) if j < hi-lo),None)
            if j is not None:
                p = first+step*(lo+j)
                yes = frozen.local_read(E,p,17,*native)
                frozen.check(yes == (j in shifted) and yes != (j in direct),
                             "actual moving-row tile did not detect stale origin")
                stale = [s,lo,j,p,yes,j in direct]
        segment = [(s,j,first+step*j) for j in js]
        for _,j,p in segment:
            frozen.check(gcd(p,modulus) == 1, f"nonunit stock s={s}, j={j}, p={p}")
            fold = fold*p % modulus
        points.extend(segment)
        records.append([*row,len(segment),core.digest(segment),primes,work,partition])
        parts.extend((s,lo,hi) for lo,hi,*_ in partition)
        visits[0] += work
        visits[1] += sum(t[3] for t in partition)
    exact = prod(p for _,_,p in points)
    frozen.check([tuple(r[:4]) for r in records] == rows and len(rows) == LANE_COUNT and
                 sum(r[3] for r in rows) == sum(hi-lo for _,lo,hi in parts) == RAW_COUNT and
                 sum(r[4] for r in records) == len(points) and
                 exact % modulus == fold and gcd(exact,modulus) == gcd(fold,modulus) == 1,
                 "raw coverage, exact product or reduced-stock gcd differs")
    lengths = {s:count for s,_,_,count in rows}
    omitted = next((point for point in points if 0 < point[1] < lengths[point[0]]-1),None)
    frozen.check(omitted is not None and moving and stale, "missing native adverse controls")
    s,j,_ = omitted
    gap = [(0,j),(j+1,lengths[s])]
    overlap = [(0,j+1),(j,lengths[s])]
    fewer = [point for point in points if point != omitted]
    sha, fewer_sha = core.digest(points),core.digest(fewer)
    lane_sha, missing_lane_sha = core.digest(rows),core.digest(rows[:-1])
    frozen.check(tiles.covers(lengths[s],[(0,j),(j,lengths[s])]) and
                 not tiles.covers(lengths[s],gap) and not tiles.covers(lengths[s],overlap) and
                 len(fewer) == len(points)-1 and sha != fewer_sha and lane_sha != missing_lane_sha and
                 gcd(prod(p for _,_,p in fewer),modulus) == 1,"genuine omission control did not discriminate")
    return dict(per_lane=records,lane_shape=shape,raw_tiles=len(parts),partition_sha256=core.digest(parts),
                wheel_visits=visits,survivor_count=len(points),survivor_sha256=sha,omitted_survivor=omitted,
                omitting_survivor_sha256=fewer_sha,omitted_survivor_product_gcd=1,
                sector_lane_sha256=lane_sha,omitting_last_lane_sha256=missing_lane_sha,omitted_last_lane=rows[-1],
                gap_intervals=gap,overlap_intervals=overlap,moving_17_control=moving,stale_17_tile_control=stale,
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
    order = frozen.ORDERS[30]
    frozen.check(order == 2736 == 144*19 and STEP == lcm(order,frozen.MODULUS) and
                 all(q < frozen.FLOOR and frozen.trial_prime(q) for q in frozen.SQUARES),
                 "wrong owner order, selector primes or signed step")
    menu,table = core.reconstruct_inventory(packets,F,P,height_e)
    modulus = R[30]
    frozen.check(core.digest((s,) for s in menu) == tiles.DIVISOR_SHA and
                 frozen.hex_sha(modulus) == STOCK_SHA,"wrong reduced stock or frozen bounded divisors")
    read_masks = core.make_primary_masks(native)
    ranking = rank_sectors(table,opened,F,read_masks)
    result,points = audit(table[TARGET],F,native,modulus,height_e,height_k,read_masks)
    s,j,p = points[0]
    E,e = F*s,F*s*p
    frozen.check(P % s == 0 and height_e[0] <= e <= height_e[1] and
                 height_k[0]*e <= N <= height_k[1]*e and e % 96 == 17 and
                 e % frozen.PHASE == frozen.ROOTS[17] and p % order == 1 and
                 all(frozen.local_read(E,p,q,*native) for q in frozen.SQUARES)
                 and N % e != 0 and modulus % p != 0,"wrong native signed projection control")
    lower,flags = frozen.exact_read(frozen.ADVERSE_E,*native,*height_k,*height_e)
    frozen.check(flags == (False,False) and lower % 3**5 == 3**4,"wrong archived exact-square control")
    result.update(target=TARGET,raw_lanes=LANE_COUNT,raw_addresses=RAW_COUNT,known_divisors=len(menu),
                  known_divisor_sha256=tiles.DIVISOR_SHA,lane_inventory_sha256=core.LANE_SHA,
                  prior_owner31_tag17_receipt_sha256=PRIOR_SHA,owner_order=order,lane_step=STEP,
                  workload_rank=ranking,reduced_stock_sha256=STOCK_SHA,reduced_stock_bits=modulus.bit_length(),
                  native_projection_control=[s,j,p,17],archived_nonsquare_divisor=frozen.ADVERSE_E,
                  still_open=sorted(opened-{TARGET}))
    print(dumps(result,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
