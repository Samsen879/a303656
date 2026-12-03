#!/usr/bin/env python3
"""Pull two native p3-only square masks back to the singleton owner-33 prime."""
import argparse
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path

import check_multiprime_allocation as allocation
import check_owner35 as source
import check_p3_29triple as folds
import check_p3_floor_transfer as transfer
import check_p3_owner35_floor as shift
import check_p3_order17 as gate

GATE_SHA = "2fa132fcb4bd30aacd8e963403e2443934f01548594bae8a75c5b089d28ccccc"
STOCK33_SHA = "9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878"
OWNER, MOD = 33, 17
MASKS = {
    3168481: (1, (1,3,5,8,9,12,14,16)),
    3957697: (3, (1,3,4,6,11,13,14,16)),
}
EXPECTED = {3168481:(6,304534428051,447532), 3957697:(4,320063972957,1337887)}


def native_mask(s,F,native):
    N,A,H,g,sigma = native
    E = F*s
    beta,mask = MASKS[s]
    source.check(E%MOD != 0 and (g*N)%MOD == 0 and (13*H*E)%MOD == beta
                 and sigma%MOD == 9 and 52*A%MOD == 8,
                 "wrong exact normalized native coefficients")
    squares = {z*z%MOD for z in range(MOD)}
    simple = tuple(a for a in range(1,MOD) if (9-(beta*a)**2)%MOD in squares)
    source.check(simple == mask and 4*4%MOD == (-1)%MOD
                 and all((-(beta*a)**2)%MOD in squares for a in range(1,MOD)),
                 "finite lower gate or trivial upper residue changed")
    normalization,tables = gate.normalized_tables(E,native)
    source.check(normalization[0] == 1
                 and all(tuple(sorted({a%MOD for a in level[1]})) == mask for level in tables),
                 "direct and denominator-cleared joint masks disagree")
    return beta,mask


def fold_mask(lo,hi,d,mask,stock):
    transcript = []
    fold = 1
    for a in mask:
        r,q = source.join(1,d,a,MOD)
        start,count = folds.clipped_progression(r,q,lo,hi)
        end = start+q*(count-1)
        source.check(count > 1 and start % MOD == a and start % d == 1
                     and start-q < lo <= start <= end <= hi < end+q
                     and q == d*MOD,"invalid masked lane or coverage")
        value,tiles,tile_digest = folds.contiguous_fold(start,q,count,stock)
        fold = fold*value%stock
        transcript.append([a,start,end,q,count,source.hex_sha(value),tile_digest,tiles[-1]])
    source.check(len(mask) == len(set(mask)),"duplicate mask residue")

    # A separate traversal preserves the original order and masks each address.
    base = range(lo,hi+1,d)
    source.check(lo%d == 1 and lo-d < source.FLOOR <= lo,
                 "wrong first address of the full native owner order")
    second = 1
    counts = {a:0 for a in mask}
    addresses = sha256()
    for a in base:
        r = a%MOD
        if r in counts:
            counts[r] += 1
            second = second*a%stock
            addresses.update(f"{a}\n".encode("ascii"))
    source.check(fold == second and gcd(fold,stock) == 1
                 and counts == {row[0]:row[4] for row in transcript},
                 "independent complete masked products fail or are nonunit")
    a,start,end,q,count,*_ = transcript[0]
    omitted = fold*pow(end,-1,stock)%stock
    source.check(gcd(omitted,stock) == 1 and omitted != fold
                 and not folds.covers(count,[(0,count-1)])
                 and end-q < end <= hi,
                 "actual last-address omission control changed")
    return dict(
        cap=hi, original_order=d, masked_count=sum(counts.values()), unmasked_count=len(base),
        lanes=transcript, fold_hex=format(fold,"x"), fold_hex_sha256=source.hex_sha(fold),
        filtered_addresses_sha256=addresses.hexdigest(), stock_gcd=1,
        omitted=[a,end,source.hex_sha(omitted),1],
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("caps","handoff","allocation_receipt","owner29_prefix","owner29_tail",
                 "owner35_receipt","order17_receipt"):
        parser.add_argument(name,type=Path)
    args = parser.parse_args()
    history = loads(source.pin(args.allocation_receipt.read_bytes(),folds.PRIOR_SHA))
    tail29 = loads(source.pin(args.owner29_tail.read_bytes(),shift.TAIL29_SHA))
    gate17 = loads(source.pin(args.order17_receipt.read_bytes(),GATE_SHA))
    handoff = loads(source.pin(args.handoff.read_bytes(),source.HANDOFF))
    caps = args.caps.read_bytes()
    packets,N,A,H,g,sigma,_,P,R,height_e,height_k = source.stock_inputs(caps,handoff)
    allocation.marked_stock(caps,N,P,R,height_e)
    native = N,A,H,g,sigma
    F,stock,d = source.MARKS[2],R[OWNER],source.ORDERS[OWNER]
    source.check(source.hex_sha(stock) == STOCK33_SHA
                 and gcd(stock,MOD) == 1 and d == 8208 and gcd(d,MOD) == 1,
                 "wrong reduced owner-33 stock or individual order")
    floors = {i:1+order*source.ceil_div(source.FLOOR-1,order) for i,order in source.ORDERS.items()}
    floors[29] = shift.inherit_owner29(args.owner29_prefix.read_bytes(),tail29,R[29],source.ORDERS[29])
    owner35 = gate.authenticate_owner35(args.owner35_receipt.read_bytes(),R[35],floors[29])
    floors[35] = owner35["new_owner_floor"]
    roots = {t:source.join(r,source.PHASE,t%32,32)[0] for t,r in source.ROOTS.items()}
    menu,_,_,before_gate,_,_ = transfer.enumerate_rows(packets,native,P,height_e,height_k,roots,floors,floors[29])
    excluded_old = {(tuple(row[0]),row[1],row[2]) for row in gate17["excluded_rows"]}
    rows = [row for row in before_gate if row not in excluded_old]
    source.check(menu == history["smallest_cap_menu"] and all(P%s == 0 for s in menu)
                 and {str(tag):r for tag,r in roots.items()} == history["signed_product_roots"]
                 and height_e == (source.ceil_div(N,height_k[1]),N//height_k[0])
                 and transfer.digest_rows(before_gate) == owner35["remaining_rows_sha256"]
                 and transfer.digest_rows(rows) == gate17["remaining_rows_sha256"]
                 and len(rows) == gate17["row_transition"][1] == 352,
                 "wrong live physical and signed predecessor")

    groups = {s:[] for s in MASKS}
    remaining = []
    for row in rows:
        owners,tag,s = row
        companions = [i for i in owners if i != OWNER]
        if (s not in MASKS or owners.count(OWNER) != 1
                or any(source.ORDERS[i]%MOD != 0 for i in companions)
                or (s == 3168481 and not {29,35}.intersection(companions))):
            remaining.append(row)
            continue
        E,lo,hi,first,last,step = shift.signed_box(row,N,F,height_e,height_k,roots)
        bound_other = prod(floors[i] for i in companions)
        bound_total = floors[OWNER]*bound_other
        min_signed,min_count = folds.clipped_progression(first%step,step,max(lo,bound_total),hi)
        mod_other = gcd(source.MODULUS,*(source.ORDERS[i] for i in companions))
        upper = last//bound_other
        source.check(min_count > 0 and min_signed <= last
                     and source.join(1,d,first%mod_other,mod_other) == (1,d)
                     and all(source.ORDERS[i]%17 == 0 for i in companions)
                     and upper*bound_other <= last < (upper+1)*bound_other,
                     "wrong owner-specific interval or companion order")
        groups[s].append([row,companions,lo,hi,min_signed,last,step,bound_other,upper])

    receipts = {}
    for s,group in groups.items():
        beta,mask = native_mask(s,F,native)
        result = fold_mask(floors[OWNER],max(row[-1] for row in group),d,mask,stock)
        source.check((len(group),result["cap"],result["masked_count"]) == EXPECTED[s],
                     "native subfamily or aggregate mask counts changed")
        receipts[s] = dict(beta=beta,mask=mask,rows=group,**result)
    source.check(len(remaining) == 342,"unexpected ledger transition")

    # The same raw progression addresses are classified differently in the two slices.
    r4,q4 = source.join(1,d,4,MOD)
    r5,q5 = source.join(1,d,5,MOD)
    a4,_ = folds.clipped_progression(r4,q4,floors[OWNER],receipts[3168481]["cap"])
    a5,_ = folds.clipped_progression(r5,q5,floors[OWNER],receipts[3168481]["cap"])
    source.check(a4%MOD == 4 and a5%MOD == 5
                 and a4 <= receipts[3168481]["cap"] and a5 <= receipts[3168481]["cap"]
                 and 4 not in receipts[3168481]["mask"] and 4 in receipts[3957697]["mask"]
                 and 5 in receipts[3168481]["mask"] and 5 not in receipts[3957697]["mask"],
                 "genuine mask swap control changed")
    out = dict(
        scope="original fixed-U j=9 high-s p3-only triples with one owner-33 factor",
        row_transition=[len(rows),len(remaining)], F=F, owner=OWNER, native_lanes=receipts,
        row_columns=["row","companion_owners","physical_lo","physical_hi","signed_min_with_floors",
                     "signed_last","signed_step","companion_floor_product","singleton_upper"],
        lane_columns=["residue","first","last","step","count","fold_hex_sha256",
                      "contiguous_tiles_sha256","last_tile"],
        quotient_identity="k=f28*q*p2*(P/s)*prod_i(R_i/u_i), e=p3*s*prod_i u_i, u_i|R_i",
        remaining_rows_sha256=transfer.digest_rows(remaining),
        control=dict(residue4_address=a4,residue5_address=a5),
        pins=dict(caps_sha256=source.CAPS,handoff_sha256=source.HANDOFF,
                  allocation_receipt_sha256=folds.PRIOR_SHA,owner29_prefix_sha256=transfer.TRIPLE_SHA,
                  owner29_tail_sha256=shift.TAIL29_SHA,owner35_receipt_sha256=gate.OWNER35_SHA,
                  order17_receipt_sha256=GATE_SHA,owner33_stock_hex_sha256=STOCK33_SHA),
    )
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
