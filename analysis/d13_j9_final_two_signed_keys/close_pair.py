#!/usr/bin/env python3
"""Read back the two exact signed results and build one scoped final receipt."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
HEAD="b3031fab2bbddced4ebc673fb05d6ef6567f410f"
FIRST="6046b60fb66b3cbc93af6e6adf0c631c5f817261ec7bd50ff00b2c774448d7c6"
PRIOR="129c92df28a566ff5a7d388d11a58309224e88c08af1c10421cb866c957c7cd9"


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def encode(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def ihash(n):
    return digest(format(n,"x").encode())


def read(path,pin):
    raw=path.read_bytes()
    need(digest(raw)==pin,f"wrong authenticated byte pin: {path}")
    return raw


def mod(path,pin):
    read(path,pin)
    return run_path(str(path))


def verify_last(last,inputs):
    scope=mod(inputs/"scope-replay.py","811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7")
    receiver=mod(ROOT/"D13_j9_951473_two_gates"/"replay.py",
                 "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    *native,_=receiver["receiver"](inputs,scope)
    g,H,N,A,L=native
    geo=loads(read(HERE/"scope_1_1.json","574db729dfa956e329e356048e122371c35da6167dbba066203e2a6e28557d50"))
    grouped=loads(read(HERE/"join_29_223_1_1.json",
                       "ad631714eff979d1815f0d59abd1aad26fbdff7120720c8641d9439566b9fbc9"))
    stocks={i:int(h,16) for i,h in loads(read(inputs/"stocks.json",
        "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"))}
    row,=last["windows"]
    E=row["E"]
    D=last["stride"]
    lo,hi=last["original_height"]
    q,r=divmod(N,E)
    need(ihash(N)==last["original_N_sha256"]==geo["archive_N_sha256"] and r==0 and E==geo["E"]
         and row["key"]==[1,1] and row["depth17"]==0 and row["e_phase"]==[1,390121420]
         and row["u_inclusive"]==[-(-lo//E),hi//E] and not row["inherited_bands"]
         and row["status"]=="signed_key_excluded" and not row["unresolved"],
         "wrong exact final original signed window")
    old=last["terminal_chunks"]
    checkpoint=loads(read(HERE/"terminal_checkpoint_1_1.json",last["terminal_checkpoint_sha256"]))
    old_indices=dict(checkpoint["indices"])
    need(checkpoint["chunks"]==old and checkpoint["independent_controls"]==last["independent_controls"] and
         len(old)==16 and len(old_indices)==len(row["live_bands"])==8,
         "wrong exact terminal partition size")
    route=dict(loads(read(inputs/"signed-route.json",
        "761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551"))["gate_data"])
    gates={p:set(keep) for p,keep in route.items() if p!=17}
    for key,values in row["unit_gates"].items():
        p=int(key)
        valid=receiver["allowed"](receiver["unit_gate"](E,p,native),p)
        need(set(values)==valid,"wrong independently decoded native mask")
        gates[p]=valid
    t17=receiver["allowed"](receiver["unit_gate"](E,17,native),17)
    need(t17==set(row["allowed17"]),"wrong independent unit mod-17 mask")
    all_base=all_retained=all_tests=0
    ownership=set()
    fold=1
    M=stocks[31]
    gate=last["gate_budget"]
    p=gate["prime"]
    if p:
        sq={x*x%p for x in range(p)}
        a,b,c,d=g*N%p,13*H%p,L%p,(L+52*A)%p
        accepted={e for e in range(1,p) if all((u*e*e-(a-b*e*e)**2)%p in sq for u in (c,d))}
        got={E*u%p for u in row["unit_gates"][str(p)]}
        need(gcd(p,E)==1 and p<last["residual_floor"] and accepted==got==set(gate["allowed_e"]) and
             [a,b,c,d]==gate["receiver_constants"],"wrong independent one-gate proof")
    for j,(band,scope_row,group) in enumerate(zip(row["live_bands"],geo["bands"],grouped["bands"],strict=True)):
        need(band["r"]==scope_row["r"]==group["r"] and band["cover"]["blocks"]==[31],
             "wrong actual block-31 band")
        count=length=0
        start=band["live"]["first"]
        ix=old_indices.pop(band["r"])
        need(ix==sorted(set(ix)) and digest(encode(ix))==band["old_index_sha256"],
             "wrong separately sealed old index vector")
        for c,name in zip(old[2*j:2*j+2],("first_chunk","tail"),strict=True):
            expected=scope_row[name]
            need(c["r"]==band["r"] and c["part"]==name and
                 all(c[k]==expected[k] for k in ("first","last","length")) and
                 c["first"]==start+D*length and c["last"]==c["first"]+D*(c["length"]-1) and
                 c["base"]==expected["base_visits"] and c["group"]==group[name],
                 "bad stitched terminal chunk")
            computed=[i-length for i in ix if length<=i<length+c["length"]]
            need(len(computed)==c["terminal"] and digest(encode(computed))==c["index_sha256"],
                 "wrong exact terminal chunk indices")
            length+=c["length"]
            count+=c["terminal"]
            all_base+=c["base"]
            all_retained+=c["group"]
        need(length==band["live"]["count"] and count==band["counts"][0]
             and E*start%32==1 and E*start%3**19==390121420
             and lo<=E*start<=E*band["live"]["last"]<=hi and
             band["live"]["last"]==start+D*(length-1),
             "wrong signed geometry or terminal accounting")
        if p:
            hist=dict(band["new_gate_histogram"])
            need(sum(hist.values())==count and
                 sum(n for u,n in hist.items() if E*u%p in accepted)==band["counts"][-1],
                 "wrong exact late-gate histogram")
        for o in band["orientations"]:
            need(31 in o["edge"] or o["prior_cover"],"missing mandatory live block")
            ownership.update(o["edge"])
            ownership.update(o["prior_cover"])
        P=int(band["product_residue_hex"],16)
        confirmed=1
        retained=[]
        for i in ix:
            u=start+D*i
            need(0<=i<length and u%17 in t17 and
                 all(u%q in keep for q,keep in gates.items() if q!=p),
                 "terminal readback violates an original gate")
            if not p or E*u%p in accepted:
                retained.append(i)
                confirmed=confirmed*u%M
        need(len(retained)==band["counts"][-1] and digest(encode(retained))==band["index_sha256"]
             and confirmed==P and gcd(P,M)==band["product_gcd"]==1 and not band["stock_nonunits"],
             "different actual independent last-key product")
        fold=fold*P%M
        all_tests+=band["counts"][-1]
    used=prod(stocks[i] for i in ownership)
    summary,=row["groups"]
    need(not old_indices and ownership=={30,31,33} and q%used==0 and gcd(E,used)==1 and ihash(used)==geo["stock_union_sha256"]
         and all_base==geo["exact_base_visits"] and all_retained==grouped["prefix_visits"] and
         sum(b["counts"][0] for b in row["live_bands"])==gate["baseline"] and
         all_tests==gate["candidates"]==last["stock_tests"]==row["stock_tests"]
         and sum(row["counts"][-1:])==all_tests
         and summary["blocks"]==[31] and summary["candidates"]==all_tests
         and summary["modulus_sha256"]==ihash(M) and summary["product_gcd"]==1
         and int(summary["product_residue_hex"],16)==fold,
         "wrong exact last-key ownership, count or product")
    return row


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--last-sha256",required=True)
    a=p.parse_args()
    first=loads(read(HERE/"receipt_17_17.json",FIRST))
    last=loads(read(HERE/"receipt_1_1.json",a.last_sha256))
    need(first["source_commit"]==last["source_commit"]==HEAD and
         first["ledger_fold"]["steps"][-1]["receipt_sha256"]==PRIOR and
         first["initially_open"]==2 and first["open_after"]==1 and
         last["initially_open"]==1 and last["open_after"]==0 and
         last["prior_17_17_sha256"]==FIRST and first["stock_tests"]==6327 and
         first["gate_budget"]["prime"] is None and
         0<=last["stock_tests"]<=30000-first["stock_tests"],"incomplete capped final signed scope")
    w=verify_last(last,a.inputs)
    first["windows"].append(w)
    first["stock_tests"]+=last["stock_tests"]
    first["admitted"]=first["stock_tests"]
    first["open_after"]=0
    first["policy"]["additional_gate_scope"]=[1,1] if last["gate_budget"]["prime"] else []
    first["gate_budget"]=dict(prime=last["gate_budget"]["prime"],
                              candidates=first["stock_tests"],combined_cap=30000,
                              per_key=[dict(key=first["windows"][0]["key"],before=6327,after=6327),
                                       dict(key=[1,1],before=last["gate_budget"]["baseline"],
                                            after=last["stock_tests"])])
    first["last_key_proof"]=dict(sha256=a.last_sha256,first_sha256=FIRST,
                                 exact_chunks=16,base_visits=31826154982,
                                 early_group_visits=2066951276,
                                 terminal_control_count=len(last["independent_controls"]),
                                 stock_provenance=last["stock_provenance"])
    print(encode(first).decode(),end="")


if __name__=="__main__":
    main()
