#!/usr/bin/env python3
"""Seal the remaining all-owner-29 p3 triple with an exact progression tail."""
import argparse
from json import dumps, loads
from math import gcd
from pathlib import Path

import check_multiprime_allocation as allocation
import check_owner35 as source
import check_p3_29triple as initial
import check_p3_floor_transfer as transfer

TRANSFER_SHA = "fa67c1674994c901cd343c8dd75f10c7292038d4c0bed54d8f9fb32a474f05ae"
OWNERS, TAG, S = (29,29,29), 1, 1886881
REPEATED, FINAL = 389166648193, 389535463873


def signed_products(E, native, height_e, height_k, order, root):
    N, A, H, g, sigma = native
    elo, ehi = height_e
    klo, khi = height_k
    lo = max(source.ceil_div(elo,E), source.ceil_div(N,E*khi))
    hi = min(ehi//E, N//(E*klo))
    source.check(g%source.PHASE == (52*A)%source.PHASE == 0
                 and (sigma-(13*H*root)**2)%source.PHASE == 3**18
                 and gcd(13*H*root,3) == 1 and root%96 == TAG
                 and gcd(E,source.MODULUS) == 1,"wrong exact signed phase")
    residue, step = source.join(root*pow(E,-1,source.MODULUS)%source.MODULUS,
                                source.MODULUS,1,order)
    first, count = initial.clipped_progression(residue,step,lo,hi)
    source.check(count > 0,"empty signed product projection")
    last = first+step*(count-1)
    source.check(first-step < lo <= first <= last <= hi < last+step,
                 "wrong inclusive signed product endpoints")
    for u in (first,last):
        e = E*u
        source.check(elo <= e <= ehi and klo*e <= N <= khi*e
                     and e%source.MODULUS == root and u%order == 1,
                     "signed endpoints fail original cuts")
    return (lo,hi), (first,last,step,count)


def repeat_control(E, stock, native, root, order, bounds, old_floor, last_tail):
    p, q = REPEATED, FINAL
    u = p*p*q
    e = E*u
    N, A, H, g, sigma = native
    source.check(old_floor <= p <= last_tail and p < q
                 and all(a%order == 1 and source.trial_prime(a) for a in (p,q))
                 and bounds[0] <= u <= bounds[1] and e%source.MODULUS == root
                 and (sigma-(13*H*e)**2)%source.PHASE == 3**18
                 and all(source.local_read(E,u,ell,*native) for ell in (17,19))
                 and gcd(p,stock) == gcd(q,stock) == 1 and N%e != 0,
                 "native repeated-prime projection control changed")
    return dict(primes=[p,p,q], product=u, e=e, stock_gcds=[1,1,1],
                passes_mod17_and_mod19=True, exact_quotient_exists=False)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for path_name in ("caps","handoff","allocation_receipt","owner29_receipt","transfer_receipt"):
        parser.add_argument(path_name,type=Path)
    args = parser.parse_args()
    prior = loads(source.pin(args.allocation_receipt.read_bytes(),initial.PRIOR_SHA))
    prefix_raw = args.owner29_receipt.read_bytes()
    previous = loads(source.pin(args.transfer_receipt.read_bytes(),TRANSFER_SHA))
    handoff = loads(source.pin(args.handoff.read_bytes(),source.HANDOFF))
    caps = args.caps.read_bytes()
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = source.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    native = N,A,H,g,sigma
    F, stock, order = source.MARKS[2], R[29], source.ORDERS[29]
    E = F*S
    roots = {t:source.join(r,source.PHASE,t%32,32)[0] for t,r in source.ROOTS.items()}
    old_floor,prefix_hash,_ = transfer.floor_from_unit_receipt(prefix_raw,stock,order)
    source.check(E > 0 and S > source.LOW_S and P%S == 0
                 and previous["owner29_floor"] == old_floor
                 and previous["remaining_all_29"] == [[list(OWNERS),TAG,S]]
                 and previous["source_pins"]["fold_hex_sha256"] == prefix_hash
                 and height_e == (source.ceil_div(N,height_k[1]),N//height_k[0]),
                 "wrong pinned p3-only predecessor or physical input")

    bounds, signed = signed_products(E,native,height_e,height_k,order,roots[TAG])
    last_u = signed[1]
    upper = allocation.cube_floor(last_u)
    first, count = initial.clipped_progression(1,order,old_floor,upper)
    last = first+order*(count-1)
    next_floor = last+order
    source.check(first == old_floor and count == 175474
                 and upper**3 <= last_u < (upper+1)**3
                 and last <= upper < next_floor and next_floor**3 > last_u
                 and next_floor**3 > bounds[1],"wrong smallest-factor tail")
    tail,batches,batch_hash = initial.contiguous_fold(first,order,count,stock)
    alt,classes = initial.transposed_fold(first,order,count,stock)
    source.check(alt == tail and gcd(tail,stock) == 1,"nonunit or inconsistent tail")
    prefix = loads(prefix_raw)
    combined = int(prefix["fold_hex"],16)*tail % stock
    source.check(prefix["last_factor_address"]+order == first and gcd(combined,stock) == 1,
                 "old prefix and new tail do not form one unit progression")
    omitted = tail*pow(last,-1,stock) % stock
    source.check(gcd(omitted,stock) == 1 and omitted != tail
                 and not initial.covers(count,[(0,count-1)])
                 and not initial.covers(count,batches[:-1]),
                 "last-address omission control changed")
    repeated = repeat_control(E,stock,native,roots[TAG],order,bounds,old_floor,last)

    # Demonstrate that counting two raised copies would miss this exclusion.
    one_short = next_floor**2*old_floor
    lo_after_two = max(signed[0],one_short)
    first_after_two = lo_after_two+(signed[0]-lo_after_two)%signed[2]
    source.check(one_short <= first_after_two <= last_u < next_floor**3,
                 "missing third occurrence control changed")

    # Reconcile the single transition against the pinned p3-only inventory.
    floors = {i:1+r*source.ceil_div(source.FLOOR-1,r) for i,r in source.ORDERS.items()}
    def replay_rows(floor):
        return transfer.enumerate_rows(packets,native,P,height_e,height_k,roots,floors,floor)
    menu,original,_,before,_,_ = replay_rows(old_floor)
    _,_,_,after,_,_ = replay_rows(next_floor)
    source.check(menu == prior["smallest_cap_menu"]
                 and transfer.digest_rows(original) == prior["smallest_cap_branch"]["branch_fingerprint_sha256"]
                 and transfer.digest_rows(before) == previous["remaining_keys_sha256"]
                 and after == [row for row in before if row != (OWNERS,TAG,S)]
                 and (len(before),len(after)) == (431,430),
                 "unexpected change to the pinned p3-only rows")
    out = dict(
        scope="original fixed-U j=9 high-s p3-only three unmarked owner-29 factors",
        owner_multiset=OWNERS, tag=TAG, s=S, F=F, E=E, physical_product_bounds=bounds,
        signed_e_class=[roots[TAG],source.MODULUS], signed_products=signed,
        signed_products_columns=["first","last","step","count"], minimum_factor_upper=upper,
        tail_columns=["first","last","step","count"], tail_addresses=[first,last,order,count],
        tail_hex=format(tail,"x"), tail_hex_sha256=source.hex_sha(tail), tail_gcd=1,
        contiguous_batches=len(batches), batches_sha256=batch_hash, final_batch=batches[-1],
        transposed_classes=classes,
        combined_hex=format(combined,"x"), combined_hex_sha256=source.hex_sha(combined),
        combined_gcd=1, owner29_floor_before=old_floor, owner29_floor_after=next_floor,
        quotient_identity="k=f28*q*p2*(P/s)*prod(R_i for i!=29)*(R_29/u)",
        row_transition=[len(before),len(after)], remaining_rows_sha256=transfer.digest_rows(after),
        controls=dict(omitted_last_address=last, omitted_tail_hex_sha256=source.hex_sha(omitted),
                      omitted_tail_gcd=1, first_signed_counting_two_raised=first_after_two,
                      three_raised_floor=next_floor**3, repeated_prime_projection=repeated),
        source_pins=dict(caps_sha256=source.CAPS,handoff_sha256=source.HANDOFF,
                         allocation_receipt_sha256=initial.PRIOR_SHA,
                         owner29_prefix_receipt_sha256=transfer.TRIPLE_SHA,
                         floor_transfer_receipt_sha256=TRANSFER_SHA,
                         owner29_stock_hex_sha256=source.hex_sha(stock), prefix_hex_sha256=prefix_hash),
    )
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
