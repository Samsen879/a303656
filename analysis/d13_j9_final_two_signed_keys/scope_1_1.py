#!/usr/bin/env python3
"""Original (1,1) geometry, stock ownership and exact pre-tail wheel budget."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
KEY=(1,1)


def need(ok,message):
    if not ok:
        raise ValueError(message)


def check(path,pin):
    raw=path.read_bytes()
    need(sha256(raw).hexdigest()==pin,f"wrong native input: {path}")
    return raw


def module(path,pin):
    check(path,pin)
    return run_path(str(path))


def ihash(n):
    return sha256(format(n,"x").encode()).hexdigest()


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--archive",type=Path,default=ROOT/"D13_j9_next166753_sparse")
    p.add_argument("--receiver",type=Path,default=ROOT/"D13_j9_951473_two_gates/replay.py")
    a=p.parse_args()
    r=a.inputs
    scope=module(r/"scope-replay.py","811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7")
    ar=module(r/"singleton-replay.py","4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386")
    # The archived scope also authenticates the signed native projection and stocks.
    prove=module(r/"shortlist-replay.py","67d64c84cce0d518d5f9e48c08391e34f2b75a9db8842e2f81037638ae6bec19")
    receiver=module(a.receiver,"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    proj,F,floor,el,eu,floors,h30,h31,lanes=scope["authenticate"](r)
    g,H,N,A,sigma,tags=receiver["receiver"](r,scope)
    need(N==ar["original_N"]() and N%F==0 and gcd(F,17*97)==1,
         "wrong original denominator")
    native=module(ROOT/"D13_j9_post3056_input_cover/replay.py",
                  "1797ae464d57e382e6055640a80a964e43e917755bfcb80203eb671827b3adeb")
    meta=next(w for w in loads(check(a.archive/"receipt.json",
          "5c57979fd13c1ff32ec3049aad2b207d248c207f7d663a62e45132b00bcd5244"))["scope_map"]
              if tuple(w["key"])==KEY)
    window=next(w for w in proj["windows"] if (w["s"],w["phase"])==KEY)
    rules=scope["compatible_rules"](floors)
    live,dead,physical,phase,signature=native["geometry"](
        KEY,window,proj,F,(el,eu),rules,(floors,h30,h31,lanes),scope,prove,meta,
    )
    need(len(live)==8 and not dead and phase==(1,390121420),"wrong original signed scope")
    stocks={i:int(x,16) for i,x in loads(check(r/"stocks.json",
          "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa"))}
    gates=dict(loads(check(r/"signed-route.json",
          "761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551"))["gate_data"])
    plan=prove["wheel_plan"](ar,gates,1,F)
    m,X,q,Y=plan
    D=native["D"]
    P=m*q
    full_count=len(X)*len(Y)
    need((P,full_count)==(239835013864787,3892838400),"wrong native base wheel")
    allowed17=set(receiver["allowed"](receiver["unit_gate"](F,17,(g,H,N,A,sigma)),17))
    owned=set()
    bands=[]
    for b in live:
        active=[o for o in b["orientations"] if not o["prior_cover"]]
        need(active and all(31 in o["edge"] for o in active),"lost mandatory real block 31")
        for o in b["orientations"]:
            owned.update(o["edge"])
            owned.update(o["prior_cover"])
        lo,hi,n=(b["live"][k] for k in ("first","last","count"))
        extra=n-P
        need(0<extra<P and hi==lo+D*(n-1) and lo%17 in allowed17 and
             lo%19 in gates[19] and (F*lo%32,F*lo%3**19)==phase,"wrong two-piece signed band")
        seam=lo+D*P
        need(lo+D*(P-1)+D==seam and seam+D*(extra-1)==hi,
             "window partition gap or overlap")
        left,x,right,y=prove["shift_wheels"](plan,seam)
        tail=prove["count_join"](left,x,right,y,extra)
        need(tail==prove["count_join"](right,y,left,x,extra),"different opposite tail count")
        bands.append(dict(r=b["r"],addresses=n,
                          active_edges=sorted({tuple(o["edge"]) for o in active}),
                          first_chunk=dict(first=lo,last=seam-D,length=P,base_visits=full_count),
                          tail=dict(first=seam,last=hi,length=extra,base_visits=tail)))
    inventory=prod(stocks[j] for j in owned)
    need(owned=={30,31,33} and gcd(F,inventory)==1 and (N//F)%inventory==0,
         "original stock union does not divide N/F")
    stock31=stocks[31]
    need(pow(3,5168,stock31)==1 and
         all(gcd(pow(3,5168//r,stock31)-1,stock31)==1 for r in (2,17,19)),
         "native block 31 order differs")
    volume=sum(b["addresses"] for b in bands)
    visits=sum(b["first_chunk"]["base_visits"]+b["tail"]["base_visits"] for b in bands)
    result=dict(key=KEY,E=F,stock_tests_performed=0,e_phase=phase,u_inclusive=physical,
                depth17=0,allowed17=sorted(allowed17),receiver_tags=tags,
                stock_blocks=sorted(owned),cover_blocks=[31],
                cover31_sha256=ihash(stock31),stock_union_sha256=ihash(inventory),
                archive_N_sha256=ihash(N),stride=D,period=P,period_visits=full_count,
                bands=bands,addresses=volume,exact_base_visits=visits,
                exact_opposite_base_visits=2*visits,
                terminal_candidates=None)
    print(dumps(result,sort_keys=True,separators=(",",":")))


if __name__=="__main__":
    main()
