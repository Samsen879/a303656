#!/usr/bin/env python3
"""Audit the complete original fixed-U j=9 high-s owner-31/tag-17 sector."""
import argparse
from collections import Counter
from json import dumps, loads
from math import gcd, lcm, prod
from pathlib import Path

import audit_next_sector as core
import audit_owner31_tag1 as prior
import audit_owner32_tag1 as tiles
import audit_owner33_tag17 as wheel
import check_owner35 as frozen

TARGET = (31,17)
PRIOR_SHA = "e25ab6a7fd4f071de2f8be133c3f77c483071ef6957e38a21880074102d59a2b"
LANE_COUNT, RAW_COUNT = 1307, 1773819105


def predecessor(path):
    r = loads(frozen.pin(path.read_bytes(),PRIOR_SHA))
    opened = {tuple(key) for key in r["still_open"]}
    expected = {(i,t) for i,t in frozen.TABLE if i in (29,30)} | {TARGET}
    frozen.check(r["target"] == [31,1] and r["stock_fold_gcd"] == 1 and
                 r["reduced_stock_sha256"] == prior.STOCK_SHA and r["lane_step"] == prior.STEP and
                 r["known_divisor_sha256"] == tiles.DIVISOR_SHA and
                 r["lane_inventory_sha256"] == core.LANE_SHA and
                 len(r["still_open"]) == 5 and opened == expected, "wrong predecessor scope or stock")
    return opened


def lift_signed_roots(H, sigma, square_residue):
    # Exhaust the three lifts of each existing root at every ternary digit.
    m, roots = 1, [0]
    for _ in range(19):
        roots = [r+j*m for r in roots for j in range(3)
                 if (sigma-(13*H*(r+j*m))**2-square_residue) % (3*m) == 0]
        m *= 3
    frozen.check(m == frozen.PHASE and len(roots) == 2 and
                 {r % 3 for r in roots} == {1,2}, "unexpected original signed roots")
    return {tag:next(r for r in roots if r % 3 == tag % 3) for tag in (1,17)}


def check_lane(row, F, native, height_e, height_k, signed_root):
    N,_,H,_,sigma = native
    s,first,step,count = row
    E = F*s
    last = first+step*(count-1)
    e0,e1 = E*first,E*last
    p_lo = max(frozen.FLOOR,frozen.ceil_div(height_e[0],E))
    p_hi = height_e[1]//E
    frozen.check(count > 0 and first-step < p_lo <= first <= last <= p_hi < last+step and
                 height_e[0] <= e0 <= e1 <= height_e[1] and height_k[0]*e1 <= N <= height_k[1]*e0
                 and first % frozen.ORDERS[31] == 1 and step == prior.STEP,
                 f"wrong physical heights or order for s={s}")
    for e in (e0,e1):
        frozen.check(e % 96 == 17 and e % frozen.PHASE == signed_root and
                     (sigma-(13*H*e)**2) % frozen.PHASE == 3**18,
                     f"wrong signed depth-nine endpoint for s={s}")


def audit(rows, F, native, modulus, height_e, height_k, signed_root):
    masks_for = core.make_primary_masks(native)
    points, records, partition = [],[],[]
    gate_counts, gate_controls = Counter(),{}
    mod_fold, visits = 1,[0,0]
    for row in rows:
        s,first,step,count = row
        check_lane(row,F,native,height_e,height_k,signed_root)
        E = F*s
        masks = masks_for(E,first,step)
        fixed = [frozen.local_read(E,1,q,*native) for q in prior.GATES]
        frozen.check(all(first % q == 1 and step % q == 0 and
                         masks[q] == (((0,) if yes else ()),1)
                         for q,yes in zip(prior.GATES,fixed)), f"wrong fixed gate for s={s}")
        key = "".join(str(int(yes)) for yes in fixed)
        gate_counts[key] += 1
        last = first+step*(count-1)
        if key not in gate_controls:
            for p in (first,last):
                frozen.check([frozen.local_read(E,p,q,*native) for q in prior.GATES] == fixed,
                             "fixed gate failed true-endpoint control")
            gate_controls[key] = [s,first,last,count]
        js,primes,work,_ = wheel.clipped_survivors(masks,count,wheel.PRIMARY,False)
        alternate,cover = prior.cleared_tiles(E,first,step,count,native,masks)
        frozen.check(js == alternate and len(js) == len(set(js)) and all(0 <= j < count for j in js),
                     f"independent clipped reads differ at s={s}")
        segment = [(s,j,first+step*j) for j in js]
        for _,j,p in segment:
            frozen.check(gcd(p,modulus) == 1, f"nonunit stock intersection at s={s}, j={j}, p={p}")
            mod_fold = mod_fold*p % modulus
        points.extend(segment)
        records.append([*row,len(segment),core.digest(segment),key,primes,work,cover])
        partition.extend((s,lo,hi) for lo,hi,*_ in cover)
        visits[0] += work
        visits[1] += sum(tile[3] for tile in cover)
    exact = prod(p for _,_,p in points)
    frozen.check([tuple(r[:4]) for r in records] == rows and len(records) == LANE_COUNT
                 and sum(r[3] for r in records) == sum(hi-lo for _,lo,hi in partition) == RAW_COUNT
                 and sum(r[4] for r in records) == len(points) and set(gate_controls) == {"00","01","10","11"}
                 and exact % modulus == mod_fold and gcd(exact,modulus) == gcd(mod_fold,modulus) == 1,
                 "incomplete original coverage or incorrect reduced-stock gcd")
    lengths = {s:count for s,_,_,count in rows}
    removed = next((point for point in points if 0 < point[1] < lengths[point[0]]-1),None)
    frozen.check(removed is not None,"no native interior omission control")
    s,j,_ = removed
    gap = [(0,j),(j+1,lengths[s])]
    overlap = [(0,j+1),(j,lengths[s])]
    fewer = [point for point in points if point != removed]
    sha, fewer_sha = core.digest(points),core.digest(fewer)
    lane_sha, dropped_sha = core.digest(rows),core.digest(rows[:-1])
    frozen.check(tiles.covers(lengths[s],[(0,j),(j,lengths[s])])
                 and not tiles.covers(lengths[s],gap) and not tiles.covers(lengths[s],overlap)
                 and len(fewer) == len(points)-1 and sha != fewer_sha and lane_sha != dropped_sha
                 and gcd(prod(p for _,_,p in fewer),modulus) == 1,"omitted-coverage controls failed")
    return dict(per_lane=records, fixed_gate_counts=gate_counts, fixed_endpoint_controls=gate_controls,
                raw_tiles=len(partition), partition_sha256=core.digest(partition), wheel_visits=visits,
                survivor_count=len(points), survivor_sha256=sha, omitting_survivor_sha256=fewer_sha,
                omitted_survivor=removed, omitted_survivor_product_gcd=1,
                sector_lane_sha256=lane_sha, omitting_last_lane_sha256=dropped_sha,
                omitted_last_lane=rows[-1], gap_intervals=gap, overlap_intervals=overlap,
                fold_hex=format(mod_fold,"x"), stock_individual_gcd=1, stock_fold_gcd=1),points


def adverse_root_control(s, F, native, wrong_root, height_e, height_k):
    # Keep the genuine owner order, same sign and both heights, but use
    # a projected residue where the lower radicand vanishes mod 3^19.
    N,_,H,_,sigma = native
    E = F*s
    sign_target,_ = frozen.join(wrong_root,frozen.PHASE,17%32,32)
    root,step = frozen.join(sign_target*pow(E,-1,frozen.MODULUS) % frozen.MODULUS,
                            frozen.MODULUS,1,frozen.ORDERS[31])
    lo = max(frozen.FLOOR,frozen.ceil_div(height_e[0],E))
    p = lo+(root-lo) % step
    e = E*p
    frozen.check(height_e[0] <= e <= height_e[1] and height_k[0]*e <= N <= height_k[1]*e and
                 e % 96 == 17 and p % frozen.ORDERS[31] == 1 and step == prior.STEP
                 and e % frozen.PHASE == wrong_root != frozen.ROOTS[17] and
                 (sigma-(13*H*e)**2) % frozen.PHASE == 0,
                 "same-sign wrong-depth projection control failed")
    return [s,p,e,wrong_root]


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
    signed_roots = lift_signed_roots(H,sigma,3**18)
    zero_roots = lift_signed_roots(H,sigma,0)
    order = frozen.ORDERS[31]
    frozen.check(g % frozen.PHASE == 0 and signed_roots == frozen.ROOTS and
                 order == 5168 == 16*17*19 and prior.STEP == lcm(order,frozen.MODULUS)
                 and all(q < frozen.FLOOR and frozen.trial_prime(q) for q in frozen.SQUARES),
                 "wrong original signed roots, order, or selector primes")
    menu,table = core.reconstruct_inventory(packets,F,P,height_e)
    modulus = R[31]
    frozen.check(core.digest((s,) for s in menu) == tiles.DIVISOR_SHA and
                 frozen.hex_sha(modulus) == prior.STOCK_SHA,"wrong reduced stock or divisor inventory")
    result,points = audit(table[TARGET],F,native,modulus,height_e,height_k,signed_roots[17])
    s,j,p = points[0]
    E,e = F*s,F*s*p
    frozen.check(P % s == 0 and height_e[0] <= e <= height_e[1] and
                 height_k[0]*e <= N <= height_k[1]*e and e % 96 == 17 and
                 e % frozen.PHASE == signed_roots[17] and p % order == 1 and
                 all(frozen.local_read(E,p,q,*native) for q in frozen.SQUARES)
                 and N % e != 0 and modulus % p != 0, "wrong native signed projection control")
    wrong_depth = adverse_root_control(s,F,native,zero_roots[17],height_e,height_k)
    lower,flags = frozen.exact_read(frozen.ADVERSE_E,*native,*height_k,*height_e)
    frozen.check(flags == (False,False) and lower % 3**5 == 3**4, "wrong archived exact-square control")
    result.update(target=TARGET, raw_lanes=LANE_COUNT, raw_addresses=RAW_COUNT, known_divisors=len(menu),
                  known_divisor_sha256=tiles.DIVISOR_SHA, lane_inventory_sha256=core.LANE_SHA,
                  reduced_stock_sha256=prior.STOCK_SHA, reduced_stock_bits=modulus.bit_length(),
                  prior_owner31_tag1_receipt_sha256=PRIOR_SHA, native_order=order, lane_step=prior.STEP,
                  signed_depth9_roots=signed_roots, zero_radicand_roots=zero_roots,
                  native_projection_control=[s,j,p,17], wrong_depth_projection_control=wrong_depth,
                  archived_nonsquare_divisor=frozen.ADVERSE_E, still_open=sorted(opened-{TARGET}))
    print(dumps(result,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
