#!/usr/bin/env python3
"""Replay the one-address owner-31 stock extension on the exact live signed row."""
from argparse import ArgumentParser
from json import dumps
from math import gcd, lcm
from pathlib import Path

import check_p3_image_transfer31 as parent

src = parent.src
ROW = ((29,30,31),17,3168481)
PRIOR_LEDGER = "1029885e08af5ac6e32df1bead4170568d47c3d24fc03483a73cadeb3d727bad"
PRIOR_ROWS = "8b3cc2c74761121198007bacb614c23a198383ccb49d197b81fa74258f9cf321"
STOCK = "380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
EXTENDED = "3d62fc212cb02d6e2e3ef55d158d5d524e32c43625b9dbb9c5b17419813d894f"


def clips(a,d,lo,hi):
    first = lo+(a-lo)%d
    return first,hi-(hi-a)%d


def key(r):
    return (tuple(r[0]),r[1],r[2])


def main():
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("caps",type=Path)
    cli.add_argument("handoff",type=Path)
    cli.add_argument("--lean-data",type=Path)
    args = cli.parse_args()
    here = Path(__file__).resolve().parent
    def load(name,digest):
        return parent.mixed.load_pin(here/(name+".receipt.json"),digest)

    ledger = load("P3-OWNER33-LEDGER",PRIOR_LEDGER)
    old = load("P3-IMAGE31",parent.IMAGE_SHA)
    tail29 = load("P3-29TAG1-TAIL",parent.shift.TAIL29_SHA)
    source_allocation = load("MULTIPRIME",parent.folds.PRIOR_SHA)
    live = list(map(key,ledger["remaining"]))
    src.check(ledger["remaining_rows_sha256"] == parent.transfer.digest_rows(live) == PRIOR_ROWS
              and len(live) == len(set(live)) == 211 and ROW in live
              and all(33 not in r[0] for r in live),"wrong live source frontier")
    caps = src.pin(args.caps.read_bytes(),src.CAPS)
    handoff = parent.mixed.load_pin(args.handoff,src.HANDOFF)
    _,N,_,_,_,_,_,P,R,he,hk = src.stock_inputs(caps,handoff)
    parent.allocation.marked_stock(caps,N,P,R,he)
    roots = {t:src.join(r,src.PHASE,t%32,32)[0] for t,r in src.ROOTS.items()}
    src.check([handoff["receiver_U_tag"],handoff["phase"]] == [1694572635,9]
              and {str(t):v for t,v in roots.items()} == source_allocation["signed_product_roots"]
              and he == (src.ceil_div(N,hk[1]),N//hk[0]),
              "wrong fixed U, original phase, or physical cuts")

    F = src.MARKS[2]
    s = ROW[2]
    stock = R[31]
    cert = old["certificate"]
    a,old_last,n = cert["addresses"]
    r,d = cert["projection"]
    fold = int(cert["stock_fold_hex"],16)
    src.check(src.hex_sha(stock) == STOCK == old["pins"]["stock_hex_sha256"]["31"]
              == source_allocation["source_pins"]["reduced_stock_hex_sha256"]["31"]
              and 0 <= fold < stock and gcd(fold,stock) == cert["stock_gcd"] == 1
              and src.hex_sha(fold) == cert["stock_fold_hex_sha256"]
              and (a,old_last,n,r,d) == (296728554689,304534384577,167825,41345,46512)
              and old_last == a+d*(n-1),
              "wrong prior stock certificate")
    floor29 = parent.shift.inherit_owner29((here/"P3-29TRIPLE.receipt.json").read_bytes(),
                                           tail29,R[29],src.ORDERS[29])
    floor30 = 1+src.ORDERS[30]*src.ceil_div(src.FLOOR-1,src.ORDERS[30])
    floor31 = 1+src.ORDERS[31]*src.ceil_div(src.FLOOR-1,src.ORDERS[31])
    Y = floor29*floor30
    E,lo,hi,first,U,step = box = parent.shift.signed_box(ROW,N,F,he,hk,roots)
    order = gcd(src.ORDERS[29],src.ORDERS[30])
    M = src.MODULUS
    delta = gcd(order,M)
    S = lcm(order,M)
    theta = roots[17]
    signed_u = theta*pow(E,-1,M)%M
    residue,period = src.join(1,src.ORDERS[31],signed_u%delta,delta)
    cap = U//Y
    first31,last = clips(residue,period,floor31,cap)
    src.check(P%s == 0 and s > src.LOW_S and E == F*s and he[0] <= E*lo
              and lo == max(src.ceil_div(he[0],E),src.ceil_div(N,E*hk[1]))
              and hi == min(he[1]//E,N//(E*hk[0])) and first%delta == signed_u%delta
              and (order,delta,S,step) == (144,144,37192366944,37192366944)
              and (first31,residue,period) == (a,r,d) and first31-d < floor31 <= first31
              and last == a+d*n == old_last+d == 304534431089
              and last <= cap == 304534431171 < last+d
              and cap*Y <= U < (cap+1)*Y and U < Y*lcm(M,src.ORDERS[31]),
              "proposed extension has a gap, phase mismatch or wrong upper cap")
    room = [last*(Y+S-1),lo+last*S]
    src.check(max(room) <= U and (last+d)*Y > U and last == 7*43504918727,
              "reverse window or next-address exclusion changed")

    controls = []
    for b in (a,old_last,last):
        w = parent.reverse_witness(b,E,theta,order,Y,lo,U,S)
        e = E*w["product"]
        src.check(he[0] <= e <= he[1] and hk[0]*e <= N <= hk[1]*e
                  and e%M == theta and e%96 == 17,
                  "endpoint does not meet both exact cuts")
        controls.append(dict(b=b,**w,e=e,exact_quotient=(N%e==0)))
    src.check(not controls[-1]["exact_quotient"],"relaxed endpoint unexpectedly has exact quotient")

    extra_gcd = gcd(last,stock)
    extended = fold*last%stock
    inverse = pow(last,-1,stock)*pow(fold,-1,stock)%stock
    src.check(extra_gcd == gcd(extended,stock) == 1 and extended*inverse%stock == 1
              and extended != fold and src.hex_sha(extended) == EXTENDED
              and last > old_last and (last-a)//d == n,
              "appended stock factor or omitted-endpoint control failed")

    remaining = [j for j in live if j != ROW]
    out = dict(row=ROW,transition=[211,len(remaining)],p3=F,U_tag=1694572635,j=9,
               quotient="e=p3*s*a29*a30*b31; k=f28*q*p2*(P/s)*product(R_i/u_i); N=e*k",
               physical_e=he,physical_k_digests=[src.hex_sha(v) for v in hk],
               signed_box=box,tag_root=theta,owner_floors=[floor29,floor30,floor31],
               prefix_min=Y,pair_order=order,reverse_period=S,reverse_room=room,cap=cap,
               prior_image=[a,old_last,d,n],extended_image=[a,last,d,n+1],next_address=last+d,
               appended_factorization=[7,43504918727],appended_gcd=extra_gcd,extended_gcd=1,
               extended_fold_hex=format(extended,"x"),extended_fold_hex_sha256=EXTENDED,
               omission=[last,cert["stock_fold_hex_sha256"],1],reverse_endpoints=controls,
               remaining_rows_sha256=parent.transfer.digest_rows(remaining),
               pins=dict(owner33_conditional_ledger=PRIOR_LEDGER,old_rows=PRIOR_ROWS,
                         old_owner31_product=parent.IMAGE_SHA,owner29_tail=parent.shift.TAIL29_SHA,
                         owner29_prefix=parent.transfer.TRIPLE_SHA,allocation=parent.folds.PRIOR_SHA,
                         stock31_hex=STOCK,caps=src.CAPS,signed_handoff=src.HANDOFF))
    if args.lean_data is not None:
        args.lean_data.write_text(
            "-- Generated by check_p3_image_endpoint31.py from the pinned inputs.\n"
            + "namespace NativeEndpoint31Data\n"
            + "".join(f"def {name} : Nat := 0x{val:x}\n" for name,val in
                      (("stock",stock),("oldProduct",fold),("newProduct",extended)))
            + "end NativeEndpoint31Data\n",encoding="ascii")
    print(dumps(out,sort_keys=True,separators=(",",":")))


if __name__ == "__main__":
    main()
