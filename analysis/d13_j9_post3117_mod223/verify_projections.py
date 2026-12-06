#!/usr/bin/env python3
"""Verify compact signed projections, real stock ownership, and product folds."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
EXPECTED = "d74a3e5ee9bb9f223443ed4cbd6378dfde85c309f85ddf341ead5618effb4cc0"
STOCKS = "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
DIVIDEND_SOURCE = "4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386"
SHAPE = {(769,17):(21,0,15468,2993),(289,17):(17,4,33349,6407)}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def ihash(n):
    return digest(format(n,"x").encode())


def encode(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def pinned(path,h):
    raw=path.read_bytes()
    need(digest(raw)==h,f"wrong byte pin: {path}")
    return raw


def verify_window(w,result,stocks,N,allowed):
    M=stocks[31]
    E=w["E"]
    lo,hi=result["original_height"]
    step=result["stride"]
    e32,e3=w["e_phase"]
    key=tuple(w["key"])
    live_n,inherited_n,old_count,new_count=SHAPE[key]
    need(len(w["live_bands"])==live_n and len(w["inherited_bands"])==inherited_n and
         w["counts"][-2:]==[old_count,new_count] and w["stock_tests"]==new_count and
         w["status"]=="signed_key_excluded" and not w["unresolved"] and e32==key[1],
         "wrong signed band or count scope")
    seen=set()
    used=set()
    folded=1
    counts=[0,0]
    for live,bands in ((True,w["live_bands"]),(False,w["inherited_bands"])):
        for b in bands:
            need(b["r"] not in seen,"repeated signed band")
            seen.add(b["r"])
            for span in [b["original"]]+[o["span"] for o in b["orientations"]]:
                first,last=span["first"],span["last"]
                need(lo<=E*first<=E*last<=hi and E*first%32==e32 and
                     E*first%3**19==e3 and last-first==step*(span["count"]-1),
                     "wrong signed inclusive endpoints")
            active=[]
            for orientation in b["orientations"]:
                edge=set(orientation["edge"])
                prior=set(orientation["prior_cover"])
                used.update(edge|prior)
                if prior:
                    need(edge&prior,"inherited allocation misses earlier stock")
                else:
                    active.append(edge)
            if live:
                need(b["live"]==b["original"] and b["prior_covered_prefix"] is None and
                     b["cover"]["blocks"]==[31] and active and all(31 in edge for edge in active),
                     "lost mandatory block 31")
                hist=dict(b["residue_histograms"]["223"])
                old=sum(hist.values())
                new=sum(n for r,n in hist.items() if E*r%223 in allowed)
                need([old,new]==b["counts"][-2:],"wrong translated histogram")
                counts[0]+=old
                counts[1]+=new
                value=int(b["product_residue_hex"],16)
                need(0<=value<M and gcd(value,M)==b["product_gcd"]==1 and
                     not b["stock_nonunits"],"nonunit or invalid product")
                folded=folded*value%M
            else:
                need(not active and b["prior_covered_prefix"]==b["original"],
                     "uncovered inherited band")
    owner=next(x for x in result["stock_provenance"]["windows"] if x["key"]==w["key"])
    union=prod(stocks[i] for i in used)
    q,r=divmod(N,E)
    need(r==0 and q%union==0 and gcd(E,union)==1 and E%223 and
         ihash(union)==owner["union_sha256"] and owner["current_cover_blocks"]==[31],
         "native stock does not belong to original N/E")
    group,=w["groups"]
    need(group["blocks"]==[31] and group["bands"]==live_n and
         group["candidates"]==new_count and counts==[old_count,new_count] and
         group["modulus_sha256"]==ihash(M) and
         int(group["product_residue_hex"],16)==folded and group["product_gcd"]==1,
         "combined stock product does not replay")


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    args=parser.parse_args()
    raw=pinned(HERE/"receipt.json",EXPECTED)
    result=loads(raw)
    book=loads((HERE/"projection_digests.json").read_bytes())
    need(book["collective_receipt_sha256"]==EXPECTED,"wrong combined receipt pin")
    stocks={i:int(h,16) for i,h in loads(pinned(args.inputs/"stocks.json",STOCKS))}
    source=args.inputs/"singleton-replay.py"
    pinned(source,DIVIDEND_SOURCE)
    N=run_path(str(source))["original_N"]()
    need(ihash(N)==result["original_N_sha256"] and
         [tuple(w["key"]) for w in result["windows"]]==list(SHAPE) and
         result["stock_tests"]==9400 and result["open_after"]==8,"wrong original scope")
    trial=result["gate_budget"]
    p=223
    m,h,L,U=trial["receiver_constants"]
    qr={i*i%p for i in range(p)}
    allowed={e for e in range(1,p) if all((c-(m*pow(e,-1,p)-h*e)**2)%p in qr for c in (L,U))}
    need(trial["prime"]==p and p<result["residual_floor"] and len(allowed)==42 and
         allowed==set(trial["allowed_e"]),"wrong original receiver gate")
    fields=("source_commit","phase","original_height","original_N_sha256","stride","engine_source_sha256")
    common={k:result[k] for k in fields}
    common.update(input_ledger_sha256=result["ledger_fold"]["new_keys_sha256"],
                  collective_receipt_sha256=EXPECTED)
    actual=[]
    for w in result["windows"]:
        verify_window(w,result,stocks,N,allowed)
        sha=digest(encode(dict(common,window=w)))
        actual.append(dict(key=w["key"],sha256=sha))
        print(w["key"],sha)
    need(actual==book["projections"],"signed projection digest differs")
    mark=result["cover_negative"]
    bad,=mark["tests"]
    band=next(b for b in result["windows"][0]["live_bands"] if b["r"]==mark["r"])
    missing=sorted({tuple(o["edge"]) for o in band["orientations"]
                    if not o["prior_cover"] and set(o["edge"]).isdisjoint(bad["mutant"])})
    need(mark["key"]==[769,17] and mark["valid"]==[31] and bad["mutant"]==[29] and
         bad["deleted"]==31 and (31,) in missing and missing==list(map(tuple,bad["missing"])) and
         mark["omitted_stock_sha256"]["31"]==ihash(stocks[31]) and
         mark["substitute_stock_sha256"]==ihash(stocks[29]),"invalid actual stock substitution control")
    print("both signed projections, exact stock ownership, folds and substitution control verified")


if __name__=="__main__":
    main()
