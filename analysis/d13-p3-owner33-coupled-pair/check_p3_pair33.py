#!/usr/bin/env python3
"""Close the two-owner-33 subfamilies with residue-specific factor floors."""
import argparse
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt
from pathlib import Path

import check_multiprime_allocation as allocation
import check_owner35 as source
import check_p3_29triple as folds
import check_p3_floor_transfer as transfer
import check_p3_owner35_floor as shift
import check_p3_order17 as gate
import check_p3_singleton33 as single

SINGLETON_SHA = "3ed9f5896850e4c4b7e7854d4489e87b649ab4229a7c498a4cafa49d8f89b830"
SPARED = (6,11)
ORDER, MOD = 8208, 17
STEP = ORDER*MOD
PROJECTION = (320064639841,349829096833,309783687553)


def lane_lo(lo,r):
    z,step = source.join(1,ORDER,r,MOD)
    source.check(step == STEP,"wrong combined owner and mask step")
    return lo+(z-lo)%step


def inherited_prefixes(receipt,stock,L):
    bounds = {r:lane_lo(L,r) for r in range(1,MOD)}
    for s,(beta,mask) in single.MASKS.items():
        part = receipt["native_lanes"][str(s)]
        value = int(part["fold_hex"],16)
        source.check(part["beta"] == beta and part["mask"] == list(mask)
                     and [x[0] for x in part["lanes"]] == list(mask)
                     and part["original_order"] == ORDER
                     and 0 <= value < stock and gcd(value,stock) == part["stock_gcd"] == 1
                     and source.hex_sha(value) == part["fold_hex_sha256"],
                     "old owner-33 fold is from the wrong mask, stock, or order")
        for r,first,last,step,count,*_ in part["lanes"]:
            source.check(first == lane_lo(L,r) and step == STEP and count > 0
                         and last == first+step*(count-1)
                         and last <= part["cap"] < last+step,
                         "old lane was incomplete or did not start at the inherited floor")
            bounds[r] = max(bounds[r],last+step)
    return bounds


def thresholds(inherited,caps,masks):
    source.check(all(r*q%MOD not in m for m in masks.values() for r in SPARED for q in SPARED),
                 "the two spared residues can form an allowed product")
    balanced = max(isqrt(U)+1 for U in caps.values())
    out = {}
    for r,start in inherited.items():
        if r in SPARED:
            out[r] = start
            continue
        required = max([start,balanced] + [
            U//inherited[q]+1 for s,U in caps.items()
            for q in SPARED if r*q%MOD in masks[s]
        ])
        out[r] = lane_lo(required,r)
        source.check(out[r]-STEP < required <= out[r],"wrong rounded threshold")
    for s,U in caps.items():
        source.check(all(out[r]*out[q] > U for r in out for q in out if r*q%MOD in masks[s]),
                     "allowed product edge still fits the row cap")
    return out


def fold_new(start,cutoff,stock):
    residue,lanes = 1,[]
    for r,first in start.items():
        count = (cutoff[r]-first)//STEP
        source.check(first+count*STEP == cutoff[r] and count >= 0,
                     "nonadjacent or out-of-order new interval")
        if not count:
            continue
        f,tiles,digest = folds.contiguous_fold(first,STEP,count,stock)
        residue = residue*f%stock
        lanes.append([r,first,cutoff[r],count,source.hex_sha(f),digest,tiles[-1]])

    # Independent traversal through the base order, applying both exact lane endpoints.
    seen = dict.fromkeys(start,0)
    second = 1
    addresses = sha256()
    for a in range(min(start.values()),max(cutoff.values()),ORDER):
        r = a%MOD
        if r and start[r] <= a < cutoff[r]:
            second = second*a%stock
            seen[r] += 1
            addresses.update(f"{a}\n".encode("ascii"))
    source.check(second == residue and gcd(residue,stock) == 1
                 and all(seen[r] == (cutoff[r]-start[r])//STEP for r in start)
                 and sum(seen.values()) == 5061200,
                 "independent folds or complete coverage failed")
    r,first,after,count,*_ = lanes[0]
    last = after-STEP
    omitted = residue*pow(last,-1,stock)%stock
    source.check(omitted != residue and gcd(omitted,stock) == 1
                 and not folds.covers(count,[(0,count-1)]),
                 "last-address omission control failed")
    return dict(lanes=lanes,new_count=sum(seen.values()),fold_hex=format(residue,"x"),
                fold_hex_sha256=source.hex_sha(residue),stock_gcd=1,
                addresses_sha256=addresses.hexdigest(),
                omitted=[r,last,source.hex_sha(omitted),1])


def replay_projection(row,box,N,F,height_e,height_k,roots,floors,threshold,native,stock):
    a,b,c = PROJECTION
    E,lo,hi,last,cap = box
    u = a*b*c
    e = E*u
    source.check(row == ((31,33,33),1,3168481) and E == F*row[2]
                 and [a%17,b%17] == list(SPARED) and c%17 == 1
                 and all(x%ORDER == 1 for x in (a,b)) and c%source.ORDERS[31] == 1
                 and all(source.trial_prime(x) for x in (a,b,c))
                 and a >= threshold[6] and b >= threshold[11] and c >= floors[31]
                 and lo <= u <= last <= hi and a*b <= cap
                 and height_e[0] <= e <= height_e[1]
                 and height_k[0]*e <= N <= height_k[1]*e
                 and e%source.MODULUS == roots[1] and e%96 == 1
                 and source.local_read(E,u,19,*native)
                 and not source.local_read(E,u,17,*native)
                 and gcd(a,stock) == gcd(b,stock) == 1 and N%e != 0,
                 "native signed-height projection countercontrol changed")
    return dict(row=row,factors=PROJECTION,u=u,e=e,pair_product=a*b,pair_residue=u%17,
                exact_quotient=False,paired_stock_gcds=[1,1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean-values",action="store_true")
    for name in ("caps","handoff","allocation_receipt","owner29_prefix","owner29_tail",
                 "owner35_receipt","order17_receipt","singleton33_receipt"):
        parser.add_argument(name,type=Path)
    args = parser.parse_args()
    history = loads(source.pin(args.allocation_receipt.read_bytes(),folds.PRIOR_SHA))
    tail29 = loads(source.pin(args.owner29_tail.read_bytes(),shift.TAIL29_SHA))
    gate17 = loads(source.pin(args.order17_receipt.read_bytes(),single.GATE_SHA))
    singleton = loads(source.pin(args.singleton33_receipt.read_bytes(),SINGLETON_SHA))
    handoff = loads(source.pin(args.handoff.read_bytes(),source.HANDOFF))
    caps = args.caps.read_bytes()
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = source.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    native = N,A,H,g,sigma
    F, stock = source.MARKS[2], R[33]
    source.check(source.hex_sha(stock) == single.STOCK33_SHA == singleton["pins"]["owner33_stock_hex_sha256"]
                 and source.ORDERS[33] == ORDER and gcd(stock,MOD) == 1,
                 "unexpected reduced owner-33 stock")
    floors = {i:1+d*source.ceil_div(source.FLOOR-1,d) for i,d in source.ORDERS.items()}
    floors[29] = shift.inherit_owner29(args.owner29_prefix.read_bytes(),tail29,R[29],source.ORDERS[29])
    owner35 = gate.authenticate_owner35(args.owner35_receipt.read_bytes(),R[35],floors[29])
    floors[35] = owner35["new_owner_floor"]
    roots = {t:source.join(r,source.PHASE,t%32,32)[0] for t,r in source.ROOTS.items()}
    menu,_,_,before_gate,_,_ = transfer.enumerate_rows(
        packets,native,P,height_e,height_k,roots,floors,floors[29])
    excluded_old = {(tuple(row[0]),row[1],row[2]) for row in gate17["excluded_rows"]}
    after_gate = [row for row in before_gate if row not in excluded_old]
    excluded_single = {(tuple(x[0][0]),x[0][1],x[0][2])
                       for part in singleton["native_lanes"].values() for x in part["rows"]}
    live = [row for row in after_gate if row not in excluded_single]
    source.check(menu == history["smallest_cap_menu"] and all(P%s == 0 for s in menu)
                 and {str(tag):r for tag,r in roots.items()} == history["signed_product_roots"]
                 and height_e == (source.ceil_div(N,height_k[1]),N//height_k[0])
                 and transfer.digest_rows(after_gate) == gate17["remaining_rows_sha256"]
                 and transfer.digest_rows(live) == singleton["remaining_rows_sha256"]
                 and len(live) == singleton["row_transition"][1] == 342,
                 "live paired inventory does not match authenticated prior rows")
    masks = {s:single.native_mask(s,F,native)[1] for s in single.MASKS}
    row_data, remaining, max_pair = [],[],dict.fromkeys(masks,0)
    for row in live:
        owners,tag,s = row
        if owners.count(33) != 2 or s not in masks:
            remaining.append(row)
            continue
        c = next(i for i in owners if i != 33)
        if source.ORDERS[c]%MOD != 0:
            remaining.append(row)
            continue
        E,lo,hi,first,last,step = shift.signed_box(row,N,F,height_e,height_k,roots)
        cap = last//floors[c]
        d = gcd(source.MODULUS,source.ORDERS[c])
        p_res,p_period = source.join(1,ORDER,first%d,d)
        p_cap = cap-(cap-p_res)%p_period
        source.check(floors[33]**2*floors[c] <= last
                     and (p_res,p_period) == (1,ORDER) and p_cap <= cap < p_cap+p_period,
                     "bad pair class or physical height quotient")
        row_data.append([row,c,lo,hi,first,last,step,floors[c],p_cap])
        max_pair[s] = max(max_pair[s],p_cap)
    source.check((len(row_data),len(remaining)) == (6,336)
                 and max_pair == {3168481:118628098075431313497649,3957697:94972120103722110012433},
                 "wrong paired native scope or caps")

    inherited = inherited_prefixes(singleton,stock,floors[33])
    cutoff = thresholds(inherited,max_pair,masks)
    control_row = ((31,33,33),1,3168481)
    cell = next(x for x in row_data if x[0] == control_row)
    control = replay_projection(control_row,(F*control_row[2],cell[2],cell[3],cell[5],cell[-1]),
                                N,F,height_e,height_k,roots,floors,cutoff,native,stock)
    # The pure projection passes product residue 3, although neither factor is in either singleton mask.
    source.check(2*10%17 == 3 and 3 in masks[3168481]
                 and all(r not in m for r in (2,10) for m in masks.values()),
                 "factorwise-mask false-input control changed")
    if args.lean_values:
        print("-- Generated by check_p3_pair33.py --lean-values.")
        print("import PairThreshold\n\nnamespace NativePairData\n")
        print("def floors : Array Nat := #["+", ".join(map(str,[0,*cutoff.values()]))+"]")
        print(f"def cap1 : Nat := {max_pair[3168481]}")
        print(f"def cap3 : Nat := {max_pair[3957697]}")
        print("\nend NativePairData")
        return
    folded = fold_new(inherited,cutoff,stock)
    out = dict(scope="original fixed-U j=9 high-s p3-only triples with two owner-33 factors",
               F=F, row_transition=[len(live),len(remaining)], rows=row_data, pair_caps=max_pair,
               row_columns=["row","companion_owner","physical_lo","physical_hi","signed_first",
                            "signed_last","signed_step","companion_floor","signed_pair_cap"],
               spared_residues=SPARED, inherited_floors=inherited, certified_floors=cutoff,
               lane_columns=["residue","start","exclusive_end","count","fold_sha256",
                             "tile_sha256","last_tile"],
               masks=masks, new_fold=folded, retained_signed_projection=control,
               false_factorwise_control=[2,10,3],
               remaining_rows_sha256=transfer.digest_rows(remaining),
               quotient_identity="k=f28*q*p2*(P/s)*prod_i(R_i/u_i), e=p3*s*prod_i u_i, u33=a*b|R33",
               pins=dict(caps_sha256=source.CAPS,handoff_sha256=source.HANDOFF,
                         allocation_receipt_sha256=folds.PRIOR_SHA,
                         owner29_prefix_sha256=transfer.TRIPLE_SHA,owner29_tail_sha256=shift.TAIL29_SHA,
                         owner35_receipt_sha256=gate.OWNER35_SHA,order17_receipt_sha256=single.GATE_SHA,
                         singleton33_receipt_sha256=SINGLETON_SHA,owner33_stock_hex_sha256=single.STOCK33_SHA))
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
