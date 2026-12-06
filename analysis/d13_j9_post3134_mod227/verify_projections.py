#!/usr/bin/env python3
"""Independent readback of signed bands, native depths and actual stock ownership."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
HEAD="0f81c20d82e22a3968e5248894e7a52bc52e26e3"
STOCKS="4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"
N_SOURCE="4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386"
SHAPES={(193,1):(112,142233226816912,142233226816912,0),
        (17,1):(19,273933425807570,331603620714427,1)}


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def ihash(n):
    return digest(format(n,"x").encode())


def encode(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def read(path,expected):
    raw=path.read_bytes()
    need(digest(raw)==expected,f"wrong byte pin: {path}")
    return raw


def window(w,result,N,stock,g,H):
    E=w["E"]
    s,key_sign=w["key"]
    needed,live_volume,full_volume,depth=SHAPES[(s,key_sign)]
    q,r=divmod(N,E)
    lo,hi=result["original_height"]
    d=result["stride"]
    e32,e3=w["e_phase"]
    need(r==0 and E%97 and E%17**depth==0 and E%17**(depth+1) and
         w["depth17"]==depth and (e32,e3)==(1,390121420) and
         w["u_inclusive"]==[-(-lo//E),hi//E],"wrong exact denominator, phase or height")
    p=17
    sq={u*u%p for u in range(p)}
    good=[]
    for u in range(1,p):
        if depth:
            T=(g*(q//p)*pow(u,-1,p)-13*H*(E//p)*u)%p
            pair=9,(1-T*T)%p
        else:
            T=(g*q*pow(u,-1,p)-13*H*E*u)%p
            pair=(9-T*T)%p,(-T*T)%p
        if all(a in sq for a in pair):
            good.append(u)
    need(good==w["allowed17"],"independent mod-17 branch failed")
    seen,owners=set(),set()
    group_bands,group_counts=Counter(),Counter()
    group_products=defaultdict(lambda:1)
    live_total=full_total=0
    for live,bands in ((True,w["live_bands"]),(False,w["inherited_bands"])):
        for b in bands:
            need(b["r"] not in seen,"duplicate exact band")
            seen.add(b["r"])
            spans=[b["original"]]+[edge["span"] for edge in b["orientations"]]
            for span in spans:
                first,last=span["first"],span["last"]
                need(lo<=E*first<=E*last<=hi and E*first%32==e32 and
                     E*first%3**19==e3 and last-first==d*(span["count"]-1),
                     "wrong original signed endpoints")
            full_total+=b["original"]["count"]
            active=[]
            for o in b["orientations"]:
                edge,prior=set(o["edge"]),set(o["prior_cover"])
                owners.update(edge|prior)
                if prior:
                    need(bool(edge&prior),"invalid prior orientation cover")
                else:
                    active.append(o)
            if not live:
                need(not active and b["prior_covered_prefix"]==b["original"],
                     "missing inherited orientation cover")
                continue
            blocks=tuple(b["cover"]["blocks"])
            owners.update(blocks)
            need(active and all(set(o["edge"]).intersection(blocks) for o in active),
                 "uncovered active orientation")
            live_span=b["live"]
            live_total+=live_span["count"]
            first=min(o["span"]["first"] for o in active)
            prefix=b["prior_covered_prefix"]
            need(first==live_span["first"] and b["original"]["last"]==live_span["last"] and
                 ((prefix is None and first==b["original"]["first"]) or
                  (prefix and prefix["first"]==b["original"]["first"] and
                   prefix["last"]+d==first and prefix["count"]+live_span["count"]==b["original"]["count"])),
                 "gap in the signed interval partition")
            for i,p in enumerate(result["policy"]["translated_unit_gates"],1):
                hist=dict(b["residue_histograms"][str(p)])
                allowed=w["unit_gates"][str(p)]
                need(sum(hist.values())==b["counts"][i] and
                     sum(hist.get(r,0) for r in allowed)==b["counts"][i+1],"wrong exact histogram")
            M=prod(stock[j] for j in blocks)
            P=int(b["product_residue_hex"],16)
            need(0<=P<M and gcd(P,M)==b["product_gcd"]==1 and not b["stock_nonunits"],
                 "invalid band unit product")
            group_products[blocks]=group_products[blocks]*P%M
            group_bands[blocks]+=1
            group_counts[blocks]+=b["counts"][-1]
    need(len(w["live_bands"])==needed and (live_total,full_total)==(live_volume,full_volume),
         "wrong actual live/inherited scope")
    used=prod(stock[j] for j in owners)
    owner=next(row for row in result["stock_provenance"]["windows"] if row["key"]==w["key"])
    need(q%used==0 and gcd(E,used)==1 and owner["union_sha256"]==ihash(used),
         "native stock product does not belong to N/E")
    for group in w["groups"]:
        blocks=tuple(group["blocks"])
        M=prod(stock[j] for j in blocks)
        need(group["bands"]==group_bands[blocks] and group["candidates"]==group_counts[blocks] and
             group["modulus_sha256"]==ihash(M) and group["product_gcd"]==1 and
             int(group["product_residue_hex"],16)==group_products.pop(blocks),
             "wrong unit product group")
    need(not group_products and sum(group_counts.values())==w["stock_tests"]==w["counts"][-1] and
         w["status"]=="signed_key_excluded","wrong completed signed key")


def check_cover(x,stock):
    for c in (x["cover_negative"],x["multiblock_negative"]):
        if c is None:
            continue
        row=next(w for w in x["windows"] if w["key"]==c["key"])
        band=next(b for b in row["live_bands"] if b["r"]==c["r"])
        edges={tuple(o["edge"]) for o in band["orientations"] if not o["prior_cover"]}
        need(c["valid"]==band["cover"]["blocks"],"wrong unaltered control")
        for t in c["tests"]:
            bad=set(t["mutant"])
            missing=sorted(e for e in edges if not bad.intersection(e))
            need(missing and list(map(list,missing))==t["missing"] and
                 c["omitted_stock_sha256"][str(t["deleted"])]==ihash(stock[t["deleted"]]),
                 "invalid genuine cover deletion")


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    a=p.parse_args()
    projections=loads((HERE/"projection_digests.json").read_bytes())
    pin=projections["collective_receipt_sha256"]
    raw=read(HERE/"receipt.json",pin)
    x=loads(raw)
    stock={i:int(h,16) for i,h in loads(read(a.inputs/"stocks.json",STOCKS))}
    source=a.inputs/"singleton-replay.py"
    read(source,N_SOURCE)
    N=run_path(str(source))["original_N"]()
    g=3**22610
    H,r=divmod((3**69768+1)//2,N)
    need(r==0 and N%17**2==0 and N%17**3 and ihash(N)==x["original_N_sha256"] and
         x["source_commit"]==HEAD and x["open_after"]==2 and
         [tuple(w["key"]) for w in x["windows"]]==list(SHAPES) and
         x["stock_tests"]==sum(w["stock_tests"] for w in x["windows"])<=30000,
         "wrong original replay scope")
    gate=x["gate_budget"]
    p=gate["prime"]
    if p:
        m,h,L,U=gate["receiver_constants"]
        A=(3**92378-g)//2
        sq={u*u%p for u in range(p)}
        allowed={e for e in range(1,p)
                 if all((C*e*e-(m-h*e*e)**2)%p in sq for C in (L,U))}
        need((m,h,(U-L)%p)==(g*N%p,13*H%p,52*A%p) and p<x["residual_floor"] and
             gate["baseline"]>30000 and allowed==set(gate["allowed_e"]) and
             all(w["E"]%p and {w["E"]*u%p for u in w["unit_gates"][str(p)]}==allowed
                 for w in x["windows"]),"wrong one-new-gate proof")
    fields=("source_commit","phase","original_height","original_N_sha256","stride")
    sig={key:x[key] for key in fields}
    sig.update(collective_receipt_sha256=pin,input_ledger_sha256=x["ledger_fold"]["new_keys_sha256"])
    observed=[]
    for w in x["windows"]:
        window(w,x,N,stock,g,H)
        h=digest(encode(dict(sig,window=w)))
        observed.append(dict(key=w["key"],sha256=h))
        print(w["key"],h)
    need(observed==projections["projections"],"wrong independently signed digests")
    check_cover(x,stock)
    print("verified signed scopes, exact depths, actual stock products and deletion controls")


if __name__=="__main__":
    main()
