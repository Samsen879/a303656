#!/usr/bin/env python3
"""Replay the normalized mod-17 cube gate on the live original p3 triples."""
import argparse
from json import dumps, loads
from math import gcd, prod
from pathlib import Path

import check_multiprime_allocation as allocation
import check_owner35 as source
import check_p3_29triple as first
import check_p3_floor_transfer as transfer
import check_p3_owner35_floor as prior

OWNER35_SHA = "d58ea7b0d953b831aafa39a0d688fca027f0608cb7c5be81d6f6e103eca7042e"
P17 = 17
M = P17**3
OBSTRUCTED_S = 2523089
MIXED = ((29,30,31),1,OBSTRUCTED_S)


def authenticate_owner35(raw, stock, floor):
    receipt = loads(source.pin(raw,OWNER35_SHA))
    start,last,step,count = receipt["progression"]
    residue = int(receipt["fold_hex"],16)
    source.check(receipt["owner"] == 35 and receipt["inherited_owner29_floor"] == floor
                 and source.hex_sha(stock) == receipt["pins"]["owner35_stock_hex_sha256"] == prior.STOCK35_SHA
                 and step == source.ORDERS[35]
                 and start == 1+step*source.ceil_div(source.FLOOR-1,step)
                 and count > 0 and last == start+(count-1)*step
                 and receipt["new_owner_floor"] == last+step
                 and 0 <= residue < stock
                 and source.hex_sha(residue) == receipt["fold_hex_sha256"]
                 and gcd(residue,stock) == receipt["stock_gcd"] == 1,
                 "wrong authenticated owner-35 floor")
    return receipt


def normalize(E,N):
    e0 = E
    scale = 1
    while e0%P17 == 0:
        scale *= P17
        e0 //= P17
    return scale,e0,source.exact_div(N,scale)


def normalized_tables(E, native):
    N,A,H,g,sigma = native
    scale,e0,n0 = normalize(E,N)
    results = []
    for depth in (1,2,3):
        mod = P17**depth
        c, delta, J, B = sigma%mod, (52*A)%mod, (g*n0)%mod, (13*H*E)%mod
        eq = e0%mod
        squares = {x*x%mod for x in range(mod)}
        good, records = [], {}
        forced_counts = [0,0,0]
        for u in range(1,mod):
            if u%P17 == 0:
                continue
            w = eq*u%mod
            t = (J*pow(w,-1,mod)-B*u)%mod
            lo = (c-t*t)%mod
            hi = (lo+delta)%mod
            bounds = (lo in squares,hi in squares)
            cleared_trace = (J-B*u*w)%mod
            cleared_lo = (c*w*w-cleared_trace**2)%mod
            cleared_hi = (cleared_lo+delta*w*w)%mod
            source.check(bounds == (cleared_lo in squares,cleared_hi in squares),
                         "independent inverse-free square read disagrees")
            if u%P17 == 1:
                forced_counts[0] += bounds[0]
                forced_counts[1] += bounds[1]
                forced_counts[2] += all(bounds)
            if all(bounds):
                good.append(u)
            records[u] = (t,lo,hi)
        results.append((forced_counts,good,records))
    return (scale,e0,n0),results


def modular_control(E,native,normalized,tables):
    scale,e0,n0 = normalized
    _,A,H,g,sigma = native
    a = g*n0*pow(e0,-1,M)%M
    b = (13*H*E)%M
    source.check(scale == 17 and (a,b,sigma%M,52*A%M) == (476,1258,638,4564)
                 and b%17 == 0 and (a+b)%17**2 == 0
                 and (a-b)%M == 4131,"native trace cancellation coefficient changed")
    source.check([level[0] for level in tables] == [[1,1,1],[17,17,17],[289,0,0]]
                 and {tables[-1][2][u] for u in range(1,M,17)} == {(4131,3239,2890)}
                 and 734**2%M == 3239
                 and 2890 == 17**2*10 and 10 not in {i*i%17 for i in range(17)},
                 "native upper-only cube-level obstruction changed")
    # Keep all other hypotheses of the trace lemma and break cancellation.
    synthetic_u = 18
    synthetic = (17*pow(synthetic_u,-1,M)-17*synthetic_u)%M
    source.check(synthetic == 4335 and synthetic%M != (17-17)%M
                 and (17+17)%17**2 != 0 and (synthetic_u-1)%17 == 0,
                 "missing cancellation control changed")
    return dict(scale=scale,E0_mod_M=e0%M,N0_mod_M=n0%M,alpha=a,beta=b,
                sigma=sigma%M,increment=(52*A)%M,
                trace=4131,lower=3239,upper=2890,lower_square_root=734,
                upper_divided_unit=10,broken_cancellation_trace_at_18=synthetic)


def first_joined_address(first,step,lo,hi,mask):
    for u_residue in mask:
        joined = source.join(first%step,step,u_residue,M)
        if joined is not None:
            r,q = joined
            u = lo+(r-lo)%q
            if u <= hi:
                return u,u_residue
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("caps","handoff","allocation_receipt","owner29_prefix","owner29_tail","owner35_receipt"):
        parser.add_argument(name,type=Path)
    args = parser.parse_args()
    history = loads(source.pin(args.allocation_receipt.read_bytes(),first.PRIOR_SHA))
    tail29 = loads(source.pin(args.owner29_tail.read_bytes(),prior.TAIL29_SHA))
    handoff = loads(source.pin(args.handoff.read_bytes(),source.HANDOFF))
    caps = args.caps.read_bytes()
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = source.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    native = N,A,H,g,sigma
    F = source.MARKS[2]
    floors = {i:1+order*source.ceil_div(source.FLOOR-1,order) for i,order in source.ORDERS.items()}
    floors[29] = prior.inherit_owner29(args.owner29_prefix.read_bytes(),tail29,R[29],source.ORDERS[29])
    owner35 = authenticate_owner35(args.owner35_receipt.read_bytes(),R[35],floors[29])
    floors[35] = owner35["new_owner_floor"]
    roots = {tag:source.join(r,source.PHASE,tag%32,32)[0] for tag,r in source.ROOTS.items()}
    source.check(g%source.PHASE == (52*A)%source.PHASE == 0
                 and height_e == (source.ceil_div(N,height_k[1]),N//height_k[0])
                 and {str(tag):r for tag,r in roots.items()} == history["signed_product_roots"],
                 "wrong pinned exact j=9 phase or height")
    menu,_,_,rows,_,_ = transfer.enumerate_rows(packets,native,P,height_e,height_k,roots,floors,floors[29])
    source.check(menu == history["smallest_cap_menu"] and all(P%s == 0 for s in menu)
                 and len(rows) == owner35["row_transition"][1] == 366
                 and transfer.digest_rows(rows) == owner35["remaining_rows_sha256"],
                 "live signed inventory does not match the pinned floor receipts")

    native_data = {s:normalized_tables(F*s,native) for s in menu}
    theorem_control = modular_control(F*OBSTRUCTED_S,native,*native_data[OBSTRUCTED_S])
    excluded,remaining = [],[]
    mixed_control = None
    for row in rows:
        owners,tag,s = row
        E,lo,hi,first_u,last_u,step = prior.signed_box(row,N,F,height_e,height_k,roots)
        min_product = prod(floors[i] for i in owners)
        force_17 = all(source.ORDERS[i]%17 == 0 for i in owners)
        mask = native_data[s][1][-1][1]
        forced_mask = [a for a in mask if not force_17 or a%17 == 1]
        witness = first_joined_address(first_u,step,max(lo,min_product),hi,forced_mask)
        if witness is None:
            source.check(s == OBSTRUCTED_S and force_17 and not forced_mask
                         and first_u%17 == 1 and step%17 == 0,
                         "unexpected empty class or loss of order congruence")
            excluded.append([*row,lo,hi,first_u,last_u,step])
            continue
        u,a = witness
        e = E*u
        source.check(height_e[0] <= e <= height_e[1]
                     and height_k[0]*e <= N <= height_k[1]*e
                     and e%source.MODULUS == roots[tag] and e%96 == tag
                     and u%gcd(*(source.ORDERS[i] for i in owners)) == 1
                     and (not force_17 or u%17 == 1)
                     and u%M == a and u >= min_product,
                     "a live local projection left the original cuts")
        remaining.append(row)
        if row == MIXED:
            source.check(a == 3 and u%17 != 1 and N%e != 0,
                         "mixed native projection control changed")
            mixed_control = dict(row=row,u=u,e=e,u_mod_M=a,phase_root=roots[tag],
                                 trace_and_radicands=native_data[s][1][-1][2][a],
                                 exact_quotient_exists=False)
    source.check((len(excluded),len(remaining)) == (14,352) and mixed_control is not None,
                 "wrong transition or missing mixed-order control")
    out = dict(
        scope="original fixed-U j=9 high-s p3-only unmarked triples",
        row_transition=[len(rows),len(remaining)], F=F, modulus=M,
        signed_roots=roots, floor29=floors[29], floor35=floors[35],
        forced_counts_columns=["lower","upper","joint"],
        depth_counts=[[s,[level[0] for level in native_data[s][1]]] for s in menu],
        structural_control=theorem_control,mixed_order_control=mixed_control,
        excluded_columns=["owners","tag","s","physical_lo","physical_hi","signed_first","signed_last","step"],
        excluded_rows=excluded, remaining_rows_sha256=transfer.digest_rows(remaining),
        quotient_identity="k=f28*q*p2*(P/s)*prod_i(R_i/u_i), with e=p3*s*prod_i u_i and u_i|R_i",
        pins=dict(caps_sha256=source.CAPS,handoff_sha256=source.HANDOFF,
                  allocation_receipt_sha256=first.PRIOR_SHA,owner29_prefix_sha256=transfer.TRIPLE_SHA,
                  owner29_tail_sha256=prior.TAIL29_SHA,owner35_receipt_sha256=OWNER35_SHA))
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
