#!/usr/bin/env python3
"""Exact canonical phase lift and cap-entry threshold on one owner-31 row."""
import argparse
from json import dumps
from math import gcd, lcm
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
import check_p3_mixed_floor as mixed
import check_p3_joint23 as joint
import check_p3_capacity30 as prior

CAPACITY_SHA = "6eacd3bc1e335bb362bc64635147cf9e6f3d7680b6cf115c8593146e0895a052"
ROW = ((30,31,35),17,3168481)
EMPTY = (296728576273,389539441873)
ACCEPT = (296729843041,298441545137,391900344481)


def lift(prefix,E,phase,lo,hi,lower,owner):
    a,c = prefix
    y = a*c
    mod,order = src.MODULUS,src.ORDERS[owner]
    e0 = E*y
    src.check(gcd(e0,mod) == 1,"projected prefix has no inverse")
    projected = phase*pow(e0,-1,mod)%mod
    r,D = src.join(projected,mod,1,order)
    # A second CRT computation walks only one complete order cycle.
    checked = [projected+j*mod for j in range(order//gcd(order,mod))
               if (projected+j*mod)%order == 1]
    src.check(checked == [r] and D == lcm(mod,order),
              "full phase and order class disagree")
    L,H = max(lower,src.ceil_div(lo,y)),hi//y
    first = joint.first(L,r,D)
    src.check(0 < L <= H < D and (H-L)<D and 0 <= r < D
              and first%D == r and first-D < L <= first
              and (first <= H) == (L <= r <= H)
              and (E*y*r)%mod == phase and r%order == 1,
              "canonical and rounded full lifts disagree")
    # For any upper V below the original hi, if the residue is above L
    # the entry is exactly y*r. No other lift can enter that box.
    entry = y*r if r >= L else None
    return dict(prefix=prefix,pair_product=y,projected_phase=projected,canonical=r,period=D,
                window=[L,H],first_signed=first,admitted=first <= H,entry_product=entry)


def check_prefix_labels(prefix,floors):
    src.check(all(x >= floors[i] and x%src.ORDERS[i] == 1 and src.trial_prime(x)
                  for i,x in zip((30,35),prefix))
              and prefix[0]%8208 != 1,
              "wrong prime projection or overlaps earlier owner-30 stock lanes")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for k in ("caps","handoff","allocation_receipt","owner29_prefix","owner29_tail",
              "owner35_receipt","order17_receipt","singleton33_receipt","pair33_receipt",
              "triple33_receipt","mixed_receipt","capacity30_receipt"):
        parser.add_argument(k,type=Path)
    args = parser.parse_args()
    ap = mixed.load_pin(args.allocation_receipt,folds.PRIOR_SHA)
    tail29 = mixed.load_pin(args.owner29_tail,shift.TAIL29_SHA)
    g17 = mixed.load_pin(args.order17_receipt,single.GATE_SHA)
    one = mixed.load_pin(args.singleton33_receipt,pair.SINGLETON_SHA)
    two = mixed.load_pin(args.pair33_receipt,triple.PAIR_SHA)
    three = mixed.load_pin(args.triple33_receipt,mixed.TRIPLE_SHA)
    m = mixed.load_pin(args.mixed_receipt,joint.PARENT_SHA)
    previous = mixed.load_pin(args.capacity30_receipt,CAPACITY_SHA)
    handoff = mixed.load_pin(args.handoff,src.HANDOFF)
    caps = args.caps.read_bytes()
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = src.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    native = N,A,H,g,sigma
    F = src.MARKS[2]
    owners,tag,s = ROW
    stock_pins = {i:src.hex_sha(R[i]) for i in owners}
    prior_residue = int(previous["stock_fold"]["fold_hex"],16)
    src.check(all(stock_pins[i] == ap["source_pins"]["reduced_stock_hex_sha256"][str(i)]
                  for i in owners)
              and previous["pins"]["owner30_stock_hex_sha256"] == stock_pins[30]
              and gcd(prior_residue,R[30]) == previous["stock_fold"]["gcd"] == 1,
              "wrong source stock or inherited receipt")
    floors = {i:1+d*src.ceil_div(src.FLOOR-1,d) for i,d in src.ORDERS.items()}
    floors[29] = shift.inherit_owner29(args.owner29_prefix.read_bytes(),tail29,R[29],src.ORDERS[29])
    owner35 = gate.authenticate_owner35(args.owner35_receipt.read_bytes(),R[35],floors[29])
    floors[35] = owner35["new_owner_floor"]
    roots = {t:src.join(r,src.PHASE,t%32,32)[0] for t,r in src.ROOTS.items()}
    live_before = prior.inherited_live(packets,native,P,height_e,height_k,roots,floors,g17,one,two,three,m)
    live = [row for row in live_before if row != prior.ROW]
    src.check(previous["row"] == [list(prior.ROW[0]),prior.ROW[1],prior.ROW[2]]
              and previous["row_transition"] == [328,327] and ROW in live
              and len(live) == 327 and transfer.digest_rows(live) == previous["remaining_rows_sha256"]
              and P%s == 0 and s > src.LOW_S
              and height_e == (src.ceil_div(N,height_k[1]),N//height_k[0])
              and {str(t):r for t,r in roots.items()} == ap["signed_product_roots"],
              "wrong exact live row, typed owners, phase, or physical cuts")

    E,lo,hi,first_signed,last_signed,step = box = shift.signed_box(
        ROW,N,F,height_e,height_k,roots)
    ymin = floors[30]*floors[35]
    D = lcm(src.MODULUS,src.ORDERS[31])
    canonical = hi//D+1
    width = (hi-lo)//D+1
    src.check(E == F*s and (canonical,width,D) ==
              (2930154825145091716230,61690225248712081746,12013134522912)
              and hi//canonical < D <= hi//(canonical-1)
              and width*D > hi-lo >= (width-1)*D
              and ymin >= canonical >= width and hi//ymin < D,
              "wrong uniform canonical or width threshold")
    mask17 = single.native_mask(s,F,native)[1]

    check_prefix_labels(EMPTY,floors)
    empty = lift(EMPTY,E,roots[tag],lo,hi,floors[31],31)
    L,H = empty["window"]
    weak = joint.first(L,1,src.ORDERS[31])
    src.check(L <= weak <= H < empty["canonical"] == 3200503273073
              and not empty["admitted"],"empty full-phase prefix control changed")
    empty["weaker_owner_only"] = weak

    a,b,c = ACCEPT
    check_prefix_labels((a,c),floors)
    survivor = lift((a,c),E,roots[tag],lo,hi,floors[31],31)
    y = a*c
    u,e = y*b,E*y*b
    src.check(survivor["admitted"] and survivor["canonical"] == b and survivor["entry_product"] == u
              and src.trial_prime(b) and b%src.ORDERS[31] == 1 and b >= floors[31]
              and lo <= first_signed <= u <= last_signed <= hi and (u-first_signed)%step == 0
              and e%src.MODULUS == roots[tag] and e%96 == tag
              and height_e[0] <= e <= height_e[1]
              and height_k[0]*e <= N <= height_k[1]*e
              and u%17 in mask17 and src.local_read(E,u,19,*native)
              and (a%96,b%96,c%96) == (1,17,1)
              and (u-1)//y == b-1 and u//y == b
              and (e-1)//E == u-1 and e//E == u
              and all(gcd(x,R[i]) == 1 for i,x in zip(owners,ACCEPT)) and N%e != 0,
              "native exact entry cap or retained projection changed")
    survivor.update(factors=ACCEPT,e=e,mod17_19=[u%17,u%19],stock_gcds=[1,1,1],
                    exact_quotient=False,previous_product_cap=u-1,
                    previous_e_cap=e-1,entry_e_cap=e)
    out = dict(scope="one original p3-only j=9 high-s tag17 sibling, ordered as 30,31,35",
               row=ROW,row_transition=[327,327],F=F,physical_and_signed=box,
               box_columns=["E","physical_lo","physical_hi","signed_first","signed_last","step"],
               full_phase_root=roots[tag],floors={i:floors[i] for i in owners},
               orders={i:src.ORDERS[i] for i in owners},period=D,prefix_min=ymin,
               physical_third_cap=hi//ymin,signed_third_cap=last_signed//ymin,
               threshold_for_canonical_upper=canonical,threshold_for_width=width,
               maximum_width_bound=(hi-lo)//ymin,empty_prefix=empty,projected_prefix=survivor,
               quotient_identity="k=f28*q*p2*(P/s)*prod_i(R_i/u_i), e=p3*s*prod_i u_i, u_i|R_i",
               prior_live_sha256=previous["remaining_rows_sha256"],
               pins=dict(caps_sha256=src.CAPS,handoff_sha256=src.HANDOFF,
                         allocation_receipt_sha256=folds.PRIOR_SHA,
                         owner29_prefix_sha256=transfer.TRIPLE_SHA,owner29_tail_sha256=shift.TAIL29_SHA,
                         owner35_receipt_sha256=gate.OWNER35_SHA,order17_receipt_sha256=single.GATE_SHA,
                         singleton33_receipt_sha256=pair.SINGLETON_SHA,pair33_receipt_sha256=triple.PAIR_SHA,
                         triple33_receipt_sha256=mixed.TRIPLE_SHA,mixed_receipt_sha256=joint.PARENT_SHA,
                         capacity30_receipt_sha256=CAPACITY_SHA,stock_hex_sha256=stock_pins))
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
