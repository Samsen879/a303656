#!/usr/bin/env python3
"""Exact same-factor joint mod-17/mod-23 floors on one owner-30 sibling."""
import argparse
from itertools import product
from json import dumps
from math import gcd, lcm, prod
from pathlib import Path

import check_multiprime_allocation as allocation
import check_owner35 as src
import check_p3_floor_transfer as transfer
import check_p3_owner35_floor as shift
import check_p3_singleton33 as single
import check_p3_pair33 as pair
import check_p3_triple33 as triple
import check_p3_mixed_floor as mixed

PARENT_SHA = "55ca2b2178dc76a2f815bd56586b851aa70ae88d3161fd290f3f3b16657866ad"
OWNERS, TAG, S = (29,30,33), 1, 2547841
Q1,Q2 = 17,23
JOINT = Q1*Q2
PROJECTIONS = (
    (389539265617,299628041329,372400850593),  # passes 17, fails 23
    (389539265617,301962380113,371059351489),  # passes both
)


def first(lo,r,step):
    return lo+(r-lo)%step


def local23(E,native):
    N,A,H,g,sigma = native
    src.check(gcd(E,23) == 1,"mod-23 denominator is not a unit")
    a,b,c,d = g*N*pow(E,-1,23)%23, (13*H*E)%23, sigma%23, (52*A)%23
    squares = {x*x%23 for x in range(23)}
    out = []
    for u in range(1,23):
        lo = (c*u*u-(a-b*u*u)**2)%23
        hi = (lo+d*u*u)%23
        good = lo in squares and hi in squares
        src.check(good == src.local_read(E,u,23,*native),
                  "cleared and inverse-based mod-23 square reads disagree")
        if good:
            out.append(u)
    src.check(out == [1,8,10,11,12,13,15,22],"actual mod-23 mask changed")
    return out,[a,b,c,d]


def lift_table(owner,floor,upper,by17):
    d = src.ORDERS[owner]
    states = {}
    for r in range(1,JOINT):
        if gcd(r,JOINT) != 1:
            continue
        j = src.join(1,d,r,JOINT)
        if j is None:
            continue
        start,period = j
        lo = floor if by17 is None else by17[r%17]
        x = first(lo,start,period)
        src.check(period == lcm(d,JOINT) and x%d == 1 and x%JOINT == r
                  and x-period < lo <= x,"wrong individual joint lift")
        if x <= upper:
            states[r] = x

    # Independent owner-order traversal through one complete joint period.
    def course(lo,step,count):
        return [lo+j*step for j in range(count)]
    if by17 is None:
        alternative = course(floor,d,JOINT//gcd(d,JOINT))
    else:
        alternative = [x for r,lo in by17.items()
                       for x in course(lo,lcm(d,17),23) if x%17 == r]
    observed = {x%JOINT:x for x in alternative if gcd(x,JOINT) == 1 and x <= upper}
    src.check(observed == states,"complete owner-order walk disagrees with CRT")
    return states


def keep_min(store,r,entry):
    if r not in store or entry < store[r]:
        store[r] = entry


def labeled_minima(tables,m17,m23):
    # Min-product convolution retains the actual factor for each joint residue.
    states = {1:(1,(),())}
    for table in tables:
        step = {}
        for (r,(w,xs,rs)),(q,x) in product(states.items(),table.items()):
            keep_min(step,r*q%JOINT,(w*x,(*xs,x),(*rs,q)))
        states = step

    # Independent exhaustive finite residue table, 22*352*44 tuples.
    exhaustive = {}
    for ar,a in tables[0].items():
        for br,b in tables[1].items():
            r,w = ar*br%JOINT,a*b
            for cr,c in tables[2].items():
                q = r*cr%JOINT
                z = w*c
                if q not in exhaustive or z <= exhaustive[q][0]:
                    keep_min(exhaustive,q,(z,(a,b,c),(ar,br,cr)))
    src.check(states == exhaustive,"independent joint minima differ")

    predicates = {
        "17": lambda r:r%17 in m17,
        "23": lambda r:r%23 in m23,
        "joint": lambda r:r%17 in m17 and r%23 in m23,
    }
    return {name:min((*entry,r%17,r%23) for r,entry in states.items() if check(r))
            for name,check in predicates.items()}


def split_control(lower):
    d = src.ORDERS[30]
    a,b = lower+d,lower+2*d
    r,s = a%17,b%23
    k,j = src.join(r,17,s,23)
    z,period = src.join(1,d,k,j)
    lifted = first(lower,z,period)
    src.check((r,s) == (3,22) and lifted == 296729438113 and period == 1069776
              and b < lifted and all(x%17 != r or x%23 != s for x in (lower,a,b)),
              "separate versus joint lift countercontrol changed")
    return dict(window=[lower,b],marginal_addresses=[a,b],residues=[r,s],
                first_joint=lifted,period=period)


def conditional_controls(F,native,R,roots,height_e,height_k,box,floors,old33,m17,m23):
    N = native[0]
    E,lo,hi,first_u,last,period = box
    result = []
    for passes,(a,b,c) in enumerate(PROJECTIONS):
        u = a*b*c
        e = E*u
        # Fix a and c. The owner-30 factor must lie in this exact signed progression.
        residue,step = src.join(1,src.ORDERS[30],
                               roots[TAG]*pow(E*a*c,-1,src.MODULUS)%src.MODULUS,src.MODULUS)
        low30 = max(floors[30],src.ceil_div(lo,a*c))
        high30 = hi//(a*c)
        start = first(low30,residue,step)
        src.check(start == b and start-step < low30 <= b <= high30 < start+step
                  and high30-low30 < step
                  and a >= floors[29] and c >= old33[c%17]
                  and all(src.trial_prime(x) and x%src.ORDERS[i] == 1
                          for i,x in zip(OWNERS,(a,b,c)))
                  and E == F*S and lo <= first_u <= u <= last <= hi
                  and (u-first_u)%period == 0 and e%src.MODULUS == roots[TAG] and e%96 == TAG
                  and height_e[0] <= e <= height_e[1]
                  and height_k[0]*e <= N <= height_k[1]*e
                  and u%17 in m17 and (u%23 in m23) == bool(passes)
                  and src.local_read(E,u,19,*native) and N%e != 0,
                  "genuine conditional signed projection changed")
        gs = [gcd(x,R[i]) for i,x in zip(OWNERS,(a,b,c))]
        src.check(gs == [1,1,1],"projection unexpectedly belongs to the source stock")
        result.append(dict(factors=[a,b,c],product=u,e=e,residues=[u%17,u%23],
                           owner30_window=[low30,high30],owner30_first=start,owner30_period=step,
                           passes_joint=bool(passes),stock_gcds=gs,exact_quotient=False))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("caps","handoff","owner29_prefix","owner29_tail","singleton33_receipt",
                "pair33_receipt","triple33_receipt","mixed_receipt"):
        parser.add_argument(key,type=Path)
    args = parser.parse_args()
    ancestor = mixed.load_pin(args.mixed_receipt,PARENT_SHA)
    tail29 = mixed.load_pin(args.owner29_tail,shift.TAIL29_SHA)
    one = mixed.load_pin(args.singleton33_receipt,pair.SINGLETON_SHA)
    two = mixed.load_pin(args.pair33_receipt,triple.PAIR_SHA)
    three = mixed.load_pin(args.triple33_receipt,mixed.TRIPLE_SHA)
    handoff = mixed.load_pin(args.handoff,src.HANDOFF)
    caps = args.caps.read_bytes()
    _,N,A,H,g,sigma,_,P,R,height_e,height_k = src.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    native = N,A,H,g,sigma
    F = src.MARKS[2]
    row = (OWNERS,TAG,S)
    src.check(ancestor["unforced_neighbor"][0] == [list(OWNERS),TAG,S]
              and ancestor["row_transition"][1] == 328
              and ancestor["pins"]["triple33_receipt_sha256"] == mixed.TRIPLE_SHA
              and src.hex_sha(R[33]) == single.STOCK33_SHA
              and P%S == 0 and S > src.LOW_S and src.ORDERS[30] == 2736
              and gcd(src.ORDERS[30],JOINT) == 1,
              "wrong signed sibling, owner domain, or stock")
    floors = {i:1+d*src.ceil_div(src.FLOOR-1,d) for i,d in src.ORDERS.items() if i in OWNERS}
    floors[29] = shift.inherit_owner29(args.owner29_prefix.read_bytes(),tail29,R[29],src.ORDERS[29])
    _,by17 = mixed.latest_bounds(one,two,three,R[33],floors[33])
    src.check(by17 == {int(r):v for r,v in ancestor["latest33_floors"].items()},
              "wrong inherited residue-specific floor")
    roots = {tag:src.join(r,src.PHASE,tag%32,32)[0] for tag,r in src.ROOTS.items()}
    box = shift.signed_box(row,N,F,height_e,height_k,roots)
    E,lo,hi,first_signed,last,sign_step = box
    coeff17 = triple.read_native_mask(S,E,native)
    m17 = triple.MASKS[S]
    src.check(last == ancestor["unforced_neighbor"][1] and E == F*S
              and coeff17 == ancestor["normalized_coefficients"],
              "wrong signed physical intersection or original mod-17 lift")
    m23,coeff23 = local23(E,native)
    unconditional = {29:floors[29],30:floors[30],33:min(by17.values())}
    cap = {i:last//prod(unconditional[j] for j in OWNERS if j != i) for i in OWNERS}
    tabs = [lift_table(i,floors[i],cap[i],by17 if i == 33 else None) for i in OWNERS]
    src.check([len(x) for x in tabs] == [22,352,44],"joint lifted domain shrank unexpectedly")
    minima = labeled_minima(tabs,m17,m23)
    w = minima["joint"][0]
    src.check(max(minima["17"][0],minima["23"][0]) < w < lo <= first_signed <= last,
              "strict joint minimum and its limited height effect changed")
    split = split_control(floors[30])
    projections = conditional_controls(F,native,R,roots,height_e,height_k,box,floors,by17,m17,m23)

    out = dict(scope="one original p3-only j=9 high-s owner-30 sibling",
               row=row,row_transition=[328,328],moduli=[Q1,Q2,JOINT],
               box=box,box_columns=["E","physical_lo","physical_hi","signed_first","signed_last","step"],
               individual_upper_caps=cap,domain_sizes=[len(x) for x in tabs],
               masks={"17":m17,"23":m23},normalized_17=coeff17,mod23_coefficients=coeff23,
               minima=minima,minimum_columns=["value","factors","joint_residues","mod17","mod23"],
               split_control=split,signed_projections=projections,
               quotient_identity="k=f28*q*p2*(P/s)*prod_i(R_i/u_i), e=p3*s*prod_i u_i, u_i|R_i",
               prior_live_sha256=ancestor["remaining_rows_sha256"],
               pins=dict(caps_sha256=src.CAPS,handoff_sha256=src.HANDOFF,
                         mixed_receipt_sha256=PARENT_SHA,owner29_prefix_sha256=transfer.TRIPLE_SHA,
                         owner29_tail_sha256=shift.TAIL29_SHA,
                         singleton33_receipt_sha256=pair.SINGLETON_SHA,pair33_receipt_sha256=triple.PAIR_SHA,
                         triple33_receipt_sha256=mixed.TRIPLE_SHA,owner33_stock_hex_sha256=single.STOCK33_SHA))
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
