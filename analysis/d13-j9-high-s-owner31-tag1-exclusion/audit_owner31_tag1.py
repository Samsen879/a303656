#!/usr/bin/env python3
"""Replay the frozen fixed-U j=9 high-s owner-31/tag-1 one-prime sector."""
import argparse
from collections import Counter
from json import dumps, loads
from math import gcd, lcm, prod
from pathlib import Path

import audit_next_sector as core
import audit_owner32_tag1 as tiles
import audit_owner33_tag17 as wheel
import check_owner35 as frozen

TARGET = (31, 1)
PRIOR_SHA = "d6bc787b202fe44233168fe61048458418417da603f30d68f765058dd9c209de"
STOCK_SHA = "380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
LANE_COUNT, RAW_COUNT = 1302, 1773819121
STEP = 12013134522912
GATES = (17, 19)

# Both 17 and 19 have period one here. The two CRT paths choose
# from either catalogue of genuinely moving, pairwise coprime moduli.
ALT_WHEELS = ((41,), (41,47), (11,41,47), (23,37,61), (11,23,37,61),
              (11,23,37,47,61))


def predecessor(path):
    r = loads(frozen.pin(path.read_bytes(), PRIOR_SHA))
    opened = {tuple(row) for row in r["still_open"]}
    frozen.check(r["target"] == [32,17] and r["stock_fold_gcd"] == 1 and
                 r["known_divisor_sha256"] == tiles.DIVISOR_SHA and
                 r["lane_inventory_sha256"] == core.LANE_SHA and
                 r["reduced_stock_sha256"] == tiles.STOCK_SHA and
                 len(r["still_open"]) == 6 and opened == {
                     (i,t) for i,t in frozen.TABLE if i in (29,30,31)
                 }, "wrong prior owner-32 receipt or six-sector scope")
    return opened


def check_lane(row, F, N, height_e, height_k):
    s, first, step, count = row
    E = F*s
    last = first+step*(count-1)
    e_first, e_last = E*first,E*last
    p_lo = max(frozen.FLOOR,frozen.ceil_div(height_e[0],E))
    p_hi = height_e[1]//E
    frozen.check(count > 0 and first-step < p_lo <= first <= last <= p_hi < last+step and
                 height_e[0] <= e_first <= e_last <= height_e[1] and
                 height_k[0]*e_last <= N <= height_k[1]*e_first and
                 e_first % 96 == 1 and e_first % frozen.PHASE == frozen.ROOTS[1] and
                 first % frozen.ORDERS[31] == 1 and step == STEP,
                 f"wrong original height or signed lane at s={s}")


def cleared_masks_modular(E, first, step, native):
    """Read the cleared radicands with exact constants reduced once per prime."""
    N,A,H,g,sigma = native
    result = {}
    for ell,squares in frozen.SQUARES.items():
        power,unit = core.split_mark(E,ell)
        quotient_numerator = frozen.exact_div(N,power) % ell
        positive_term = (g % ell)*quotient_numerator % ell
        negative_coeff = 13*(H % ell)*(E % ell) % ell
        base, delta = sigma % ell, 52*(A % ell) % ell
        period = ell//gcd(step,ell)
        accepted = []
        for j in range(period):
            p = (first+step*j) % ell
            d = unit*p % ell
            if d == 0:
                continue
            trace_times_d = positive_term-negative_coeff*p*d
            lower = (base*d*d-trace_times_d**2) % ell
            if lower in squares and (lower+delta*d*d) % ell in squares:
                accepted.append(j)
        result[ell] = tuple(accepted),period
    return result


def cleared_tiles(E, first, step, count, native, masks):
    mid = count//2
    live = all(entries for entries,_ in masks.values())
    bounds = [(0,mid),(mid,count)] if live and mid else [(0,count)]
    frozen.check(tiles.covers(count,bounds), "tiled coverage omitted part of a lane")
    indices, records = [], []
    for lo,hi in bounds:
        cleared = cleared_masks_modular(E,first+step*lo,step,native)
        frozen.check(cleared == tiles.shifted_masks(masks,lo), "independent masks changed at tile origin")
        js, primes, visits, _ = wheel.clipped_survivors(cleared,hi-lo,ALT_WHEELS,True)
        indices.extend(lo+j for j in js)
        records.append([lo,hi,primes,visits,len(js)])
    return indices,records


def audit(rows, F, native, modulus, height_e, height_k):
    N = native[0]
    read_masks = core.make_primary_masks(native)
    shapes, controls = Counter(), {}
    records, points, partitions = [], [], []
    fold, visits = 1,[0,0]
    for row in rows:
        s,first,step,count = row
        check_lane(row,F,N,height_e,height_k)
        E = F*s
        masks = read_masks(E,first,step)
        direct = [frozen.local_read(E,1,q,*native) for q in GATES]
        frozen.check(all(first % q == 1 and step % q == 0 and
                         masks[q] == (((0,) if passed else ()),1)
                         for q,passed in zip(GATES,direct)),
                     f"fixed owner-31 gate disagrees at s={s}")
        key = "".join(str(int(passed)) for passed in direct)
        shapes[key] += 1
        controls.setdefault(key,[s,first,first+step*(count-1),count])
        js,primes,nvis,_ = wheel.clipped_survivors(masks,count,wheel.PRIMARY,False)
        alt,cover = cleared_tiles(E,first,step,count,native,masks)
        frozen.check(js == alt and len(set(js)) == len(js) and all(0 <= j < count for j in js),
                     f"exact survivor paths differ at s={s}")
        segment = [(s,j,first+step*j) for j in js]
        for _,j,p in segment:
            frozen.check(gcd(p,modulus) == 1, f"nonunit stock intersection s={s}, j={j}, p={p}")
            fold = fold*p % modulus
        points.extend(segment)
        records.append([*row,len(segment),core.digest(segment),key,primes,nvis,cover])
        partitions.extend((s,lo,hi) for lo,hi,*_ in cover)
        visits[0] += nvis
        visits[1] += sum(tile[3] for tile in cover)
    frozen.check([tuple(row[:4]) for row in records] == rows and len(rows) == LANE_COUNT and
                 sum(row[3] for row in rows) == RAW_COUNT and sum(hi-lo for _,lo,hi in partitions) == RAW_COUNT and
                 len(points) == sum(row[4] for row in records) and set(controls) == {"00","01","10","11"},
                 "incomplete inventory, tiles, or fixed-gate controls")
    product = prod(p for _,_,p in points)
    frozen.check(product % modulus == fold and gcd(product,modulus) == gcd(fold,modulus) == 1,
                 "wrong direct product or modular stock gcd")
    for key,(s,first,last,_) in controls.items():
        for p in (first,last):
            frozen.check(all(p % q == 1 for q in GATES) and
                         "".join(str(int(frozen.local_read(F*s,p,q,*native))) for q in GATES) == key,
                         "a native gate class changed between the true endpoints")
    length = {s:count for s,_,_,count in rows}
    omission = next((point for point in points if 0 < point[1] < length[point[0]]-1),None)
    frozen.check(omission is not None,"no interior omission control")
    s,j,_ = omission
    gap = [(0,j),(j+1,length[s])]
    overlap = [(0,j+1),(j,length[s])]
    fewer = [point for point in points if point != omission]
    point_sha, omit_sha = core.digest(points),core.digest(fewer)
    row_sha, omit_last_sha = core.digest(rows),core.digest(rows[:-1])
    frozen.check(not tiles.covers(length[s],gap) and not tiles.covers(length[s],overlap) and
                 len(fewer) == len(points)-1 and point_sha != omit_sha and row_sha != omit_last_sha and
                 gcd(prod(p for _,_,p in fewer),modulus) == 1,
                 "gap, overlap or omitted coverage passed its control")
    return dict(per_lane=records, fixed_gate_counts=shapes, fixed_endpoint_controls=controls,
                raw_tiles=len(partitions), partition_sha256=core.digest(partitions),
                wheel_visits=visits, survivor_count=len(points), survivor_sha256=point_sha,
                gap_intervals=gap, overlap_intervals=overlap, omitted_survivor=omission,
                omitting_survivor_sha256=omit_sha, omitted_survivor_product_gcd=1,
                sector_lane_sha256=row_sha, omitting_last_lane_sha256=omit_last_sha,
                omitted_last_lane=rows[-1], stock_individual_gcd=1, stock_fold_gcd=1,
                fold_hex=format(fold,"x")),points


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
    order = frozen.ORDERS[31]
    frozen.check(order == 5168 == 16*17*19 and STEP == lcm(order,frozen.MODULUS) and
                 all(q < frozen.FLOOR and frozen.trial_prime(q) for q in frozen.SQUARES),
                 "wrong native owner order, step, or selector primes")
    menu,table = core.reconstruct_inventory(packets,F,P,height_e)
    modulus = R[31]
    frozen.check(core.digest((s,) for s in menu) == tiles.DIVISOR_SHA and frozen.hex_sha(modulus) == STOCK_SHA,
                 "wrong reduced owner-31 stock or bounded inventory")
    result,points = audit(table[TARGET],F,native,modulus,height_e,height_k)
    s,j,p = points[0]
    E,e = F*s,F*s*p
    frozen.check(P % s == 0 and height_e[0] <= e <= height_e[1] and
                 height_k[0]*e <= N <= height_k[1]*e and e % 96 == 1 and e % frozen.PHASE == frozen.ROOTS[1]
                 and p % order == 1 and all(frozen.local_read(E,p,q,*native) for q in frozen.SQUARES)
                 and N % e != 0 and modulus % p != 0, "wrong native signed projection control")
    lower,flags = frozen.exact_read(frozen.ADVERSE_E,*native,*height_k,*height_e)
    frozen.check(flags == (False,False) and lower % 3**5 == 3**4, "wrong archived exact-square control")
    result.update(target=TARGET, raw_lanes=LANE_COUNT, raw_addresses=RAW_COUNT, native_order=order,
                  lane_step=STEP, known_divisors=len(menu), known_divisor_sha256=tiles.DIVISOR_SHA,
                  lane_inventory_sha256=core.LANE_SHA, reduced_stock_sha256=STOCK_SHA,
                  reduced_stock_bits=modulus.bit_length(), prior_owner32_tag17_receipt_sha256=PRIOR_SHA,
                  native_projection_control=[s,j,p,1], archived_nonsquare_divisor=frozen.ADVERSE_E,
                  still_open=sorted(opened-{TARGET}))
    print(dumps(result,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
