#!/usr/bin/env python3
"""Grouped native terminal count and capped settlement for the final signed key."""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from itertools import product
from math import gcd, prod
from json import dumps, loads
from pathlib import Path
from runpy import run_path
from subprocess import run
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
KEY=(1,1)
CAP=30000
K=29*223
OLD=(29,53,43,59,67,71,73,97,223,173,227)
FIRST="6046b60fb66b3cbc93af6e6adf0c631c5f817261ec7bd50ff00b2c774448d7c6"


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def encode(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def ihash(n):
    return digest(format(n,"x").encode())


def read(path,expected):
    raw=path.read_bytes()
    need(digest(raw)==expected,f"wrong original byte pin: {path}")
    return raw


def mod(path,pin):
    read(path,pin)
    return run_path(str(path))


def projections(raw):
    result=loads(raw)
    pin=digest(raw)
    sig={k:result[k] for k in ("source_commit","phase","original_height","original_N_sha256","stride")}
    sig.update(collective_receipt_sha256=pin,input_ledger_sha256=result["ledger_fold"]["new_keys_sha256"])
    return dict(collective_receipt_sha256=pin,projections=[
        dict(key=w["key"],sha256=digest(encode(dict(sig,window=w)))) for w in result["windows"]])


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--prior-3144",type=Path,default=ROOT/"D13_j9_post4_frontier")
    p.add_argument("--count-only",action="store_true")
    a=p.parse_args()
    r=a.inputs
    settled=mod(HERE/"settle_17_17.py",'9f69c12376367f9086e7b353723260f83552320ec6103b3c0708a0d7bca24977')
    first=loads(read(HERE/"receipt_17_17.json",FIRST))
    original=loads(read(a.prior_3144/"receipt.json",settled["PIN"]))
    supplied=settled["published_fold"](original,dict(ordered_keys=[[17,17],[1,1]],
        ordered_keys_sha256=first["ledger_fold"]["new_keys_sha256"],local_predecessor_sha256=settled["PIN"]))
    need(supplied==first["ledger_fold"] and first["source_commit"]==settled["HEAD"] and
         first["stock_tests"]==6327 and first["open_after"]==1 and
         first["windows"][0]["status"]=="signed_key_excluded" and
         all(b["product_gcd"]==1 and not b["stock_nonunits"] for b in first["windows"][0]["live_bands"]),
         "wrong exact independently settled prefix")
    limit=CAP-first["stock_tests"]
    scope=mod(r/"scope-replay.py","811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7")
    short=mod(r/"shortlist-replay.py","67d64c84cce0d518d5f9e48c08391e34f2b75a9db8842e2f81037638ae6bec19")
    ar=mod(r/"singleton-replay.py","4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386")
    recv=mod(ROOT/"D13_j9_951473_two_gates"/"replay.py",
             "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    engine=mod(ROOT/"D13_j9_post3056_input_cover"/"replay.py",
               "1797ae464d57e382e6055640a80a964e43e917755bfcb80203eb671827b3adeb")
    select=mod(ROOT/"D13_j9_post3044_prime43"/"replay.py",
               "290d45a3ac252573fb12506df59d173288953dc94c130fbb9dd9863683120191")["select_gate"]
    budget=mod(ROOT/"D13_j9_post3117_stock"/"replay.py",
               "bda51e6363bc17065b25f25eb8255dd85e8c04092151f1b74f77bf9f96aeb394")
    read(HERE/"terminal_join.cpp","8ffee6d59289b1ca6143b1af28bf1f0d3da6929d7f0e036c5929f899d3f4cf74")
    geo=loads(read(HERE/"scope_1_1.json","574db729dfa956e329e356048e122371c35da6167dbba066203e2a6e28557d50"))
    groups=loads(read(HERE/"join_29_223_1_1.json","ad631714eff979d1815f0d59abd1aad26fbdff7120720c8641d9439566b9fbc9"))
    proj,E,floor,el,eu,floors,h30,h31,lanes=scope["authenticate"](r)
    *native,tags=recv["receiver"](r,scope)
    g,H,N,A,L=native
    need(N==ar["original_N"]() and N%E==0 and E==geo["E"] and tags==first["receiver_tags"] and
         ihash(N)==first["original_N_sha256"],"wrong original native quotient")
    meta=next(x for x in loads(read(ROOT/"D13_j9_next166753_sparse"/"receipt.json",
              "5c57979fd13c1ff32ec3049aad2b207d248c207f7d663a62e45132b00bcd5244"))["scope_map"]
              if tuple(x["key"])==KEY)
    win=next(w for w in proj["windows"] if (w["s"],w["phase"])==KEY)
    rules=scope["compatible_rules"](floors)
    live,dead,physical,phase,signature=engine["geometry"](
        KEY,win,proj,E,(el,eu),rules,(floors,h30,h31,lanes),scope,short,meta)
    need(len(live)==8 and not dead and phase==tuple(geo["e_phase"]) and
         sum(b["live"]["count"] for b in live)==geo["addresses"],"wrong exact signed terminal scope")
    stock={i:int(h,16) for i,h in loads(read(r/"stocks.json",
        "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"))}
    inherited=dict(loads(read(r/"signed-route.json",
        "761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551"))["gate_data"])
    allowed17=recv["allowed"](recv["unit_gate"](E,17,native),17)
    need(sorted(allowed17)==geo["allowed17"] and E%17,"wrong unit depth at 17")
    gates={p:set(inherited[p]) for p in (7,13)}
    for p in OLD:
        _,good,translated=select(p,[E],set(inherited),native,floor)
        gates[p]=translated[E]
        need(gates[p]==recv["allowed"](recv["unit_gate"](E,p,native),p),"old gate table differs")
    order=tuple(sorted((p for p in gates if p not in (29,223)),key=lambda p:(len(gates[p])/p,p)))
    plan=short["wheel_plan"](ar,inherited,1,E)
    D=geo["stride"]
    needed=[29,223]
    crt=[K//p*pow(K//p,-1,p) for p in needed]
    independent=[]

    def visit(first,n,control=False):
        m,X,q,Y=short["shift_wheels"](plan,first)
        values=lambda p:sorted((u-first)*pow(D,-1,p)%p for u in gates[p])
        targets=sorted(sum(x*c for x,c in zip(t,crt))%K for t in product(*(values(p) for p in needed)))
        left=" ".join(map(str,X))
        right=" ".join(map(str,Y))
        head=(m,q,n,pow(m,-1,q),pow(q,-1,m),K,pow(m,-1,K),pow(q,-1,K),
              len(targets),len(X),len(Y),len(order))
        inp=" ".join(map(str,head))+"\n"+" ".join(map(str,targets))+f"\n{left}\n{right}\n"
        for p in order:
            keep=set(values(p))
            inp+=f"{p} "+("".join("1" if j in keep else "0" for j in range(p)))+"\n"
        raw,grouped,indices=loads(run([str(HERE/"terminal_join")],input=inp,text=True,
                                     capture_output=True,check=True).stdout)
        if control:
            head=(m,q,n,pow(m,-1,q),pow(q,-1,m),len(X),len(Y),len(gates))
            ref=" ".join(map(str,head))+"\n"
            for p in (7,13)+OLD:
                ref+=f"{p} {first%p} {D%p} "+"".join("1" if j in gates[p] else "0" for j in range(p))+"\n"
            ref+=f"{left}\n{right}\n"
            counts,_,check,_=loads(run([str(a.prior_3144.resolve()/"census")],input=ref,text=True,
                                      capture_output=True,check=True).stdout)
            need(raw==counts[0] and indices==check,"independent exact control differs")
            independent.append(dict(first=first,count=n,base=raw,group=grouped,
                                    terminal=len(indices),index_sha256=digest(encode(indices))))
        return raw,grouped,indices

    terminal={}
    raw_records=[]
    owners=set()
    for b,phys,counts in zip(live,geo["bands"],groups["bands"],strict=True):
        need(b["r"]==phys["r"]==counts["r"] and b["live"]["first"]==phys["first_chunk"]["first"] and
             b["live"]["last"]==phys["tail"]["last"],"geometry left the original bands")
        initial=b["live"]["first"]
        need(initial%17 in allowed17 and initial%19 in inherited[19],"wrong original fixed gates")
        for o in b["orientations"]:
            owners.update(o["edge"])
            owners.update(o["prior_cover"])
        active=[o for o in b["orientations"] if not o["prior_cover"]]
        need(active and all(31 in o["edge"] for o in active),"wrong real stock ownership")
        b["cover"]=dict(blocks=(31,))
        indices=[]
        offset=0
        for name in ("first_chunk","tail"):
            part=phys[name]
            start,n=part["first"],part["length"]
            need(start==initial+D*offset and part["last"]==start+D*(n-1),"missing exact part seam")
            if b["r"]==20:
                visit(start,50_000_000,True)
                visit(part["last"]-D*(50_000_000-1),50_000_000,True)
            raw,grouped,tail=visit(start,n)
            need((raw,grouped)==(part["base_visits"],counts[name]) and
                 all(0<=i<n and all((start+D*i)%p in keep for p,keep in gates.items()) for i in tail),
                 "incorrect exact part candidate stream")
            raw_records.append(dict(r=b["r"],part=name,first=start,last=part["last"],length=n,
                                    base=raw,group=grouped,terminal=len(tail),
                                    index_sha256=digest(encode(tail))))
            indices.extend(offset+i for i in tail)
            offset+=n
            print(f"checked band {b['r']} {name}: {len(tail)} old-gate candidates",file=sys.stderr,flush=True)
        need(offset==b["live"]["count"] and indices==sorted(set(indices)),"wrong exact terminal merge")
        terminal[b["r"]]=indices
    cache=encode(dict(chunks=raw_records,indices=sorted(terminal.items()),
                      independent_controls=independent,terminal_order=order))
    (HERE/"terminal_checkpoint_1_1.json").write_bytes(cache)
    union=prod(stock[i] for i in owners)
    need(owners=={30,31,33} and (N//E)%union==0 and gcd(E,union)==1 and
         ihash(union)==geo["stock_union_sha256"],"wrong entire original N/E stock union")
    baseline=sum(len(v) for v in terminal.values())
    row=dict(key=KEY,E=E,e_phase=phase,u_inclusive=physical,depth17=0,allowed17=sorted(allowed17),
             unit_gates={p:sorted(gates[p]) for p in OLD},original_allocation_signature=signature,
             counts=[baseline],live_bands=live,inherited_bands=dead,status="counted_only",groups=[])
    result=dict(source_commit=first["source_commit"],phase=9,initially_open=1,
                policy=dict(source_commit=first["source_commit"],max_stock_tests=limit,
                            translated_unit_gates=list(OLD)),
                original_height=[el,eu],original_N_sha256=ihash(N),residual_floor=floor,stride=D,
                windows=[row],prior_17_17_sha256=FIRST,terminal_chunks=raw_records,
                independent_controls=independent,terminal_order=order,terminal_checkpoint_sha256=digest(cache),
                stock_provenance=dict(blocks=sorted(owners),cover=[31],union_sha256=ihash(union)))
    choose=budget["choose_gate"]
    choose.__globals__["CAP"]=limit
    p,table,accepted,translated,prev=choose(result,native,select,r)
    need(prev==baseline,"wrong exact baseline before single-gate choice")
    retained={}
    for b in live:
        ix=terminal[b["r"]]
        start=b["live"]["first"]
        b["old_index_sha256"]=digest(encode(ix))
        b["counts"]=[len(ix)]
        if p:
            from collections import Counter
            hist=Counter((start+D*i)%p for i in ix)
            checked=[i for i in ix if (start+D*i)%p in translated[E]]
            need(sum(hist.values())==len(ix) and
                 sum(n for res,n in hist.items() if E*res%p in accepted)==len(checked),
                 "exact new histogram differs")
            b["new_gate_histogram"]=sorted(hist.items())
            b["counts"].append(len(checked))
            ix=checked
        b["index_sha256"]=digest(encode(ix))
        retained[b["r"]]=[(i,start+D*i) for i in ix]
    total=sum(map(len,retained.values()))
    if p:
        result["policy"]["translated_unit_gates"].append(p)
        row["unit_gates"][p]=sorted(translated[E])
        row["counts"].append(total)
    row["groups"]=[dict(blocks=(31,),bands=8,addresses=geo["addresses"],candidates=total)]
    gate=dict(prime=p,baseline=baseline,candidates=total,remaining_budget=limit)
    if p:
        gate.update(allowed_e=sorted(accepted),receiver_constants=[g*N%p,13*H%p,L%p,(L+52*A)%p])
    result["gate_budget"]=gate
    result["admitted"]=total
    if a.count_only or total>limit:
        result["status"]="counted_only" if total<=limit else "over_budget"
        result["stock_tests_performed"]=0
        print(encode(result).decode(),end="")
        return
    clean=deepcopy(result)
    out=engine["stock_tests"](result,{KEY:retained},native,stock,False)
    if all(not b["stock_nonunits"] for b in out["windows"][0]["live_bands"]):
        other=engine["stock_tests"](clean,{KEY:retained},native,stock,True)
        need(encode(other)==encode(out),"different independently accumulated block-31 product")
    print(encode(out).decode(),end="")


if __name__=="__main__":
    main()
