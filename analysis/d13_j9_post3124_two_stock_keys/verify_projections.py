#!/usr/bin/env python3
"""Read back the signed stock results and all actual allocated covers."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
HEAD="9cd9412d5d799cec6fc5c13763d3d837a3f1115e"
STOCKS="4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
N_SOURCE="4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386"
SHAPE={(289,1):(2,21,7779),(769,1):(0,112,15619)}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def integer_hash(n):
    return digest(format(n,"x").encode())


def encode(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def pinned(path,expected):
    raw=path.read_bytes()
    need(digest(raw)==expected,f"wrong byte pin: {path}")
    return raw


def verify_window(w,x,stocks,N):
    key=tuple(w["key"])
    depth,n,test_count=SHAPE[key]
    E=w["E"]
    lo,hi=x["original_height"]
    stride=x["stride"]
    gates=set(w["unit_gates"]["223"])
    need(not w["inherited_bands"] and len(w["live_bands"])==n and w["depth17"]==depth and
         w["counts"][-1]==w["stock_tests"]==test_count and
         not w["unresolved"] and w["status"]=="signed_key_excluded","wrong signed shape")
    need(E%17**depth==0 and E%17**(depth+1)!=0 and
         w["e_phase"]==[1,390121420] and w["u_inclusive"]==[-(-lo//E),hi//E],
         "wrong original signed phase or denominator valuation")
    used=set()
    seen=set()
    count=Counter()
    bands=Counter()
    products=defaultdict(lambda:1)
    for b in w["live_bands"]:
        need(b["r"] not in seen,"duplicate live band")
        seen.add(b["r"])
        active=[]
        for o in b["orientations"]:
            edge=set(o["edge"])
            prior=set(o["prior_cover"])
            used.update(edge|prior)
            if prior:
                need(bool(edge&prior),"wrong inherited orientation cover")
            else:
                active.append(edge)
        blocks=tuple(b["cover"]["blocks"])
        need(active and all(edge.intersection(blocks) for edge in active) and
             b["prior_covered_prefix"] is None and b["live"]==b["original"],
             "live allocation not covered")
        used.update(blocks)
        for span in [b["original"]]+[o["span"] for o in b["orientations"]]:
            first,last=span["first"],span["last"]
            need(lo<=E*first<=E*last<=hi and E*first%32==key[1] and
                 E*first%3**19==w["e_phase"][1] and last-first==stride*(span["count"]-1),
                 "wrong original inclusive interval")
        hist=dict(b["residue_histograms"]["223"])
        need(sum(hist.values())==b["counts"][-2] and
             sum(hist.get(r,0) for r in gates)==b["counts"][-1],"wrong existing mod-223 histogram")
        M=prod(stocks[i] for i in blocks)
        P=int(b["product_residue_hex"],16)
        need(0<=P<M and gcd(P,M)==b["product_gcd"]==1 and not b["stock_nonunits"],
             "wrong exact unit product")
        products[blocks]=products[blocks]*P%M
        count[blocks]+=b["counts"][-1]
        bands[blocks]+=1
    q,r=divmod(N,E)
    union=prod(stocks[i] for i in used)
    record=next(y for y in x["stock_provenance"]["windows"] if y["key"]==w["key"])
    need(r==0 and gcd(E,union)==1 and q%union==0 and
         integer_hash(union)==record["union_sha256"],"wrong exact original N/E ownership")
    for g in w["groups"]:
        blocks=tuple(g["blocks"])
        M=prod(stocks[i] for i in blocks)
        need(int(g["product_residue_hex"],16)==products.pop(blocks) and
             g["product_gcd"]==1 and integer_hash(M)==g["modulus_sha256"] and
             count[blocks]==g["candidates"] and bands[blocks]==g["bands"],
             "wrong allocation group product")
    need(not products and sum(count.values())==test_count,"wrong total group counts")


def verify_deletions(x,stocks):
    for c in (x["cover_negative"],x["multiblock_negative"]):
        w=next(row for row in x["windows"] if row["key"]==c["key"])
        b=next(band for band in w["live_bands"] if band["r"]==c["r"])
        active=[o["edge"] for o in b["orientations"] if not o["prior_cover"]]
        need(c["valid"]==b["cover"]["blocks"] and all(set(e).intersection(c["valid"]) for e in active),
             "wrong original cover control")
        for t in c["tests"]:
            bad=tuple(sorted(t["mutant"]))
            d=t["deleted"]
            missing=sorted({tuple(e) for e in active if set(e).isdisjoint(bad)})
            need(d in c["valid"] and d not in bad and missing and
                 missing==list(map(tuple,t["missing"])) and
                 c["omitted_stock_sha256"][str(d)]==integer_hash(stocks[d]),
                 "stock deletion did not expose original allocations")
        if "substitute_stock_sha256" in c:
            substitute,=c["tests"][0]["mutant"]
            need(c["substitute_stock_sha256"]==integer_hash(stocks[substitute]),
                 "unverified authentic substitute")


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    args=parser.parse_args()
    book=loads((HERE/"projection_digests.json").read_bytes())
    receipt=pinned(HERE/"receipt.json",book["collective_receipt_sha256"])
    x=loads(receipt)
    stocks={i:int(h,16) for i,h in loads(pinned(args.inputs/"stocks.json",STOCKS))}
    source=args.inputs/"singleton-replay.py"
    pinned(source,N_SOURCE)
    N=run_path(str(source))["original_N"]()
    need(x["source_commit"]==HEAD and integer_hash(N)==x["original_N_sha256"] and
         [tuple(w["key"]) for w in x["windows"]]==list(SHAPE) and
         x["stock_tests"]==23398 and x["open_after"]==6 and x["gate_budget"]["prime"] is None,
         "wrong source, budget or closure scope")
    prior=x["ledger_fold"]["new_keys_sha256"]
    fields=("source_commit","phase","original_height","original_N_sha256","stride","engine_source_sha256")
    common={k:x[k] for k in fields}
    common.update(collective_receipt_sha256=digest(receipt),input_ledger_sha256=prior)
    results=[]
    for w in x["windows"]:
        verify_window(w,x,stocks,N)
        sha=digest(encode(dict(common,window=w)))
        results.append(dict(key=w["key"],sha256=sha))
        print(w["key"],sha)
    need(results==book["projections"],"wrong independent signed digest")
    verify_deletions(x,stocks)
    print("verified signed projections, actual stock ownership, unit folds and original deletion controls")


if __name__=="__main__":
    main()
