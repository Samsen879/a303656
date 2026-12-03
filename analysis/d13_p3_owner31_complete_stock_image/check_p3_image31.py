#!/usr/bin/env python3
"""Certify the entire canonical owner-31 image by one small stock product."""
import argparse
from hashlib import sha256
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

CANONICAL_SHA = "4ba993c0b08983b5111e02f0862c67d7ee9ccca95f13bbb87e1ddfa170f0a10c"
STOCK31_SHA = "380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
ROW = canon.ROW


def cover_image(E,theta,lo,last,ymin,floors,stock):
    M = src.MODULUS
    d = gcd(src.ORDERS[30],src.ORDERS[35])
    delta = gcd(M,d)
    inv = pow(E,-1,M)
    rho = theta*inv%M
    r,D = src.join(1,src.ORDERS[31],rho%delta,delta)
    bcap = last//ymin
    first,n = folds.clipped_progression(r,D,floors[31],bcap)
    end = first+(n-1)*D
    src.check((d,delta,rho%delta,r,D,first,end,n,bcap) ==
              (2736,144,17,41345,46512,296728554689,304534384577,167825,304534425430)
              and first-D < floors[31] <= first <= end <= bcap < end+D
              and ymin*(end+D) > last and D == lcm(src.ORDERS[31],delta),
              "wrong complete projected factor interval")
    ystep = lcm(M,d)
    dst = lcm(M,src.ORDERS[31])
    # These two inequalities give uniform room for the reverse progression.
    room1 = end*(ymin+ystep-1)
    room2 = lo+end*ystep
    src.check((ystep,dst) == (706654971936,12013134522912)
              and max(room1,room2) <= last and last < ymin*dst,
              "projected phase image lost its uniform reverse window")
    val,tiles,tiles_sha = folds.contiguous_fold(first,D,n,stock)
    reverse,records,tail = 1,sha256(),None
    for b in range(first,first+n*D,D):
        start,local_step = src.join(1,d,theta*pow(E*b,-1,M)%M,M)
        lower,upper = max(ymin,src.ceil_div(lo,b)),last//b
        y = joint.first(lower,start,local_step)
        src.check(local_step == ystep and lower <= y <= upper
                  and y%d == 1 and lo <= b*y <= last and (E*b*y)%M == theta,
                  "reverse projected prefix was lost")
        reverse = reverse*b%stock
        records.update(f"{b},{y}\n".encode("ascii"))
        tail = dict(b=b,y=y,prefix_window=[lower,upper],product=b*y)
    src.check(tail is not None and tail["b"] == end
              and reverse == val and gcd(val,stock) == 1,
              "reverse traversal disagrees or the stock product is nonunit")
    omitted = val*pow(end,-1,stock)%stock
    src.check(omitted != val and gcd(omitted,stock) == 1
              and not folds.covers(n,[(0,n-1)]),
              "genuine last projected address omission control changed")
    return dict(prefix_order=d,phase_divisor=delta,inverse_E=inv,product_phase=rho,
                projection=[r,D],interval=[floors[31],bcap],addresses=[first,end,n],
                reverse_prefix_step=ystep,uniform_room_bounds=[room1,room2],
                reverse_records_sha256=records.hexdigest(),reverse_endpoint=tail,
                stock_fold_hex=format(val,"x"),stock_gcd=1,stock_fold_hex_sha256=src.hex_sha(val),
                contiguous_count=len(tiles),tiles_sha256=tiles_sha,
                omitted=[end,src.hex_sha(omitted),1])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("caps","handoff","allocation_receipt","owner29_prefix","owner29_tail",
                 "owner35_receipt","order17_receipt","singleton33_receipt","pair33_receipt",
                 "triple33_receipt","mixed_receipt","capacity30_receipt","canonical_receipt"):
        parser.add_argument(name,type=Path)
    args = parser.parse_args()
    ap = mixed.load_pin(args.allocation_receipt,folds.PRIOR_SHA)
    tail29 = mixed.load_pin(args.owner29_tail,shift.TAIL29_SHA)
    gate17 = mixed.load_pin(args.order17_receipt,single.GATE_SHA)
    one = mixed.load_pin(args.singleton33_receipt,pair.SINGLETON_SHA)
    two = mixed.load_pin(args.pair33_receipt,triple.PAIR_SHA)
    three = mixed.load_pin(args.triple33_receipt,mixed.TRIPLE_SHA)
    m = mixed.load_pin(args.mixed_receipt,joint.PARENT_SHA)
    cap = mixed.load_pin(args.capacity30_receipt,canon.CAPACITY_SHA)
    previous = mixed.load_pin(args.canonical_receipt,CANONICAL_SHA)
    handoff = mixed.load_pin(args.handoff,src.HANDOFF)
    caps = args.caps.read_bytes()
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = src.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    native = N,A,H,g,sigma
    F = src.MARKS[2]
    owners,tag,s = ROW
    stock = R[31]
    pins = {i:src.hex_sha(R[i]) for i in owners}
    src.check(all(pins[i] == ap["source_pins"]["reduced_stock_hex_sha256"][str(i)]
                  for i in owners) and pins[31] == STOCK31_SHA and stock.bit_length() == 3635
              and cap["pins"]["owner30_stock_hex_sha256"] == pins[30]
              and gcd(int(cap["stock_fold"]["fold_hex"],16),R[30]) == cap["stock_fold"]["gcd"] == 1
              and previous["row"] == [list(owners),tag,s] and previous["row_transition"] == [327,327],
              "wrong authentic owner stocks or canonical predecessor")

    floors = {i:1+d*src.ceil_div(src.FLOOR-1,d) for i,d in src.ORDERS.items()}
    floors[29] = shift.inherit_owner29(args.owner29_prefix.read_bytes(),tail29,R[29],src.ORDERS[29])
    floor35 = gate.authenticate_owner35(args.owner35_receipt.read_bytes(),R[35],floors[29])
    floors[35] = floor35["new_owner_floor"]
    roots = {t:src.join(r,src.PHASE,t%32,32)[0] for t,r in src.ROOTS.items()}
    base = cap30.inherited_live(packets,native,P,height_e,height_k,roots,floors,gate17,one,two,three,m)
    live = [row for row in base if row != cap30.ROW]
    src.check(len(live) == 327 and ROW in live and
              transfer.digest_rows(live) == cap["remaining_rows_sha256"] == previous["prior_live_sha256"]
              and P%s == 0 and s > src.LOW_S
              and height_e == (src.ceil_div(N,height_k[1]),N//height_k[0])
              and {str(t):r for t,r in roots.items()} == ap["signed_product_roots"],
              "wrong live signed row, source cuts, or divisibility")

    E,lo,hi,first,last,step = box = shift.signed_box(ROW,N,F,height_e,height_k,roots)
    ymin = floors[30]*floors[35]
    src.check(list(box) == previous["physical_and_signed"] and ymin == previous["prefix_min"]
              and E == F*s and roots[tag] == previous["full_phase_root"],
              "wrong authenticated canonical physical box")
    cert = cover_image(E,roots[tag],lo,last,ymin,floors,stock)
    a,b,c = canon.ACCEPT
    q = canon.lift((a,c),E,roots[tag],lo,hi,floors[31],31)
    empty = canon.lift(canon.EMPTY,E,roots[tag],lo,hi,floors[31],31)
    p0,pend,n = cert["addresses"]
    residue,period = cert["projection"]
    src.check(q["admitted"] and q["canonical"] == b
              and q["entry_product"] == previous["projected_prefix"]["entry_product"]
              and p0 <= b <= pend and b%period == residue
              and gcd(b,stock) == 1 and N%(E*a*b*c) != 0
              and not empty["admitted"] and empty["canonical"] > pend,
              "original canonical controls or stock rejection changed")
    out = dict(scope="one original p3-only j=9 high-s (30,31,35) tag17 row",
               row=ROW,row_transition=[327,326],F=F,physical_and_signed=box,
               box_columns=["E","physical_lo","physical_hi","signed_first","signed_last","step"],
               full_phase_root=roots[tag],prefix_min=ymin,
               factor_floors={i:floors[i] for i in owners},orders={i:src.ORDERS[i] for i in owners},
               certificate=cert,canonical_control=[b,(b-p0)//period,1],
               empty_control=[empty["canonical"],empty["window"]],
               quotient_identity="k=f28*q*p2*(P/s)*(R30/a)*(R31/b)*(R35/c)*prod_{i!=30,31,35} R_i, e=p3*s*a*b*c",
               remaining_rows_sha256=transfer.digest_rows([r for r in live if r != ROW]),
               pins=dict(caps_sha256=src.CAPS,handoff_sha256=src.HANDOFF,
                         allocation_receipt_sha256=folds.PRIOR_SHA,
                         owner29_prefix_sha256=transfer.TRIPLE_SHA,owner29_tail_sha256=shift.TAIL29_SHA,
                         owner35_receipt_sha256=gate.OWNER35_SHA,order17_receipt_sha256=single.GATE_SHA,
                         singleton33_receipt_sha256=pair.SINGLETON_SHA,pair33_receipt_sha256=triple.PAIR_SHA,
                         triple33_receipt_sha256=mixed.TRIPLE_SHA,mixed_receipt_sha256=joint.PARENT_SHA,
                         capacity30_receipt_sha256=canon.CAPACITY_SHA,canonical_receipt_sha256=CANONICAL_SHA,
                         stock_hex_sha256=pins))
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
