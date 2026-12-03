#!/usr/bin/env python3
"""Close one owner-30 sibling with projected phase and exact pair capacities."""
import argparse
from hashlib import sha256
from itertools import product
from json import dumps
from math import gcd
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

JOINT_SHA = "5da7b4757b2f41e86a89b59645ff5f7eb25f8cb3bda9b01271ec1de4356df3a7"
STOCK30 = "3dbb2024a03a3b6a9c964c844e06471a74bd83e25432e28ca212c59d7dfcc552"
ROW = ((30,33,33),1,2547841)
EMPTY_PAIR = (370638773569,370638773569)
LIVE_PAIR = (370638773569,371141661313)


def inherited_live(packets,native,P,height_e,height_k,roots,floors,prior,one,two,three,previous):
    menu,_,_,baseline,_,_ = transfer.enumerate_rows(
        packets,native,P,height_e,height_k,roots,floors,floors[29])
    gone = {(tuple(x[0]),x[1],x[2]) for x in prior["excluded_rows"]+three["rows"]}
    gone |= {(tuple(x[0][0]),x[0][1],x[0][2])
             for lane in one["native_lanes"].values() for x in lane["rows"]}
    gone |= {(tuple(x[0][0]),x[0][1],x[0][2]) for x in two["rows"]+previous["entries"]}
    live = [row for row in baseline if row not in gone]
    src.check(len(live) == previous["row_transition"][1] == 328
              and transfer.digest_rows(live) == previous["remaining_rows_sha256"]
              and ROW in live and all(P%s == 0 for s in menu),"wrong original live inventory")
    return live


def make_lanes(by17,mask,U,L,phase_class):
    r0,phase_step = phase_class
    lanes = []
    for r in range(1,17):
        weight,s,t = min((by17[s]*by17[t],s,t) for s,t in product(by17,repeat=2)
                         if r*s*t%17 in mask)
        cap = U//weight
        a,d = src.join(r0,phase_step,r,17)
        first,count = folds.clipped_progression(a,d,L,cap)
        src.check(first%d == a and first%17 == r and first-d < L <= first
                  and weight*cap <= U < weight*(cap+1) and d == phase_step*17
                  and ((count == 0 and first > cap) or
                       (count > 0 and first+d*(count-1) <= cap < first+d*count)),
                  "wrong residue-specific capacity or endpoint")
        lanes.append([r,weight,s,t,cap,first,d,count])
    return lanes


def exact_fold(lanes,phase_class,L,stock):
    by = {r:(cap,count) for r,_,_,_,cap,_,_,count in lanes}
    fold,records = 1,[]
    for r,_,_,_,_,first,step,count in lanes:
        if count:
            residue,tiles,tile_digest = folds.contiguous_fold(first,step,count,stock)
            fold = fold*residue%stock
            records.append([r,src.hex_sha(residue),tile_digest,tiles[-1]])
    r0,d = phase_class
    ceiling = max(cap for cap,_ in by.values())
    first,count = folds.clipped_progression(r0,d,L,ceiling)
    alt = 1
    seen = dict.fromkeys(by,0)
    raw = sha256()
    for x in range(first,first+d*count,d):
        r = x%17
        if r and x <= by[r][0]:
            seen[r] += 1
            alt = alt*x%stock
            raw.update(f"{x}\n".encode("ascii"))
    src.check(alt == fold and gcd(fold,stock) == 1
              and seen == {r:n for r,(_,n) in by.items()}
              and count == 2671642 and sum(seen.values()) == 1571555,
              "incomplete or nonunit owner-30 stock product")
    r,_,_,_,_,a,q,n = next(row for row in lanes if row[-1])
    last = a+(n-1)*q
    shortened = fold*pow(last,-1,stock)%stock
    src.check(shortened != fold and gcd(shortened,stock) == 1
              and not folds.covers(n,[(0,n-1)]),"omitted last address control changed")
    return dict(unmasked_count=count,count=sum(seen.values()),lanes=records,fold_hex=format(fold,"x"),
                fold_hex_sha256=src.hex_sha(fold),address_sha256=raw.hexdigest(),gcd=1,
                omitted=[r,last,src.hex_sha(shortened),1])


def prefix_control(prefix,expect,E,native,R,box,theta,floor30,by17,phase_class,lanes,mask,
                   height_e,height_k):
    b,c = prefix
    y = b*c
    N = native[0]
    _,lo,hi,_,last,_ = box
    base,step = src.join(1,src.ORDERS[30],
                       theta*pow(E*y,-1,src.MODULUS)%src.MODULUS,src.MODULUS)
    left,right = max(floor30,src.ceil_div(lo,y)),hi//y
    first = joint.first(left,base,step)
    weak = joint.first(left,*phase_class)
    src.check(all(src.trial_prime(x) and x%src.ORDERS[33] == 1
                  and x >= by17[x%17] for x in prefix)
              and left <= weak <= right and right-left < step
              and (first <= right) == expect,
              "native fixed-prefix control changed")
    out = dict(prefix=prefix,window=[left,right],first_signed=first,signed_step=step,
               weak_first=weak,exists=expect)
    if expect:
        u,e = first*y,E*first*y
        lane = lanes[first%17-1]
        src.check(first == 313621409089 and src.trial_prime(first)
                  and first%src.ORDERS[30] == 1 and 0 <= (first-lane[5])//lane[6] < lane[7]
                  and (first-lane[5])%lane[6] == 0
                  and lo <= u <= last <= hi and u%17 in mask
                  and e%src.MODULUS == theta and e%96 == ROW[1]
                  and height_e[0] <= e <= height_e[1]
                  and height_k[0]*e <= N <= height_k[1]*e
                  and src.local_read(E,u,19,*native)
                  and gcd(first,R[30]) == gcd(b,R[33]) == gcd(c,R[33]) == 1
                  and N%e != 0,
                  "unique signed lift did not match its actual stock and quotient control")
        out.update(u=u,e=e,stock_gcds=[1,1,1],exact_quotient=False)
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean-values",action="store_true")
    for key in ("caps","handoff","allocation_receipt","owner29_prefix","owner29_tail","owner35_receipt",
                "order17_receipt","singleton33_receipt","pair33_receipt","triple33_receipt",
                "mixed_receipt","joint23_receipt"):
        parser.add_argument(key,type=Path)
    args = parser.parse_args()
    ap = mixed.load_pin(args.allocation_receipt,folds.PRIOR_SHA)
    tail29 = mixed.load_pin(args.owner29_tail,shift.TAIL29_SHA)
    g17 = mixed.load_pin(args.order17_receipt,single.GATE_SHA)
    one = mixed.load_pin(args.singleton33_receipt,pair.SINGLETON_SHA)
    two = mixed.load_pin(args.pair33_receipt,triple.PAIR_SHA)
    three = mixed.load_pin(args.triple33_receipt,mixed.TRIPLE_SHA)
    previous = mixed.load_pin(args.mixed_receipt,joint.PARENT_SHA)
    jo = mixed.load_pin(args.joint23_receipt,JOINT_SHA)
    handoff = mixed.load_pin(args.handoff,src.HANDOFF)
    caps = args.caps.read_bytes()
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = src.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    stock = R[30]
    F,native = src.MARKS[2],(N,A,H,g,sigma)
    src.check(src.hex_sha(stock) == STOCK30 == ap["source_pins"]["reduced_stock_hex_sha256"]["30"]
              and src.hex_sha(R[33]) == single.STOCK33_SHA
              and jo["row_transition"] == [328,328]
              and jo["prior_live_sha256"] == previous["remaining_rows_sha256"]
              and src.ORDERS[30] == 2736 and src.ORDERS[33] == 8208,
              "wrong authentic stock, original orders, or joint predecessor")
    floors = {i:1+d*src.ceil_div(src.FLOOR-1,d) for i,d in src.ORDERS.items()}
    floors[29] = shift.inherit_owner29(args.owner29_prefix.read_bytes(),tail29,R[29],src.ORDERS[29])
    owner35 = gate.authenticate_owner35(args.owner35_receipt.read_bytes(),R[35],floors[29])
    floors[35] = owner35["new_owner_floor"]
    _,by17 = mixed.latest_bounds(one,two,three,R[33],floors[33])
    roots = {t:src.join(r,src.PHASE,t%32,32)[0] for t,r in src.ROOTS.items()}
    live = inherited_live(packets,native,P,height_e,height_k,roots,floors,g17,one,two,three,previous)
    E,lo,hi,first,last,step = box = shift.signed_box(ROW,N,F,height_e,height_k,roots)
    s = ROW[2]
    coeffs = triple.read_native_mask(s,E,native)
    mask = triple.MASKS[s]
    d = gcd(src.MODULUS,src.ORDERS[33])
    phase_class = src.join(1,src.ORDERS[30],first%d,d)
    src.check((d,first%d,phase_class) == (432,1,(1,8208)) and E == F*s
              and P%s == 0 and s > src.LOW_S
              and coeffs == three["coefficients"][str(s)]
              and height_e == (src.ceil_div(N,height_k[1]),N//height_k[0])
              and {str(t):v for t,v in roots.items()} == ap["signed_product_roots"],
              "wrong exact signed phase reduction or original heights")
    lanes = make_lanes(by17,mask,last,floors[30],phase_class)
    src.check([r for r,_,_,_,_,_,_,n in lanes if not n] == [3,6,7,10,11,14],
              "wrong fully exhausted residue lanes")
    empty = prefix_control(EMPTY_PAIR,False,E,native,R,box,roots[1],floors[30],by17,
                           phase_class,lanes,mask,height_e,height_k)
    positive = prefix_control(LIVE_PAIR,True,E,native,R,box,roots[1],floors[30],by17,
                              phase_class,lanes,mask,height_e,height_k)
    if args.lean_values:
        print("-- Generated by check_p3_capacity30.py --lean-values.")
        print("import StockCapacity\nimport TripleMask\n\nnamespace NativeCapacityData\n")
        print("def floor33 : Array Nat := #["+", ".join(map(str,[0,*by17.values()]))+"]")
        print("def pairFloor : Array Nat := #["+", ".join(map(str,[0,*[r[1] for r in lanes]]))+"]")
        print(f"def cap : Nat := {last}")
        print("\nend NativeCapacityData")
        return
    folded = exact_fold(lanes,phase_class,floors[30],stock)
    out = dict(scope="original fixed-U j=9 high-s p3-only owner multiset (30,33,33)",
               row=ROW,row_transition=[328,327],F=F,physical_and_signed=box,
               columns=["E","physical_lo","physical_hi","signed_first","signed_last","step"],
               full_phase_root=roots[1],phase_projection=[d,first%d,*phase_class],
               masks=mask,normalized=coeffs,lanes=lanes,
               lane_columns=["owner30_residue","pair_minimum","argmin_B","argmin_C","cap","first","step","count"],
               empty_prefix=empty,projected_prefix=positive,stock_fold=folded,
               remaining_rows_sha256=transfer.digest_rows([r for r in live if r != ROW]),
               quotient_identity="k=f28*q*p2*(P/s)*(R30/a)*(R33/(b*c))*prod_{i!=30,33} R_i, e=p3*s*a*b*c",
               pins=dict(caps_sha256=src.CAPS,handoff_sha256=src.HANDOFF,
                         allocation_receipt_sha256=folds.PRIOR_SHA,
                         owner29_prefix_sha256=transfer.TRIPLE_SHA,owner29_tail_sha256=shift.TAIL29_SHA,
                         owner35_receipt_sha256=gate.OWNER35_SHA,order17_receipt_sha256=single.GATE_SHA,
                         singleton33_receipt_sha256=pair.SINGLETON_SHA,pair33_receipt_sha256=triple.PAIR_SHA,
                         triple33_receipt_sha256=mixed.TRIPLE_SHA,mixed_receipt_sha256=joint.PARENT_SHA,
                         joint23_receipt_sha256=JOINT_SHA,owner30_stock_hex_sha256=STOCK30))
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
