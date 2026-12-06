#!/usr/bin/env python3
"""Check the native owner-35 floor and transfer it to the p3-only triple rows."""
import argparse
from collections import Counter
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path

import check_multiprime_allocation as allocation
import check_owner35 as source
import check_p3_29triple as folds
import check_p3_floor_transfer as transfer

TAIL29_SHA = "32a6690e71ef1b8be829e6f71eaf2e27c8b7cf7a7ec6cbc7e8d47042c5ff78d6"
STOCK35_SHA = "a1647be61999f59459fb59312117206756cfdb7c6c4866636dadc1533ce80abe"
OWNER = 35
NEED_29 = ((29,29,35),1,1886881)
NEED_MULTIPLICITY = ((29,35,35),1,1886881)
OPEN_CONTROL = ((29,30,35),1,1886881)


def degree_floor(n, m):
    if m == 3:
        return allocation.cube_floor(n)
    if m == 2:
        return isqrt(n)
    source.check(m == 1,"unsupported owner multiplicity")
    return n


def inherit_owner29(prefix_raw, tail29, stock, order):
    lower, _, _ = transfer.floor_from_unit_receipt(prefix_raw,stock,order)
    first,last,step,count = tail29["tail_addresses"]
    prefix = int(loads(prefix_raw)["fold_hex"],16)
    tail = int(tail29["tail_hex"],16)
    combined = int(tail29["combined_hex"],16)
    source.check(tail29["source_pins"]["owner29_prefix_receipt_sha256"] == transfer.TRIPLE_SHA
                 and tail29["source_pins"]["owner29_stock_hex_sha256"] == source.hex_sha(stock)
                 and first == lower == tail29["owner29_floor_before"]
                 and step == order and count > 0 and last == first+step*(count-1)
                 and tail29["owner29_floor_after"] == last+step
                 and 0 <= tail < stock and gcd(tail,stock) == tail29["tail_gcd"] == 1
                 and prefix*tail%stock == combined
                 and gcd(combined,stock) == tail29["combined_gcd"] == 1,
                 "inconsistent authenticated owner-29 floor")
    return last+step


def signed_box(row, N, F, height_e, height_k, roots):
    owners,tag,s = row
    E = F*s
    elo,ehi = height_e
    klo,khi = height_k
    lo = max(source.ceil_div(elo,E),source.ceil_div(N,E*khi))
    hi = min(ehi//E,N//(E*klo))
    modulus = gcd(*(source.ORDERS[i] for i in owners))
    residue,step = source.join(roots[tag]*pow(E,-1,source.MODULUS)%source.MODULUS,
                               source.MODULUS,1,modulus)
    first = lo+(residue-lo)%step
    last = hi-(hi-residue)%step
    source.check(first-step < lo <= first <= last <= hi < last+step,
                 "wrong true signed product clip")
    for u in (first,last):
        e = E*u
        source.check(elo <= e <= ehi and klo*e <= N <= khi*e
                     and e%source.MODULUS == roots[tag] and e%96 == tag and u%modulus == 1,
                     "signed endpoint outside the original constraints")
    return E,lo,hi,first,last,step


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for path_name in ("caps","handoff","allocation_receipt","owner29_prefix","owner29_tail"):
        parser.add_argument(path_name,type=Path)
    args = parser.parse_args()
    prior = loads(source.pin(args.allocation_receipt.read_bytes(),folds.PRIOR_SHA))
    tail29 = loads(source.pin(args.owner29_tail.read_bytes(),TAIL29_SHA))
    handoff = loads(source.pin(args.handoff.read_bytes(),source.HANDOFF))
    caps = args.caps.read_bytes()
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = source.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    native = N,A,H,g,sigma
    roots = {t:source.join(r,source.PHASE,t%32,32)[0] for t,r in source.ROOTS.items()}
    source.check(g%source.PHASE == (52*A)%source.PHASE == 0
                 and all((sigma-(13*H*r)**2)%source.PHASE == 3**18
                         and gcd(13*H*r,3) == 1 for r in roots.values())
                 and height_e == (source.ceil_div(N,height_k[1]),N//height_k[0]),
                 "original phases or reciprocal height cuts changed")
    F,stock,order = source.MARKS[2],R[OWNER],source.ORDERS[OWNER]
    source.check(order == 46512 and stock.bit_length() == 21879
                 and source.hex_sha(stock) == STOCK35_SHA,
                 "wrong owner-35 stock or order")
    base = {i:1+r*source.ceil_div(source.FLOOR-1,r) for i,r in source.ORDERS.items()}
    floor29 = inherit_owner29(args.owner29_prefix.read_bytes(),tail29,R[29],source.ORDERS[29])
    menu,initial,_,before,_,_ = transfer.enumerate_rows(
        packets,native,P,height_e,height_k,roots,base,floor29)
    source.check(menu == prior["smallest_cap_menu"]
                 and transfer.digest_rows(initial) == prior["smallest_cap_branch"]["branch_fingerprint_sha256"]
                 and transfer.digest_rows(before) == tail29["remaining_rows_sha256"]
                 and len(before) == tail29["row_transition"][1] == 430,
                 "wrong original inventory or pinned predecessor")
    baseline = dict(base)
    baseline[29] = floor29
    boxes = {row:signed_box(row,N,F,height_e,height_k,roots)
             for row in before if OWNER in row[0]}
    pure_rows = [(row,box[4]) for row,box in boxes.items() if row[0] == (OWNER,)*3]
    source.check([row[1:] for row,_ in pure_rows] == [(1,1886881),(1,2547841),(1,3168481)],
                 "unexpected all-owner-35 rows")
    largest_u = max(last for _,last in pure_rows)
    upper = degree_floor(largest_u,3)
    first,count = folds.clipped_progression(1,order,baseline[OWNER],upper)
    last = first+order*(count-1)
    raised = last+order
    source.check(first == baseline[OWNER] and count == 1995413
                 and last <= upper < raised and upper**3 <= largest_u < (upper+1)**3,
                 "incorrect inclusive owner-35 minimum range")
    residue,tiles,tile_sha = folds.contiguous_fold(first,order,count,stock)
    two,classes = folds.transposed_fold(first,order,count,stock)
    source.check(residue == two and gcd(residue,stock) == 1,
                 "owner-35 folds disagree or are nonunit")
    omitted = residue*pow(last,-1,stock)%stock
    source.check(omitted != residue and gcd(omitted,stock) == 1
                 and not folds.covers(count,[(0,count-1)])
                 and not folds.covers(count,tiles[:-1]),
                 "genuine last-address omission was not detected")

    excluded,remaining,controls = [],[],{}
    counts = Counter()
    for row in before:
        owners,tag,s = row
        if row not in boxes:
            remaining.append(row)
            continue
        E,lo,hi,first_u,last_u,step = boxes[row]
        m = owners.count(OWNER)
        others = prod(baseline[i] for i in owners if i != OWNER)
        old_bound = baseline[OWNER]**m*others
        limit = last_u//others
        cap = degree_floor(limit,m)
        improved_bound = raised**m*others
        source.check(cap**m <= limit < (cap+1)**m
                     and (raised > cap) == (improved_bound > last_u),
                     "owner-local minimum and global product comparisons disagree")
        lo_after = max(first_u,improved_bound)
        first_after = lo_after+(first_u-lo_after)%step
        e_after = E*first_after
        survives = (height_e[0] <= e_after <= height_e[1]
                    and height_k[0]*e_after <= N <= height_k[1]*e_after)
        source.check(survives == (raised <= cap) and old_bound <= last_u,
                     "physical checks disagree with signed minimum test")
        if survives:
            remaining.append(row)
        else:
            excluded.append([*row,m,lo,hi,last_u,cap,improved_bound])
            counts[m] += 1
        if row in (NEED_29,NEED_MULTIPLICITY,OPEN_CONTROL):
            no29 = prod(raised if i == OWNER else base[i] for i in owners)
            one_less = raised**(m-1)*baseline[OWNER]*others
            controls[row] = [last_u,no29,one_less,improved_bound,survives]

    shifted = dict(base)
    shifted[OWNER] = raised
    alternate = transfer.enumerate_rows(packets,native,P,height_e,height_k,roots,shifted,floor29)[3]
    source.check(remaining == alternate and len(remaining) == 366
                 and dict(counts) == {1:39,2:22,3:3},
                 "signed projection reenumeration or multiplicity count changed")
    L,no29,_,B,survives = controls[NEED_29]
    source.check(no29 <= L < B and not survives,"old owner-29 floor countercontrol changed")
    L,_,one_less,B,survives = controls[NEED_MULTIPLICITY]
    source.check(one_less <= L < B and not survives and controls[OPEN_CONTROL][-1],
                 "multiplicity or still-open native control changed")
    out = dict(
        scope="original fixed-U j=9 high-s p3-only unmarked triple inventory",
        owner=OWNER, F=F, new_owner_floor=raised, old_owner_floor=first,
        inherited_owner29_floor=floor29, row_transition=[len(before),len(remaining)],
        excluded_count=len(excluded), excluded_counts_by_owner35_multiplicity=counts,
        all_owner35_upper_controls=pure_rows, maximum_all_owner35_product=largest_u,
        minimum_factor_upper=upper, progression=[first,last,order,count],
        fold_hex=format(residue,"x"), fold_hex_sha256=source.hex_sha(residue), stock_gcd=1,
        batch_count=len(tiles), last_batch=tiles[-1], batch_sha256=tile_sha,
        transposed_classes=classes, omission=[last,source.hex_sha(omitted),1],
        excluded_columns=["owners","tag","s","owner35_multiplicity","physical_lo",
                          "physical_hi","signed_last","owner35_minimum_upper","new_product_lower"],
        excluded=excluded, remaining_rows_sha256=transfer.digest_rows(remaining),
        control_columns=["last_signed","without_raised_29","one_fewer_raised_35",
                         "raised_bound","survives"],
        controls=[[row,controls[row]] for row in (NEED_29,NEED_MULTIPLICITY,OPEN_CONTROL)],
        quotient_identity="k=f28*q*p2*(P/s)*prod_i(R_i/u_i), where u_i|R_i, e=p3*s*prod_i u_i",
        pins=dict(caps_sha256=source.CAPS,handoff_sha256=source.HANDOFF,
                  allocation_receipt_sha256=folds.PRIOR_SHA,owner29_prefix_sha256=transfer.TRIPLE_SHA,
                  owner29_tail_sha256=TAIL29_SHA,owner35_stock_hex_sha256=STOCK35_SHA),
    )
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
