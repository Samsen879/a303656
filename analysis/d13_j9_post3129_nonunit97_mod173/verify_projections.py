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
HEAD="3ae033376562b42efa9d9826fa65db3a4591904d"
STOCKS="4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
N_SOURCE="4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386"
SIGNS={(97,1):390121420,(97,17):772140047}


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
    E=w["E"]
    lo,hi=x["original_height"]
    stride=x["stride"]
    gate_order=x["policy"]["translated_unit_gates"]
    n=21
    test_count=w["counts"][-1]
    need(not w["inherited_bands"] and len(w["live_bands"])==n and w["depth17"]==0 and
         w["stock_tests"]==test_count and
         not w["unresolved"] and w["status"]=="signed_key_excluded","wrong signed shape")
    need(E%17 and E==x["nonunit97"]["E"] and E%97==0 and E%97**2 and
         w["e_phase"]==[key[1],SIGNS[key]] and w["u_inclusive"]==[-(-lo//E),hi//E],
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
        need(blocks==(31,) and active and all(31 in edge for edge in active) and
             b["prior_covered_prefix"] is None and b["live"]==b["original"],
             "live allocation not covered")
        used.update(blocks)
        for span in [b["original"]]+[o["span"] for o in b["orientations"]]:
            first,last=span["first"],span["last"]
            need(lo<=E*first<=E*last<=hi and E*first%32==key[1] and
                 E*first%3**19==w["e_phase"][1] and last-first==stride*(span["count"]-1),
                 "wrong original inclusive interval")
        for step,p in enumerate(gate_order,1):
            hist=dict(b["residue_histograms"][str(p)])
            gates=w["unit_gates"][str(p)]
            need(sum(hist.values())==b["counts"][step] and
                 sum(hist.get(r,0) for r in gates)==b["counts"][step+1],
                 "wrong exact band histogram")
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
    for c in (x["cover_negative"],):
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
    tests=x["stock_tests"]
    gate=x["gate_budget"]
    old=[29,53,43,59,67,71,73,97,223]
    order=old+([gate["prime"]] if gate["prime"] else [])
    need(x["source_commit"]==HEAD and integer_hash(N)==x["original_N_sha256"] and
         [tuple(w["key"]) for w in x["windows"]]==list(SIGNS) and
         0<tests==gate["candidates"]<=30000 and x["open_after"]==4 and
         x["policy"]["translated_unit_gates"]==order and x["policy"]["nonunit_gates"]==[97],
         "wrong source, budget or closure scope")
    nonunit=x["nonunit97"]
    E=nonunit["E"]
    q,r=divmod(N,E)
    p=97
    sq={u*u%p for u in range(p)}
    c=pow(3,22610,p)*q%p
    need(r==0 and N%p==0 and N%p**2 and c==11 and
         nonunit["trace_constants"]==[11,0,23,40],"wrong nonunit original quotient")
    allowed=[]
    for u in range(1,p):
        if all((C*u*u-c*c)%p in sq for C in (23,40)):
            allowed.append(u)
    need(allowed==nonunit["allowed_u"] and len(allowed)==20 and
         all(w["unit_gates"]["97"]==allowed for w in x["windows"]),
         "wrong cleared mod-97 table")
    negative=nonunit["negative"]
    e,u=negative["e"],negative["u"]
    rad=[(C-(c*pow(u,-1,p))**2)%p for C in (23,40)]
    w=next(row for row in x["windows"] if row["key"]==negative["key"])
    band=next(b for b in w["live_bands"] if b["r"]==negative["r"])
    need(e==E*u and u==band["live"]["first"]+x["stride"]*negative["index"] and
         0<=negative["index"]<band["live"]["count"] and u%p==2 and
         N%e==negative["N_mod_e"] and rad==negative["exact_radicals"] and
         any(r not in sq for r in rad) and all(r in sq for r in negative["wrong_unit_radicals"]),
         "incorrect real nonunit countercontrol")
    pp=173
    g=3**22610
    H,hrem=divmod((3**69768+1)//2,N)
    A=(3**92378-g)//2
    m,h,L,U=gate["receiver_constants"]
    need(gate["prime"]==pp and 0<pp<x["residual_floor"] and E%pp and
         hrem==0 and [m,h,L,U]==[70,158,113,61] and
         (m,h,(U-L)%pp)==(g*N%pp,13*H%pp,52*A%pp),
         "wrong new unit gate premises or known receiver constants")
    qrp={u*u%pp for u in range(pp)}
    allowed_e={e for e in range(1,pp)
               if all((C*e*e-(m-h*e*e)**2)%pp in qrp for C in (L,U))}
    need(len(allowed_e)==36 and allowed_e==set(gate["allowed_e"]) and
         all({E*u%pp for u in w["unit_gates"]["173"]}==allowed_e for w in x["windows"]) and
         [(w["counts"][-2],w["counts"][-1]) for w in x["windows"]]==[(23042,4793),(23068,4785)] and
         gate["baseline"]==46110 and tests==9578,"wrong independent new-gate counts")
    controls=x["native_census"]["python_controls"]
    need(len(controls)==2 and {E*item["u_mod32"]%32 for item in controls}=={1,17},
         "lost separate signed Python controls")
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
