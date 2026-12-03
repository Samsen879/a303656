#!/usr/bin/env python3
"""Transfer the pinned owner-29 unit product to the original p3-only triples."""
import argparse
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations_with_replacement
from json import dumps, loads
from math import gcd, prod
from pathlib import Path

import check_multiprime_allocation as allocation
import check_owner35 as source
import check_p3_29triple as initial

TRIPLE_SHA = "8e97a2c3ffc389348a840aca0312e4205c7c8cc4a41eb3d80e0fb36a8dc4da6f"
OLD_KEY = ((29,29,29), 17, 1893137)
MULTIPLICITY_KEY = ((29,29,31), 17, 2523089)
REMAINING_KEY = ((29,29,30), 17, 1893137)


def digest_rows(rows):
    return sha256(dumps(rows,separators=(",",":")).encode("ascii")).hexdigest()


def floor_from_unit_receipt(raw, stock, order):
    receipt = loads(source.pin(raw,TRIPLE_SHA))
    first,upper,step,count = receipt["smallest_factor"]
    last = receipt["last_factor_address"]
    residue = int(receipt["fold_hex"],16)
    last_u = receipt["signed_u_progression"][1]
    source.check(receipt["owners"] == list(OLD_KEY[0])
                 and (receipt["signed_tag"],receipt["known_s"]) == OLD_KEY[1:]
                 and receipt["stock_hex_sha256"] == source.hex_sha(stock) == initial.STOCK_SHA
                 and first == 1+order*source.ceil_div(source.FLOOR-1,order)
                 and count > 0 and step == order and last == first+step*(count-1)
                 and last <= upper < last+step and upper**3 <= last_u < (upper+1)**3
                 and 0 <= residue < stock and source.hex_sha(residue) == receipt["fold_hex_sha256"]
                 and gcd(residue,stock) == receipt["stock_fold_gcd"] == 1,
                 "wrong owner-29 unit fold identity, coverage, or gcd")
    # A shortened prefix can still be a unit. The original coverage is essential.
    shortened = residue*pow(last,-1,stock) % stock
    source.check(gcd(shortened,stock) == 1 and shortened != residue
                 and source.hex_sha(shortened) == receipt["controls"]["omitted_last_address_fold_sha256"],
                 "real omitted endpoint control changed")
    mutation = dict(receipt,smallest_factor=[first,upper,step,count-1],
                    last_factor_address=last-step,fold_hex=format(shortened,"x"),
                    fold_hex_sha256=source.hex_sha(shortened))
    try:
        source.pin(dumps(mutation,sort_keys=True,separators=(",",":")).encode("ascii")+b"\n",TRIPLE_SHA)
    except ValueError:
        pass
    else:
        raise ValueError("shortened unit receipt passed authentication")
    return last+step,receipt["fold_hex_sha256"],source.hex_sha(shortened)


def enumerate_rows(packets,native,P,height_e,height_k,roots,floors,new_floor):
    N,_,_,_,_ = native
    F = source.MARKS[2]
    elo,ehi = height_e
    klo,khi = height_k
    cap = min(ehi,N//klo)//(F*source.FLOOR**3)
    menu = source.bounded_menu(packets,source.LOW_S+1,cap)
    source.check(menu == [s for s in source.bounded_products(packets,cap) if s>source.LOW_S]
                 and all(P%s == 0 for s in menu),"known-divisor enumeration disagreement")

    @lru_cache(maxsize=None)
    def local(E,ell):
        return source.local_read(E,1,ell,*native)

    original, closed, remaining = [], [], []
    controls = {}
    by_multiplicity = Counter()
    for owners in combinations_with_replacement(sorted(source.ORDERS),3):
        order = gcd(*(source.ORDERS[i] for i in owners))
        forced = [ell for ell in (17,19) if order%ell == 0]
        m = owners.count(29)
        other_floors = prod(floors[i] for i in owners if i != 29)
        old_lower = floors[29]**m*other_floors
        new_lower = new_floor**m*other_floors
        for tag,root in roots.items():
            live = []
            for s in menu:
                E = F*s
                lo,hi = max(source.ceil_div(elo,E),source.ceil_div(N,E*khi)),min(ehi//E,N//(E*klo))
                if max(lo,old_lower) > hi or gcd(E,source.MODULUS) != 1:
                    continue
                crt = source.join(root*pow(E,-1,source.MODULUS)%source.MODULUS,
                                  source.MODULUS,1,order)
                if crt is None or not all(local(E,ell) for ell in forced):
                    continue
                residue,step = crt
                first = max(lo,old_lower)+(residue-max(lo,old_lower))%step
                if first > hi:
                    continue
                live.append(s)
                last = hi-(hi-residue)%step
                source.check(first <= last <= hi < last+step,"incorrect last signed product")
                for u in (first,last):
                    e = E*u
                    source.check(elo <= e <= ehi and klo*e <= N <= khi*e
                                 and e%source.MODULUS == root and e%96 == tag and u%order == 1,
                                 "a live projection left the physical or signed constraints")
                # Check again by advancing the first product and applying both physical cuts to e.
                lower = max(first,new_lower)
                first_after = lower+(residue-lower)%step
                e_after = E*first_after
                survives = elo <= e_after <= ehi and klo*e_after <= N <= khi*e_after
                source.check(survives == (new_lower<=last),"first and last checks disagree")
                key = (owners,tag,s)
                if survives:
                    remaining.append(key)
                else:
                    closed.append([*key,m,lo,hi,first,last,step,new_lower])
                    by_multiplicity[m,tag] += 1
                if key in (OLD_KEY,MULTIPLICITY_KEY,REMAINING_KEY):
                    one_copy_lower = new_floor*floors[29]**(m-1)*other_floors
                    controls[key] = [old_lower,one_copy_lower,new_lower,last,survives]
            if live:
                original.append((len(live),owners,tag,live))
    original.sort()
    return menu,original,closed,remaining,by_multiplicity,controls


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("caps",type=Path)
    parser.add_argument("handoff",type=Path)
    parser.add_argument("allocation_receipt",type=Path)
    parser.add_argument("owner29_receipt",type=Path)
    args = parser.parse_args()
    prior = loads(source.pin(args.allocation_receipt.read_bytes(),initial.PRIOR_SHA))
    caps = args.caps.read_bytes()
    handoff = loads(source.pin(args.handoff.read_bytes(),source.HANDOFF))
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = source.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    source.check(g%source.PHASE == 52*A%source.PHASE == 0
                 and height_e == (source.ceil_div(N,height_k[1]),N//height_k[0]),
                 "original j=9 radicands or reciprocal physical cut changed")
    new_floor,fold_sha,omission_sha = floor_from_unit_receipt(
        args.owner29_receipt.read_bytes(),R[29],source.ORDERS[29])
    roots = {tag:source.join(r,source.PHASE,tag%32,32)[0] for tag,r in source.ROOTS.items()}
    source.check({str(t):r for t,r in roots.items()} == prior["signed_product_roots"],
                 "wrong original two signed roots")
    floors = {i:1+order*source.ceil_div(source.FLOOR-1,order) for i,order in source.ORDERS.items()}
    menu,original,closed,remaining,counts,controls = enumerate_rows(
        packets,(N,A,H,g,sigma),P,height_e,height_k,roots,floors,new_floor)
    summary = prior["smallest_cap_branch"]
    source.check(menu == prior["smallest_cap_menu"]
                 and digest_rows(original) == summary["branch_fingerprint_sha256"]
                 and len(original) == summary["branch_count"]
                 and sum(row[0] for row in original) == summary["stages"]["live"]
                 and len(closed)+len(remaining) == summary["stages"]["live"],
                 "could not reconstruct the exact original p3-only triple inventory")
    _,one_copy,all_copies,last,survives = controls[MULTIPLICITY_KEY]
    source.check(one_copy <= last < all_copies and not survives
                 and controls[REMAINING_KEY][-1] and not controls[OLD_KEY][-1]
                 and (len(closed),len(remaining)) == (54,431),
                 "native multiplicity or surviving-row control changed")
    out = dict(
        scope="original fixed-U j=9 p3-only high-s triples",
        initial_live_rows=summary["stages"]["live"],closed_total=len(closed),
        newly_closed=len(closed)-1,remaining_projected_rows=len(remaining),
        owner29_floor=new_floor,old_owner29_floor=floors[29],
        divisor_menu=menu,signed_roots=roots,
        closed_counts=[[m,t,n] for (m,t),n in sorted(counts.items())],
        closed_columns=["owners","tag","s","owner29_multiplicity","physical_lo","physical_hi",
                        "prior_signed_first","prior_signed_last","signed_step","new_product_floor"],
        closed_rows=closed,remaining_keys_sha256=digest_rows(remaining),
        control_columns=["old_floor","one_raised_copy_floor","all_copies_floor","last_signed","survives"],
        controls=[[key,controls[key]] for key in (OLD_KEY,MULTIPLICITY_KEY,REMAINING_KEY)],
        remaining_all_29=[row for row in remaining if row[0] == OLD_KEY[0]],
        source_pins=dict(caps_sha256=source.CAPS,handoff_sha256=source.HANDOFF,
                         allocation_receipt_sha256=initial.PRIOR_SHA,
                         owner29_receipt_sha256=TRIPLE_SHA,stock_hex_sha256=initial.STOCK_SHA,
                         fold_hex_sha256=fold_sha,shortened_fold_hex_sha256=omission_sha),
    )
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
