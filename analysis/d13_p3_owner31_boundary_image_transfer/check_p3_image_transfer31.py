#!/usr/bin/env python3
"""Transfer an authenticated complete owner-31 stock image to two different prefixes."""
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
import check_p3_capacity30 as cap30
import check_p3_canonical31 as canon

IMAGE_SHA = "3977a61c9b720cefe8d5a41e8f9be0c84e6c4b0521d7b74d28fa4fa8e563a2bc"
ROWS = (((29,31,32),17,3168481),((31,32,35),17,3168481))
EXPECTED = ((304534427772,304534427771),(304534422031,304534422029))


def covered(new,old):
    a,b,n,d = new
    A,B,N,D = old
    return (n > 0 and N > 0 and A <= a <= b <= B
            and (a-A)%D == 0 and d%D == 0)


def reverse_witness(b,E,theta,prefix_order,ymin,lo,U,step):
    residue,period = src.join(1,prefix_order,
                              theta*pow(E*b,-1,src.MODULUS)%src.MODULUS,src.MODULUS)
    lower,upper = max(ymin,src.ceil_div(lo,b)),U//b
    y = joint.first(lower,residue,period)
    src.check(period == step and lower <= y <= upper
              and y%prefix_order == 1 and (E*b*y)%src.MODULUS == theta,
              "native endpoint lost its full reverse lift")
    return dict(y=y,window=[lower,upper],product=b*y)


def check_row(row,expected,F,N,P,roots,floors,height_e,height_k,previous,old):
    owners,tag,s = row
    prefix = [i for i in owners if i != 31]
    src.check(len(prefix) == 2 and P%s == 0 and s > src.LOW_S,
              "wrong original owner allocation or known factor")
    E,lo,hi,first,last,step = box = shift.signed_box(row,N,F,height_e,height_k,roots)
    ymin = floors[prefix[0]]*floors[prefix[1]]
    order = gcd(*(src.ORDERS[i] for i in prefix))
    delta = gcd(order,src.MODULUS)
    S = lcm(order,src.MODULUS)
    theta = roots[tag]
    b0,D = src.join(1,src.ORDERS[31],first%delta,delta)
    cap = last//ymin
    a,n = folds.clipped_progression(b0,D,floors[31],cap)
    B = a+(n-1)*D
    conductor = min(last//(ymin+S-1),(last-lo)//S)
    src.check(E == F*s and theta == previous["full_phase_root"]
              and (order,delta,first%delta,b0,D,S) == (2448,144,17,41345,46512,632270238048)
              and S != previous["certificate"]["reverse_prefix_step"]
              and cap != previous["certificate"]["interval"][1]
              and (cap,conductor) == expected and B <= conductor < cap < B+D
              and first%delta == (theta*pow(E,-1,src.MODULUS))%delta
              and last < ymin*lcm(src.ORDERS[31],src.MODULUS)
              and a-D < floors[31] <= a and B <= cap < B+D,
              "wrong full signed cut, distinct period, or upper cap")

    room = [B*(ymin+S-1),lo+B*S]
    src.check(max(room) <= last and
              max((conductor+1)*(ymin+S-1),lo+(conductor+1)*S) > last,
              "uniform reverse-room boundary changed")
    _,tail_count = folds.clipped_progression(b0,D,conductor+1,cap)
    src.check(tail_count == 0,"actual projected tail needs an exact reverse exception check")
    src.check(covered((a,B,n,D),old)
              and not covered((a,B,n,D),(old[0],old[1]-old[3],old[2]-1,old[3])),
              "missing final address or incomplete ancestor coverage")
    endpoints = {str(b):reverse_witness(b,E,theta,order,ymin,lo,last,S) for b in (a,B)}
    taper = endpoints[str(B)]["product"]
    e_end = E*taper
    bad = a+src.ORDERS[31]
    src.check(height_e[0] <= e_end <= height_e[1]
              and height_k[0]*e_end <= N <= height_k[1]*e_end
              and e_end%96 == tag and (B+D)*ymin > last
              and a <= bad <= B and bad%src.ORDERS[31] == 1 and bad%delta != first%delta
              and src.join(1,order,theta*pow(E*bad,-1,src.MODULUS)%src.MODULUS,src.MODULUS) is None,
              "endpoints or outside-residue control changed")
    return dict(row=row,prefix_owners=prefix,prefix_floors=[floors[i] for i in prefix],
                physical_and_signed=box,prefix_min=ymin,prefix_order=order,reverse_period=S,
                common_phase_divisor=delta,projected_residue=b0,projected_step=D,
                cap=cap,conductor=conductor,image=[a,B,n],room=room,
                reverse_endpoints=endpoints,raw_tail=[conductor+1,cap],
                raw_tail_image_count=tail_count,raw_endpoint_e=e_end,
                raw_endpoint_exact_quotient=(N%e_end==0),bad_residue=bad)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("caps","handoff","allocation_receipt","owner29_prefix","owner29_tail",
                 "owner35_receipt","order17_receipt","singleton33_receipt","pair33_receipt",
                 "triple33_receipt","mixed_receipt","capacity30_receipt","image31_receipt"):
        parser.add_argument(name,type=Path)
    args = parser.parse_args()
    ap = mixed.load_pin(args.allocation_receipt,folds.PRIOR_SHA)
    tail29 = mixed.load_pin(args.owner29_tail,shift.TAIL29_SHA)
    order17 = mixed.load_pin(args.order17_receipt,single.GATE_SHA)
    one = mixed.load_pin(args.singleton33_receipt,pair.SINGLETON_SHA)
    two = mixed.load_pin(args.pair33_receipt,triple.PAIR_SHA)
    three = mixed.load_pin(args.triple33_receipt,mixed.TRIPLE_SHA)
    m = mixed.load_pin(args.mixed_receipt,joint.PARENT_SHA)
    cap = mixed.load_pin(args.capacity30_receipt,canon.CAPACITY_SHA)
    old_image = mixed.load_pin(args.image31_receipt,IMAGE_SHA)
    handoff = mixed.load_pin(args.handoff,src.HANDOFF)
    caps = args.caps.read_bytes()
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = src.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    native = N,A,H,g,sigma
    F = src.MARKS[2]
    owners = sorted({i for row in ROWS for i in row[0]})
    stock_pins = {i:src.hex_sha(R[i]) for i in owners}
    src.check(all(stock_pins[i] == ap["source_pins"]["reduced_stock_hex_sha256"][str(i)] for i in owners)
              and stock_pins[31] == old_image["pins"]["stock_hex_sha256"]["31"]
              and old_image["row"] == [list(canon.ROW[0]),canon.ROW[1],canon.ROW[2]]
              and old_image["row_transition"] == [327,326]
              and cap["row_transition"] == [328,327],
              "wrong authentic stock or ancestor ledger")
    cert = old_image["certificate"]
    val = int(cert["stock_fold_hex"],16)
    A0,B0,N0 = cert["addresses"]
    R0,D0 = cert["projection"]
    src.check((A0,B0,N0,R0,D0) == (296728554689,304534384577,167825,41345,46512)
              and A0%D0 == R0 and B0 == A0+D0*(N0-1)
              and 0 <= val < R[31] and gcd(val,R[31]) == cert["stock_gcd"] == 1
              and src.hex_sha(val) == cert["stock_fold_hex_sha256"],
              "incomplete or nonunit ancestor image")
    short = val*pow(B0,-1,R[31])%R[31]
    src.check(src.hex_sha(short) == cert["omitted"][1] and gcd(short,R[31]) == 1
              and short != val,"ancestor's unit but incomplete product control changed")

    floors = {i:1+d*src.ceil_div(src.FLOOR-1,d) for i,d in src.ORDERS.items()}
    floors[29] = shift.inherit_owner29(args.owner29_prefix.read_bytes(),tail29,R[29],src.ORDERS[29])
    owner35 = gate.authenticate_owner35(args.owner35_receipt.read_bytes(),R[35],floors[29])
    floors[35] = owner35["new_owner_floor"]
    roots = {t:src.join(r,src.PHASE,t%32,32)[0] for t,r in src.ROOTS.items()}
    before = cap30.inherited_live(packets,native,P,height_e,height_k,roots,floors,order17,one,two,three,m)
    live = [row for row in before if row not in (cap30.ROW,canon.ROW)]
    src.check(len(live) == 326 and transfer.digest_rows(live) == old_image["remaining_rows_sha256"]
              and all(row in live for row in ROWS)
              and height_e == (src.ceil_div(N,height_k[1]),N//height_k[0])
              and {str(t):v for t,v in roots.items()} == ap["signed_product_roots"],
              "wrong live inventory, original signed phase or physical cuts")
    checked = [check_row(row,expected,F,N,P,roots,floors,height_e,height_k,old_image,(A0,B0,N0,D0))
               for row,expected in zip(ROWS,EXPECTED)]
    remaining = [row for row in live if row not in ROWS]
    out = dict(scope="original fixed-U j=9 high-s p3-only tag17 owner31 image transfer",
               row_transition=[326,len(remaining)],closed_rows=checked,
               ancestor_image=[A0,B0,N0,D0],ancestor_product_sha256=cert["stock_fold_hex_sha256"],
               inherited_unit_gcd=1,prior_room_period=cert["reverse_prefix_step"],
               prior_upper_cap=cert["interval"][1],omitted_ancestor=cert["omitted"],
               phase_root=roots[17],F=F,
               box_columns=["E","physical_lo","physical_hi","signed_first","signed_last","step"],
               quotient_identity="k=f28*q*p2*(P/s)*prod_i(R_i/u_i), e=p3*s*prod_i u_i, u_i|R_i",
               remaining_rows_sha256=transfer.digest_rows(remaining),
               pins=dict(caps_sha256=src.CAPS,handoff_sha256=src.HANDOFF,
                         allocation_receipt_sha256=folds.PRIOR_SHA,
                         owner29_prefix_sha256=transfer.TRIPLE_SHA,owner29_tail_sha256=shift.TAIL29_SHA,
                         owner35_receipt_sha256=gate.OWNER35_SHA,order17_receipt_sha256=single.GATE_SHA,
                         singleton33_receipt_sha256=pair.SINGLETON_SHA,pair33_receipt_sha256=triple.PAIR_SHA,
                         triple33_receipt_sha256=mixed.TRIPLE_SHA,mixed_receipt_sha256=joint.PARENT_SHA,
                         capacity30_receipt_sha256=canon.CAPACITY_SHA,image31_receipt_sha256=IMAGE_SHA,
                         stocks=stock_pins))
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
