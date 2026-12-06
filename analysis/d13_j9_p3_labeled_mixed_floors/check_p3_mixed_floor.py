#!/usr/bin/env python3
"""Transfer labeled residue floors to six live mixed-owner p3-only rows."""
import argparse
from itertools import product
from json import dumps, loads
from math import gcd, prod
from pathlib import Path

import check_multiprime_allocation as allocation
import check_owner35 as src
import check_p3_29triple as folds
import check_p3_floor_transfer as transfer
import check_p3_owner35_floor as shift
import check_p3_order17 as gate
import check_p3_singleton33 as single
import check_p3_pair33 as pair
import check_p3_triple33 as triple

TRIPLE_SHA = "8afc9a1be9199a285fb52963297aac9a2d516adae25ed72edde68a3721bb3b15"
S = 2547841
RAISED = {29,35}
COMPANION = {31,32}
PROJECTED = (389539272961,300947477329,373100049073)


def load_pin(path,digest):
    return loads(src.pin(path.read_bytes(),digest))


def latest_bounds(one,two,three,stock,base):
    old = triple.old_thresholds(one,two,stock,base)
    fresh = three["new_fold"]
    value = int(fresh["fold_hex"],16)
    src.check({int(r):x for r,x in three["inherited_floors"].items()} == old
              and three["pins"]["pair33_receipt_sha256"] == triple.PAIR_SHA
              and 0 <= value < stock and gcd(value,stock) == fresh["gcd"] == 1
              and src.hex_sha(value) == fresh["fold_hex_sha256"],
              "wrong authenticated triple stock transfer")
    new = dict(old)
    for r,first,stop,count,*_ in fresh["lanes"]:
        src.check(count > 0 and first == old[r] == new[r]
                  and stop == first+pair.STEP*count
                  and pair.lane_lo(first,r) == first,
                  "old stock floor has a missing or shifted prefix")
        new[r] = stop
    src.check(new == {int(r):x for r,x in three["certified_floors"].items()},
              "triple stock ranges differ from the advertised floors")
    return old,new


def smallest_admitted(tables,mask):
    return min((prod(table[r] for table,r in zip(tables,residues)),residues)
               for residues in product(*tables) if prod(residues)%17 in mask)


def use_projection(row,F,N,R,native,height_e,height_k,roots,floors,lower33,mask):
    owners,tag,s = row
    E,lo,hi,first,last,period = shift.signed_box(row,N,F,height_e,height_k,roots)
    a,b,c = PROJECTED
    u = a*b*c
    e = E*u
    src.check([a%17,b%17,c%17] == [1,1,3]
              and a >= floors[29] and b >= floors[31] and c >= lower33[3]
              and all(src.trial_prime(x) and x%src.ORDERS[i] == 1
                      for i,x in zip(owners,PROJECTED))
              and lo <= first <= u <= last <= hi and (u-first)%period == 0
              and height_e[0] <= e <= height_e[1]
              and height_k[0]*e <= N <= height_k[1]*e and e%src.MODULUS == roots[tag]
              and e%96 == tag and src.local_read(E,u,19,*native)
              and u%17 not in mask and N%e != 0
              and all(gcd(x,R[i]) == 1 for i,x in zip(owners,PROJECTED)),
              "real signed prime projection countercontrol changed")
    return dict(row=row,factors=PROJECTED,u=u,e=e,u_mod17=3,
                stock_gcds=[1,1,1],exact_quotient=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean-values",action="store_true")
    for key in ("caps","handoff","allocation_receipt","owner29_prefix","owner29_tail","owner35_receipt",
                "order17_receipt","singleton33_receipt","pair33_receipt","triple33_receipt"):
        parser.add_argument(key,type=Path)
    args = parser.parse_args()
    prior = load_pin(args.allocation_receipt,folds.PRIOR_SHA)
    tail29 = load_pin(args.owner29_tail,shift.TAIL29_SHA)
    order17 = load_pin(args.order17_receipt,single.GATE_SHA)
    one = load_pin(args.singleton33_receipt,pair.SINGLETON_SHA)
    two = load_pin(args.pair33_receipt,triple.PAIR_SHA)
    three = load_pin(args.triple33_receipt,TRIPLE_SHA)
    handoff = load_pin(args.handoff,src.HANDOFF)
    caps = args.caps.read_bytes()
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = src.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    native = N,A,H,g,sigma
    F,stock = src.MARKS[2],R[33]
    src.check(src.hex_sha(stock) == single.STOCK33_SHA == three["pins"]["owner33_stock_hex_sha256"]
              and src.ORDERS[33] == pair.ORDER and gcd(stock,17) == 1,
              "wrong reduced owner-33 stock or order")
    floors = {i:1+d*src.ceil_div(src.FLOOR-1,d) for i,d in src.ORDERS.items()}
    floors[29] = shift.inherit_owner29(args.owner29_prefix.read_bytes(),tail29,R[29],src.ORDERS[29])
    owner35 = gate.authenticate_owner35(args.owner35_receipt.read_bytes(),R[35],floors[29])
    floors[35] = owner35["new_owner_floor"]
    roots = {t:src.join(r,src.PHASE,t%32,32)[0] for t,r in src.ROOTS.items()}
    menu,_,_,base,_,_ = transfer.enumerate_rows(packets,native,P,height_e,height_k,roots,floors,floors[29])
    gone = {(tuple(x[0]),x[1],x[2]) for x in order17["excluded_rows"]+three["rows"]}
    gone |= {(tuple(x[0][0]),x[0][1],x[0][2])
             for part in one["native_lanes"].values() for x in part["rows"]}
    gone |= {(tuple(x[0][0]),x[0][1],x[0][2]) for x in two["rows"]}
    live = [row for row in base if row not in gone]
    src.check(menu == prior["smallest_cap_menu"] and P%S == 0 and S > src.LOW_S
              and {str(t):r for t,r in roots.items()} == prior["signed_product_roots"]
              and height_e == (src.ceil_div(N,height_k[1]),N//height_k[0])
              and len(live) == three["row_transition"][1] == 334
              and transfer.digest_rows(live) == three["remaining_rows_sha256"],
              "wrong original signed live ledger")
    former33,latest33 = latest_bounds(one,two,three,stock,floors[33])
    coeffs = triple.read_native_mask(S,F*S,native)
    mask = triple.MASKS[S]
    src.check(coeffs == three["coefficients"][str(S)]
              and list(mask) == three["masks"][str(S)],"wrong depth-three product gate")

    entries,remaining = [],[]
    for row in live:
        owners,tag,s = row
        raised = RAISED.intersection(owners)
        companion = COMPANION.intersection(owners)
        if s != S or len(raised) != 1 or len(companion) != 1 or owners.count(33) != 1:
            remaining.append(row)
            continue
        a,b = next(iter(raised)),next(iter(companion))
        src.check(tuple(sorted((a,b,33))) == owners
                  and src.ORDERS[a]%17 == src.ORDERS[b]%17 == 0
                  and floors[a]%src.ORDERS[a] == floors[b]%src.ORDERS[b] == 1,
                  "owner label, prime order, or multiplicity changed")
        E,lo,hi,first,last,step = shift.signed_box(row,N,F,height_e,height_k,roots)
        baseA,baseB = {1:floors[a]},{1:floors[b]}
        old_masked,_ = smallest_admitted((baseA,baseB,former33),mask)
        new_masked,attains = smallest_admitted((baseA,baseB,latest33),mask)
        uncoupled = floors[a]*floors[b]*min(latest33.values())
        src.check(E == F*S and max(old_masked,uncoupled) <= last < new_masked
                  and attains == (1,1,4),
                  "threshold improves only when the right owner and product mask are used")
        entries.append([row,[a,b,33],[lo,hi,first,last,step],floors[a],floors[b],
                        old_masked,uncoupled,new_masked,attains])
    src.check((len(entries),len(remaining)) == (6,328),"unexpected mixed exact scope")
    control = use_projection(((29,31,33),1,S),F,N,R,native,height_e,height_k,roots,floors,latest33,mask)
    neighboring = ((29,30,33),1,S)
    src.check(neighboring in remaining and src.ORDERS[30]%17 != 0,
              "the unrestricted-companion control must stay live")
    d = src.ORDERS[30]
    lane30 = {}
    for r in range(1,17):
        root,step = src.join(1,d,r,17)
        lane30[r] = floors[30]+(root-floors[30])%step
    neighbor_bound,neighbor_residues = smallest_admitted(({1:floors[29]},lane30,latest33),mask)
    neighbor_cap = shift.signed_box(neighboring,N,F,height_e,height_k,roots)[4]
    src.check(neighbor_bound <= neighbor_cap and neighbor_residues == (1,3,3),
              "using the forced-label rule on owner 30 would give a wrong bound")
    if args.lean_values:
        print("-- Generated by check_p3_mixed_floor.py --lean-values.")
        print("import MixedThreshold\nimport TripleMask\n\nnamespace NativeMixedData\n")
        print("def floors33 : Array Nat := #["+", ".join(map(str,[0,*latest33.values()]))+"]")
        print(f"def floorA : Nat := {min(row[3] for row in entries)}")
        print(f"def floorB : Nat := {min(row[4] for row in entries)}")
        print(f"def cap : Nat := {max(row[2][3] for row in entries)}")
        print(f"def minimum : Nat := {min(row[7] for row in entries)}")
        print("\nend NativeMixedData")
        return

    out = dict(scope="p3-only j=9 high-s 2547841, one owner each from {29,35}, {31,32}, {33}",
               F=F,row_transition=[len(live),len(remaining)],entries=entries,
               columns=["row","labeled_owners","physical_and_signed","floorA","floorB",
                        "previous_masked","current_without_mask","current_masked","min_residues"],
               physical_columns=["physical_lo","physical_hi","signed_first","signed_last","signed_step"],
               normalized_coefficients=coeffs, product_mask=mask,
               projected_control=control,
               unforced_neighbor=[neighboring,neighbor_cap,neighbor_bound,neighbor_residues],
               former33_floors=former33,latest33_floors=latest33,
               remaining_rows_sha256=transfer.digest_rows(remaining),
               quotient_identity="k=f28*q*p2*(P/s)*prod_i(R_i/u_i), e=p3*s*prod_i u_i, u_i|R_i",
               pins=dict(caps_sha256=src.CAPS,handoff_sha256=src.HANDOFF,
                         allocation_receipt_sha256=folds.PRIOR_SHA,
                         owner29_prefix_sha256=transfer.TRIPLE_SHA,owner29_tail_sha256=shift.TAIL29_SHA,
                         owner35_receipt_sha256=gate.OWNER35_SHA,order17_receipt_sha256=single.GATE_SHA,
                         singleton33_receipt_sha256=pair.SINGLETON_SHA,pair33_receipt_sha256=triple.PAIR_SHA,
                         triple33_receipt_sha256=TRIPLE_SHA,owner33_stock_hex_sha256=single.STOCK33_SHA))
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
