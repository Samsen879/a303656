#!/usr/bin/env python3
"""Reconcile the original D13 j=9 p3-only triple ledger under the owner-33 floor."""
from argparse import ArgumentParser
from collections import Counter

from json import dumps, loads
from math import prod
from pathlib import Path

import check_p3_image_transfer31 as prior

src = prior.src
HEAD_3281 = "8f28c0b05853fdda7530ed26a6670248e493fc3a"
RECEIPT_3281 = "3e77ccf8c383239b062db7caaf250d7e3252547a735ba988eaa0366cd3f43d29"
STOCK33_SHA = "9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878"
FLOOR33 = 800000008705
ORIGINAL_ROWS = "c5991d5f42ab384cb98b181ba4fe9daf1f6a6a8e9f445ac8537eb4a27200f602"
AFTER29_PREFIX = "e72019e1bb1d2903af411e6481fa8dd83b6f5f0b12e501756e295b933c316c12"
AFTER3281 = "1ead66acd52553788848bd33aca4554ede38c1ac496d37c9056c4b4b15614c58"
CLOSED = "037cc09289da9b201a98aa795436feb9c55db7e4aaee75493abb84ccab34d99f"
REMAINING = "8b3cc2c74761121198007bacb614c23a198383ccb49d197b81fa74258f9cf321"


def key(value):
    owners, tag, s = value[:3]
    return (tuple(owners), tag, s)


def multiplicities(rows):
    counts = Counter((r[0].count(33),r[1]) for r in rows)
    return [[m,counts[m,1],counts[m,17]] for m in range(4)]


def check_stage(before, after, transition, digest):
    src.check(len(set(after)) == len(after) and set(after) <= set(before)
              and [len(before),len(after)] == transition
              and prior.transfer.digest_rows(after) == digest,
              "inherited ledger transition or digest mismatch")
    kept = set(after)
    return [row for row in before if row not in kept]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("caps",type=Path)
    parser.add_argument("handoff",type=Path)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    # Every inherited input is separately bound to the checked source bytes.
    pins = {}
    def load(name, digest):
        path = here/(name+".receipt.json")
        raw = src.pin(path.read_bytes(),digest)
        pins[name] = digest
        return raw, loads(raw)

    _, allocation = load("MULTIPRIME",prior.folds.PRIOR_SHA)
    raw29, _ = load("P3-29TRIPLE",prior.transfer.TRIPLE_SHA)
    _, tail29 = load("P3-29TAG1-TAIL",prior.shift.TAIL29_SHA)
    raw35, owner35 = load("P3-OWNER35-FLOOR",prior.gate.OWNER35_SHA)
    _, gate17 = load("P3-ORDER17",prior.single.GATE_SHA)
    _, singleton = load("P3-SINGLETON33",prior.pair.SINGLETON_SHA)
    _, pair = load("P3-PAIR33",prior.triple.PAIR_SHA)
    _, triple = load("P3-TRIPLE33",prior.mixed.TRIPLE_SHA)
    _, mixed = load("P3-MIXED-FLOOR",prior.joint.PARENT_SHA)
    _, capacity = load("P3-CAPACITY30",prior.canon.CAPACITY_SHA)
    _, image = load("P3-IMAGE31",prior.IMAGE_SHA)
    _, transfer = load("P3-IMAGE-TRANSFER31",RECEIPT_3281)

    handoff = loads(src.pin(args.handoff.read_bytes(),src.HANDOFF))
    caps = src.pin(args.caps.read_bytes(),src.CAPS)
    packets,N,A,H,g,sigma,_,P,R,he,hk = src.stock_inputs(caps,handoff)
    prior.allocation.marked_stock(caps,N,P,R,he)
    common = src.FLOOR
    F = src.MARKS[2]
    cutoff = src.LOW_S
    e_lo,e_hi = he
    k_lo,k_hi = hk
    roots = {t:src.join(r,src.PHASE,t%32,32)[0] for t,r in src.ROOTS.items()}
    src.check(src.hex_sha(R[33]) == STOCK33_SHA == allocation["source_pins"]["reduced_stock_hex_sha256"]["33"]
              and [handoff["receiver_U_tag"],handoff["phase"]] == [1694572635,9]
              and e_lo == src.ceil_div(N,k_hi) and e_hi == N//k_lo
              and all(v > 0 for v in (e_lo,k_lo,F,common))
              and common == 296728550909 and cutoff == 1588372
              and {str(t):v for t,v in roots.items()} == allocation["signed_product_roots"],
              "wrong stock, fixed input, cuts, or signed roots")

    floors = {i:1+d*src.ceil_div(common-1,d) for i,d in src.ORDERS.items()}
    lo29, _, _ = prior.transfer.floor_from_unit_receipt(raw29,R[29],src.ORDERS[29])
    hi29 = prior.shift.inherit_owner29(raw29,tail29,R[29],src.ORDERS[29])
    hi35 = prior.gate.authenticate_owner35(raw35,R[35],hi29)["new_owner_floor"]
    native = N,A,H,g,sigma
    def regenerate(fs):
        return prior.transfer.enumerate_rows(packets,native,P,he,hk,roots,fs,fs[29])[3]

    original = regenerate(floors)
    src.check(len(original) == len(set(original)) == 485
              and prior.transfer.digest_rows(original) == ORIGINAL_ROWS,
              "wrong original 485 projections")
    rows = original
    stages = []
    def stage(name,next_rows,transition,digest):
        nonlocal rows
        gone = check_stage(rows,next_rows,transition,digest)
        stages.append(dict(stage=name,transition=transition,remaining_sha256=digest,
                           excluded=gone,owner33_multiplicities=multiplicities(gone)))
        rows = next_rows
        return gone

    stage("owner29_prefix",regenerate(floors | {29:lo29}),
          [485,431],AFTER29_PREFIX)
    stage("owner29_tail",regenerate(floors | {29:hi29}),
          tail29["row_transition"],tail29["remaining_rows_sha256"])
    floors.update({29:hi29,35:hi35})
    removed35 = stage("owner35_floor",regenerate(floors),
                      owner35["row_transition"],owner35["remaining_rows_sha256"])
    src.check(set(removed35) == set(map(key,owner35["excluded"])),
              "owner35 regenerated closure disagrees with receipt labels")

    def retire(name, rec, excluded):
        gone = set(excluded)
        src.check(len(gone) == len(excluded) and gone <= set(rows),
                  "duplicate or out-of-scope inherited exclusion")
        stage(name,[r for r in rows if r not in gone],rec["row_transition"],
              rec["remaining_rows_sha256"])

    retire("order17",gate17,[key(x) for x in gate17["excluded_rows"]])
    retire("singleton33",singleton,[key(x[0]) for v in singleton["native_lanes"].values()
                                    for x in v["rows"]])
    retire("pair33",pair,[key(x[0]) for x in pair["rows"]])
    retire("triple33",triple,list(map(key,triple["rows"])))
    retire("mixed_floor",mixed,[key(x[0]) for x in mixed["entries"]])
    retire("capacity30",capacity,[key(capacity["row"])])
    retire("image31",image,[key(image["row"])])
    retire("transfer31",transfer,[key(x["row"]) for x in transfer["closed_rows"]])

    src.check(len(rows) == 324 and prior.transfer.digest_rows(rows) == AFTER3281,
              "wrong #3281 inventory")
    inherited = [r for stage_info in stages for r in stage_info["excluded"]]
    inherited33 = [r for r in inherited if 33 in r[0]]
    old33 = [r for r in original if 33 in r[0]]
    new33 = [r for r in rows if 33 in r[0]]
    remaining = [r for r in rows if 33 not in r[0]]
    src.check(len(inherited) == len(set(inherited)) == 161
              and len(old33) == 165 and len(inherited33) == 52
              and set(old33) == set(inherited33) | set(new33)
              and set(inherited).isdisjoint(rows)
              and len(new33) == 113 and len(remaining) == 211
              and prior.transfer.digest_rows(new33) == CLOSED
              and prior.transfer.digest_rows(remaining) == REMAINING,
              "owner-33 intersections or final complement changed")

    # Conditional on the external floor for primes dividing this exact stock.
    den = F*FLOOR33*common**2
    s_limit, slack = divmod(e_hi,den)
    threshold = e_hi//(F*(cutoff+1)*common**2)+1
    src.check(s_limit == 1583395 < cutoff and threshold <= FLOOR33
              and F*(cutoff+1)*common**2*(threshold-1) <= e_hi
              < F*(cutoff+1)*common**2*threshold
              and FLOOR33%src.ORDERS[33] == 1,
              "wrong universal high-s floor comparison")

    claims = []
    for row in new33:
        owners,_,s = row
        E,lo,hi,first,last,step = box = prior.shift.signed_box(row,N,F,he,hk,roots)
        m = owners.count(33)
        weak_lower = FLOOR33**m*common**(3-m)
        strong_lower = prod(FLOOR33 if owner == 33 else floors[owner] for owner in owners)
        e_min = E*weak_lower
        src.check(s>cutoff and P%s == 0 and E == F*s and 1 <= m <= 3
                  and strong_lower >= weak_lower > hi >= last
                  and e_min > e_hi and k_lo*e_min > N,
                  "row escaped the exact signed or physical bounds")
        claims.append(dict(row=row,owner33_multiplicity=m,box=box,
                           product_floor=weak_lower,owner_specific_floor=strong_lower,
                           e_min=e_min))

    sectors = {}
    for owners,tag,s in remaining:
        sectors.setdefault((owners,tag),[]).append(s)
    src.check(len(sectors) == 58 and len({owners for owners,_ in sectors}) == 31
              and Counter(r[1] for r in remaining) == {1:120,17:91},
              "wrong surviving sector distribution")

    out = dict(scope="original fixed-U D13 j=9 high-s p3-only three unmarked factors",
               conditional_floor=FLOOR33,common_floor=common,stock33_hex_sha256=STOCK33_SHA,
               U_tag=1694572635,j=9,original_pr_3281=HEAD_3281,
               physical_e=he,physical_k_hex_sha256=[src.hex_sha(v) for v in hk],
               original_N_hex_sha256=src.hex_sha(N),F=F,high_s_strict_cutoff=cutoff,
               quotient="e=p3*s*product(u_i), k=f28*q*p2*(P/s)*product(R_i/u_i), N=e*k",
               exact_division=[e_hi,den,s_limit,slack],least_sufficient_floor=threshold,
               scope_controls=dict(unaffected_row=remaining[0],
                                   preceding_floor_fails_at=cutoff+1),
               original_rows_sha256=ORIGINAL_ROWS,after3281_rows_sha256=AFTER3281,
               newly_excluded_sha256=CLOSED,remaining_rows_sha256=REMAINING,
               counts=[485,161,324,113,211],
               multiplicity_columns=["owner33_copies","tag_1","tag_17"],
               original_multiplicities=multiplicities(original),
               inherited_multiplicities=multiplicities(inherited),
               newly_excluded_multiplicities=multiplicities(new33),
               inherited_stages=stages,newly_excluded=claims,remaining=remaining,
               remaining_sectors=[(o,t,sectors[o,t]) for o,t in sorted(sectors)],
               source_pins=dict(archive=src.CAPS,signed_handoff=src.HANDOFF,receipts=pins))
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
