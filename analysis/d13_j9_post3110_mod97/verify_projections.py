#!/usr/bin/env python3
"""Read back both signed projections and their native stock covers, without a search."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path

RECEIPT = "5bf5873f112bda5a472a1ebbeb6b2fe2b3d9b2adba13fda27264cbc08c579153"
STOCKS = "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
N_SOURCE = "4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386"
KEYS = [(13073,17),(3281,17)]
HERE = Path(__file__).resolve().parent


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def hash_bytes(value):
    return sha256(value).hexdigest()


def hex_hash(value):
    return hash_bytes(format(value,"x").encode())


def encode(item):
    return (dumps(item,sort_keys=True,separators=(",",":"))+"\n").encode()


def read(path, digest):
    raw = path.read_bytes()
    need(hash_bytes(raw)==digest,f"wrong input digest: {path}")
    return raw


def verify_window(w, result, stock, dividend):
    key,E = tuple(w["key"]),w["E"]
    el,eu = result["original_height"]
    stride = result["stride"]
    original_blocks,current_blocks,prior_blocks = set(),set(),set()
    group_counts = Counter()
    group_sizes = Counter()
    products = defaultdict(lambda:1)
    covered = live = 0
    seen = set()
    for inherited,bands in enumerate((w["live_bands"],w["inherited_bands"])):
        for b in bands:
            r = b["r"]
            need(r not in seen,"duplicate native band")
            seen.add(r)
            intervals = [b["original"]]+[o["span"] for o in b["orientations"]]
            for span in intervals:
                first,last,count = (span[n] for n in ("first","last","count"))
                need(el<=E*first<=E*last<=eu and 1+(last-first)//stride==count and
                     (last-first)%stride==0 and E*first%32==key[1] and
                     E*first%3**19==w["e_phase"][1],"bad original signed endpoints")
            prefix = b["prior_covered_prefix"]
            if prefix:
                covered += prefix["count"]
            active = []
            for o in b["orientations"]:
                edge = set(o["edge"])
                original_blocks.update(edge)
                if o["prior_cover"]:
                    need(edge.intersection(o["prior_cover"]),"invalid inherited allocation")
                    prior_blocks.update(o["prior_cover"])
                else:
                    active.append(edge)
            if inherited:
                need(not active and prefix==b["original"],"uncovered inherited band")
                continue
            need(active and b["live"]==b["original"] and prefix is None,"unexpected band geometry")
            blocks = tuple(b["cover"]["blocks"])
            need(all(edge.intersection(blocks) for edge in active),"uncovered live allocation")
            current_blocks.update(blocks)
            modulus = prod(stock[i] for i in blocks)
            residue = int(b["product_residue_hex"],16)
            need(0<=residue<modulus and gcd(residue,modulus)==b["product_gcd"]==1
                 and not b["stock_nonunits"],"wrong live product")
            products[blocks] = products[blocks]*residue%modulus
            group_counts[blocks] += b["counts"][-1]
            group_sizes[blocks] += 1
            live += b["live"]["count"]
    need(len(seen)==140 and len(w["live_bands"])==88 and len(w["inherited_bands"])==52,
         "wrong band counts")
    union = prod(stock[i] for i in original_blocks|prior_blocks|current_blocks)
    provenance = next(x for x in result["stock_provenance"]["windows"] if tuple(x["key"])==key)
    quotient,remainder = divmod(dividend,E)
    need(remainder==0 and quotient%union==0 and gcd(E,union)==1 and
         hex_hash(union)==provenance["union_sha256"],"stock ownership failed")
    for g in w["groups"]:
        blocks = tuple(g["blocks"])
        modulus = prod(stock[i] for i in blocks)
        need(products.pop(blocks)==int(g["product_residue_hex"],16) and
             hex_hash(modulus)==g["modulus_sha256"] and g["product_gcd"]==1 and
             group_sizes[blocks]==g["bands"] and group_counts[blocks]==g["candidates"],
             "wrong group fold")
    need(not products and w["stock_tests"]==sum(group_counts.values()) and
         w["status"]=="signed_key_excluded" and not w["unresolved"],"wrong signed total")
    return live,covered,w["stock_tests"]


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    parser.add_argument("--key",type=int,nargs=2,metavar=("S","SIGN"))
    args = parser.parse_args()
    raw = read(HERE/"receipt.json",RECEIPT)
    result = loads(raw)
    stock_hex = dict(loads(read(args.inputs/"stocks.json",STOCKS)))
    stock = {i:int(h,16) for i,h in stock_hex.items()}
    original = args.inputs/"singleton-replay.py"
    read(original,N_SOURCE)
    dividend = run_path(str(original))["original_N"]()
    need(hex_hash(dividend)==result["original_N_sha256"],"wrong original N")
    projections = []
    manifest = loads((HERE/"projection_digests.json").read_bytes())
    need(manifest["collective_receipt_sha256"]==RECEIPT,"wrong collective seal")
    published = {tuple(p["key"]):p["sha256"] for p in manifest["projections"]}
    need([tuple(w["key"]) for w in result["windows"]]==KEYS and
         list(published)==KEYS and result["stock_tests"]==18951 and result["open_after"]==10,
         "wrong signed projection inventory")
    for window in result["windows"]:
        projected = {field:result[field] for field in ("source_commit","phase",
                     "original_height","original_N_sha256","stride","engine_source_sha256")}
        projected.update(input_ledger_sha256=result["ledger_fold"]["new_keys_sha256"],
                         collective_receipt_sha256=RECEIPT,window=window)
        key = tuple(window["key"])
        digest = hash_bytes(encode(projected))
        need(digest==published[key],"signed projection digest differs")
        counts = verify_window(window,result,stock,dividend)
        projections.append((key,digest,counts,projected))
    negative = result["cover_negative"]
    need(negative["key"]==list(KEYS[0]) and negative["r"]==1,"wrong negative-control band")
    band = next(b for b in result["windows"][0]["live_bands"] if b["r"]==negative["r"])
    edges = {tuple(sorted(o["edge"])) for o in band["orientations"] if not o["prior_cover"]}
    full = set(negative["valid"])
    need(full==set(band["cover"]["blocks"]) and
         {t["deleted"] for t in negative["tests"]}==full,"incomplete omission tests")
    for trial in negative["tests"]:
        omitted = trial["deleted"]
        remaining = full-{omitted}
        missing = sorted(edge for edge in edges if remaining.isdisjoint(edge))
        need(set(trial["mutant"])==remaining and missing and
             missing==list(map(tuple,trial["missing"])) and
             hash_bytes(stock_hex[omitted].encode())==negative["omitted_stock_sha256"][str(omitted)],
             "real stock deletion failed to expose an allocation")
    if args.key:
        need(tuple(args.key) in KEYS,"unknown signed key")
        for key,_,_,projected in projections:
            if tuple(args.key)==key:
                print(encode(projected).decode(),end="")
    else:
        for key,digest,counts,_ in projections:
            print(key,digest,*counts)
        print("signed projections, stock-group folds, and all six real block deletions verified")


if __name__ == "__main__":
    main()
