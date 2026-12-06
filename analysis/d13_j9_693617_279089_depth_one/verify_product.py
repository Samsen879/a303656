#!/usr/bin/env python3
"""Independent product readback. This executes no per-address stock gcds."""
from argparse import ArgumentParser
from hashlib import sha256
from json import loads
from math import gcd
from pathlib import Path

from replay import RECEIPTS, canonical, digest, need, prepare


def audit(root,past,receipt):
    fresh,selected,_ = prepare(root,past)
    stored = loads(receipt.read_bytes())
    actual_stock = dict(loads((root/"stocks.json").read_bytes()))[31]
    modulus = int(actual_stock,16)
    need(stored["block31_sha256"]==digest(actual_stock.encode()),"wrong stock identity")
    need(stored["open_after"]==43 and stored["stock_tests"]==fresh["admitted"]==20441,
         "wrong exclusion totals")
    for field,value in fresh.items():
        if field!="windows":
            need(canonical(value)==canonical(stored[field]),f"metadata differs: {field}")
    need(len(fresh["windows"])==len(stored["windows"])==2,"wrong window count")
    for row,saved in zip(fresh["windows"],stored["windows"]):
        for field,value in row.items():
            need(canonical(value)==canonical(saved[field]),f"signed row differs: {field}")
        key = row["key"]
        need(saved["status"]=="signed_key_excluded" and saved["stock_nonunits"]==saved["unresolved"]==[],
             "unexpected nonunit branch")
        product = 1
        band_products = {b["band"]["r"]:[0,1] for b in row["bands"]}
        for r,i,u in selected[key]:
            band = band_products[r]
            band[0] += 1
            band[1] = band[1]*u % modulus
            product = product*u % modulus
        need(gcd(product,modulus)==saved["product_gcd"]==1 and
             format(product,"x")==saved["product_residue_hex"],"whole product differs")
        need([dict(r=r,count=n,residue_hex=format(p,"x")) for r,(n,p) in band_products.items()]
             ==saved["product_bands"],"individual product differs")
        need(saved["stock_tests"]==len(selected[key]) and
             saved["stock_blocks"]==sorted({b for edge in row["allocation_signature"] for b in edge}),
             "stock scope differs")
        # Unit gcd of the whole product proves unit gcd for every input.
        # Reconstruct the scalar receipt bytes without testing each gcd again.
        stream = sha256()
        for r,i,u in selected[key]:
            stream.update(canonical([r,i,u,1]))
        need(stream.hexdigest()==saved["stock_stream_sha256"],"scalar stream bytes differ")
        print(f"{key}: {len(selected[key])} candidates, product gcd 1, matched scalar stream")


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--receipt",type=Path,default=Path(__file__).with_name("receipt.json"))
    for name in RECEIPTS:
        p.add_argument(f"--prior-{name}",type=Path,required=True)
    args = p.parse_args()
    audit(args.inputs,{n:getattr(args,f"prior_{n}") for n in RECEIPTS},args.receipt)
