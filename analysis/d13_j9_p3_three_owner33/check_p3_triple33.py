#!/usr/bin/env python3
"""Check reciprocal and normalized upper square masks for the two native R33 triples."""
import argparse
from itertools import combinations_with_replacement
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path

import check_multiprime_allocation as allocation
import check_owner35 as source
import check_p3_29triple as folds
import check_p3_floor_transfer as transfer
import check_p3_owner35_floor as shift
import check_p3_order17 as gate
import check_p3_singleton33 as single
import check_p3_pair33 as pair

PAIR_SHA = "9fcf560563638318bc209d1db0db3ae0d163de4870629528d660900fe62675c3"
SPARED = (3,14)
MASKS = {
    1886881:(1,3,5,8,9,12,14,16),
    2547841:(1,2,4,6,8,9,11,13,15,16),
}
PROJECTION = (384001159537,394881216481,386525365777)
MOD = pair.MOD
STEP = pair.STEP


def read_native_mask(s,E,native):
    N,A,H,g,sigma = native
    (scale,e0,n0),tables = gate.normalized_tables(E,native)
    sq = {z*z%17 for z in range(17)}
    if s == 1886881:
        alpha = g*n0*pow(e0,-1,17)%17
        beta = (13*H*E)%17
        source.check((scale,alpha,beta,sigma%17,(sigma+52*A)%17) == (289,9,0,9,0),
                     "wrong depth-two reciprocal trace coefficients")
        simple = tuple(u for u in range(1,17) if (9*u*u-81)%17 in sq)
        test = dict(scale=scale,alpha_mod17=alpha,beta_mod17=beta,E0_mod17=e0%17,N0_mod17=n0%17)
        source.check(tuple(tables[0][1]) == simple,"the normalized reciprocal table disagrees")
    else:
        alpha = g*n0*pow(e0,-1,289)%289
        beta = (13*H*E)%289
        upper = (sigma+52*A)%4913
        source.check((scale,alpha,beta,sigma%17,upper) == (17,153,221,9,289),
                     "wrong depth-one normalized upper coefficients")
        a,b = alpha//17,beta//17
        simple = tuple(u for u in range(1,17) if (u*u-(a-b*u*u)**2)%17 in sq)
        source.check([len(level[1]) for level in tables[:2]] == [16,272]
                     and tables[1][2][7][2] == 0 and tables[2][2][7][2] == 2890,
                     "genuine shallow upper control disagrees")
        test = dict(scale=scale,alpha_mod289=alpha,beta_mod289=beta,upper_mod4913=upper,
                    divided_a=a,divided_b=b,upper_at_product7=[0,2890])
    cube_projection = tuple(sorted({u%17 for u in tables[-1][1]}))
    source.check(simple == cube_projection == MASKS[s],"wrong projected trace mask")
    return test


def old_thresholds(singleton,previous,stock,lower):
    old = pair.inherited_prefixes(singleton,stock,lower)
    fold = previous["new_fold"]
    residue = int(fold["fold_hex"],16)
    source.check({int(k):v for k,v in previous["inherited_floors"].items()} == old
                 and gcd(residue,stock) == fold["stock_gcd"] == 1
                 and 0 <= residue < stock and source.hex_sha(residue) == fold["fold_hex_sha256"],
                 "wrong inherited paired owner-33 product")
    covered = dict(old)
    for r,start,end,count,*_ in fold["lanes"]:
        source.check(start == covered[r] == old[r] and end == start+count*STEP and count > 0,
                     "old paired prefix shifted or duplicated a residue lane")
        covered[r] = end
    source.check(covered == {int(k):v for k,v in previous["certified_floors"].items()},
                 "old paired threshold does not match the covered ranges")
    return covered


def raise_floors(old,bounds):
    source.check(all(a*b*c%MOD not in mask for mask in MASKS.values()
                     for a,b,c in combinations_with_replacement(SPARED,3)),
                 "the spared triple can pass a native mask")
    raised = {}
    for r,start in old.items():
        if r in SPARED:
            raised[r] = start
            continue
        bounds_r = [start]
        for s,U in bounds.items():
            mask = MASKS[s]
            bounds_r.append(allocation.cube_floor(U)+1)
            bounds_r.extend(isqrt(U//old[a])+1 for a in SPARED
                            if any(a*r*b%17 in mask for b in old if b not in SPARED))
            bounds_r.extend(U//(old[a]*old[b])+1
                            for a,b in combinations_with_replacement(SPARED,2)
                            if a*b*r%17 in mask)
        required = max(bounds_r)
        raised[r] = pair.lane_lo(required,r)
        source.check(raised[r]-STEP < required <= raised[r],"incorrect upward CRT rounding")
    for s,U in bounds.items():
        source.check(all(raised[a]*raised[b]*raised[c] > U
                         for a,b,c in combinations_with_replacement(raised,3)
                         if a*b*c%17 in MASKS[s]),
                     "allowed ordered triple still fits a signed cap")
    return raised


def replay_new(old,raised,stock):
    fold,other,lanes = 1,1,[]
    for r,start in old.items():
        end = raised[r]
        count,rem = divmod(end-start,STEP)
        source.check(rem == 0 and count >= 0 and start%MOD == end%MOD == r
                     and start%pair.ORDER == end%pair.ORDER == 1,
                     "new ranges are not adjacent stock lane prefixes")
        if count == 0:
            continue
        f,tiles,digest = folds.contiguous_fold(start,STEP,count,stock)
        g,classes = folds.transposed_fold(start,STEP,count,stock)
        source.check(f == g and sum(cell[1] for cell in classes) == count,
                     "independent lane traversal or cover disagrees")
        fold = fold*f%stock
        other = other*g%stock
        lanes.append([r,start,end,count,source.hex_sha(f),digest,tiles[-1]])
    total = sum(row[3] for row in lanes)
    source.check(fold == other and gcd(fold,stock) == 1 and total == 6506037,
                 "incomplete, inconsistent or nonunit triple stock fold")
    r,start,end,count,*_ = lanes[0]
    last = end-STEP
    short = fold*pow(last,-1,stock)%stock
    source.check(short != fold and gcd(short,stock) == 1
                 and not folds.covers(count,[(0,count-1)]),
                 "genuine omitted-address control failed")
    return dict(lanes=lanes,count=total,fold_hex=format(fold,"x"),fold_hex_sha256=source.hex_sha(fold),
                gcd=1,omitted=[r,last,source.hex_sha(short),1])


def projected_control(F,native,box,height_e,height_k,root,raised,stock):
    N = native[0]
    s = 1886881
    e = F*s*prod(PROJECTION)
    u = e//(F*s)
    _,lo,hi,first,last,step = box
    source.check(all(source.trial_prime(a) and a%pair.ORDER == 1
                     and a%17 in SPARED and raised[a%17] <= a for a in PROJECTION)
                 and len(set(a%17 for a in PROJECTION)) == 2
                 and lo <= first <= u <= last <= hi and (u-first)%step == 0
                 and height_e[0] <= e <= height_e[1] and height_k[0]*e <= N <= height_k[1]*e
                 and e%source.MODULUS == root and e%96 == 1
                 and source.local_read(F*s,u,19,*native)
                 and u%17 == 7 and u%17 not in MASKS[s]
                 and all(gcd(a,stock) == 1 for a in PROJECTION) and N%e != 0,
                 "genuine projected triple near miss changed")
    return dict(factors=PROJECTION,u=u,e=e,u_mod17=7,stock_gcds=[1,1,1],exact_quotient=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean-values",action="store_true")
    for key in ("caps","handoff","allocation_receipt","owner29_prefix","owner29_tail","owner35_receipt",
                "order17_receipt","singleton33_receipt","pair33_receipt"):
        parser.add_argument(key,type=Path)
    args = parser.parse_args()
    prior = loads(source.pin(args.allocation_receipt.read_bytes(),folds.PRIOR_SHA))
    tail29 = loads(source.pin(args.owner29_tail.read_bytes(),shift.TAIL29_SHA))
    gate17 = loads(source.pin(args.order17_receipt.read_bytes(),single.GATE_SHA))
    singleton = loads(source.pin(args.singleton33_receipt.read_bytes(),pair.SINGLETON_SHA))
    previous = loads(source.pin(args.pair33_receipt.read_bytes(),PAIR_SHA))
    handoff = loads(source.pin(args.handoff.read_bytes(),source.HANDOFF))
    caps = args.caps.read_bytes()
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = source.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    native = N,A,H,g,sigma
    F, stock = source.MARKS[2], R[33]
    source.check(source.hex_sha(stock) == single.STOCK33_SHA == previous["pins"]["owner33_stock_hex_sha256"]
                 and source.ORDERS[33] == pair.ORDER and gcd(stock,MOD) == 1,
                 "wrong reduced owner-33 stock")
    floors = {i:1+d*source.ceil_div(source.FLOOR-1,d) for i,d in source.ORDERS.items()}
    floors[29] = shift.inherit_owner29(args.owner29_prefix.read_bytes(),tail29,R[29],source.ORDERS[29])
    owner35 = gate.authenticate_owner35(args.owner35_receipt.read_bytes(),R[35],floors[29])
    floors[35] = owner35["new_owner_floor"]
    roots = {t:source.join(r,source.PHASE,t%32,32)[0] for t,r in source.ROOTS.items()}
    menu,_,_,base,_,_ = transfer.enumerate_rows(packets,native,P,height_e,height_k,roots,floors,floors[29])
    gone = {(tuple(row[0]),row[1],row[2]) for row in gate17["excluded_rows"]}
    gone |= {(tuple(x[0][0]),x[0][1],x[0][2])
             for part in singleton["native_lanes"].values() for x in part["rows"]}
    gone |= {(tuple(x[0][0]),x[0][1],x[0][2]) for x in previous["rows"]}
    live = [row for row in base if row not in gone]
    source.check(menu == prior["smallest_cap_menu"] and all(P%s == 0 for s in menu)
                 and {str(t):p for t,p in roots.items()} == prior["signed_product_roots"]
                 and height_e == (source.ceil_div(N,height_k[1]),N//height_k[0])
                 and len(live) == previous["row_transition"][1] == 336
                 and transfer.digest_rows(live) == previous["remaining_rows_sha256"],
                 "wrong exact predecessor or signed cuts")
    rows = [row for row in live if row[0] == (33,33,33)]
    source.check(rows == [((33,33,33),1,1886881),((33,33,33),1,2547841)],
                 "unexpected remaining all-owner-33 scope")
    boxes = {row[2]:shift.signed_box(row,N,F,height_e,height_k,roots) for row in rows}
    bounds = {s:box[4] for s,box in boxes.items()}
    coeffs = {s:read_native_mask(s,F*s,native) for s in boxes}
    old = old_thresholds(singleton,previous,stock,floors[33])
    raised = raise_floors(old,bounds)
    control = projected_control(F,native,boxes[1886881],height_e,height_k,roots[1],raised,stock)
    if args.lean_values:
        print("-- Generated by check_p3_triple33.py --lean-values.")
        print("import TripleMask\n\nnamespace NativeTripleData\n")
        print("def floors : Array Nat := #["+", ".join(map(str,[0,*raised.values()]))+"]")
        print(f"def capReciprocal : Nat := {bounds[1886881]}")
        print(f"def capMarked : Nat := {bounds[2547841]}")
        print("\nend NativeTripleData")
        return
    new = replay_new(old,raised,stock)
    remaining = [row for row in live if row not in rows]
    out = dict(scope="original fixed-U j=9 high-s p3-only all-owner-33 triples",
               F=F,rows=rows,row_transition=[len(live),len(remaining)],
               boxes=boxes,box_columns=["E","physical_lo","physical_hi","signed_first","signed_last","step"],
               quotient_identity="k=f28*q*p2*(P/s)*(R33/u)*prod_i_ne_33 R_i, e=p3*s*u, u=a*b*c|R33",
               inherited_floors=old,certified_floors=raised,spared_residues=SPARED,
               masks=MASKS,coefficients=coeffs,projected_control=control,new_fold=new,
               lane_columns=["residue","start","exclusive_end","count","fold_hex_sha256",
                             "tiles_sha256","last_tile"],
               remaining_rows_sha256=transfer.digest_rows(remaining),
               pins=dict(caps_sha256=source.CAPS,handoff_sha256=source.HANDOFF,
                         allocation_receipt_sha256=folds.PRIOR_SHA,
                         owner29_prefix_sha256=transfer.TRIPLE_SHA,owner29_tail_sha256=shift.TAIL29_SHA,
                         owner35_receipt_sha256=gate.OWNER35_SHA,order17_receipt_sha256=single.GATE_SHA,
                         singleton33_receipt_sha256=pair.SINGLETON_SHA,pair33_receipt_sha256=PAIR_SHA,
                         owner33_stock_hex_sha256=single.STOCK33_SHA))
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
