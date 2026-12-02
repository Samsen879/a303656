#!/usr/bin/env python3
"""Post-3033 bounded planning and exact closure of one original j=9 key."""
from argparse import ArgumentParser
from bisect import bisect_left
from hashlib import sha256
from io import BytesIO
from json import dumps, loads
from math import gcd
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

PINS={
    "two-sign-receipt.json":"3bb1d7144d3c5251519d99a929fa4b45ffba504c4f0b4ef95b41f1390215a01c",
    "shortlist-replay.py":"67d64c84cce0d518d5f9e48c08391e34f2b75a9db8842e2f81037638ae6bec19",
    "shortlist-receipt.json":"8673f0b44f5f343905233429c4ce115fffc6fe91e23e70ce6fcb0cc558cd34ee",
    "scope-replay.py":"811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7",
    "singleton-replay.py":"4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386",
    "signed-route.json":"761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551",
}
UPSTREAM="678122d17140f41790d4c2ba4cf21234da04596c"
P=32*323
Q=3**19
STEP=P*Q
CAP=30000
TARGET=(166753,17)
EXPECTED={(166753,17):(23929,18921),(951473,1):(25121,19960),(951473,17):(25296,20016)}


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def read(root,name):
    raw=(root/name).read_bytes()
    need(digest(raw)==PINS[name],f"wrong upstream file {name}")
    return raw


def ceil(n,d):
    return -((-n)//d)


def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)


def bind_receiver_17(root):
    # The outer order-cap archive is hashed by #3021's reader.
    with ZipFile(root/"order-caps.zip") as z:
        raw=z.read("D13_fixed_U_mixed_p2p3_low_complete.zip")
    with ZipFile(BytesIO(raw)) as z:
        raw=z.read("D13_fixed_U_interpolated_phases.zip")
    with ZipFile(BytesIO(raw)) as z:
        text=z.read("verify_fast_phases.py").decode()
    need("sigma%17==9 and (sigma+52*v['A'])%4913==289" in text,
         "original receiver congruences at 17 differ")


def gate17(E,N,H):
    """Return the two necessary residue tests at the actual denominator depth."""
    need(E%17==0 and E%4913!=0 and N%289==0 and N%4913!=0,"unexpected 17-adic depths")
    depth=2 if E%289==0 else 1
    c=pow(3,22610,17)*(N//289)%17
    reduced=E//(17**depth)
    all_values={}
    for u in range(1,17):
        w=reduced*u%17
        if depth==1:
            # Trace divisible by 17. Divide the upper radicand by 17^2.
            t=(c*pow(w,-1,17)-13*H*w)%17
            low,high=9,(1-t*t)%17
        else:
            # Full trace is a unit. Both squares are read mod 17.
            t=c*pow(w,-1,17)%17
            low,high=(9-t*t)%17,(-t*t)%17
        all_values[u]=(low,high)
    squares={i*i%17 for i in range(17)}
    allowed={u:v for u,v in all_values.items() if all(x in squares for x in v)}
    return dict(depth=depth,allowed=allowed,residues=all_values)


def legal_u(s,u,gates,rule):
    return u%17 in rule["allowed"] and all(s*u%p in values for p,values in gates.items() if p!=17)


def original_phase(e,sign,root):
    return e%32==sign and e%Q==root%Q


def run(root):
    for name in PINS:
        read(root,name)
    two=loads(read(root,"two-sign-receipt.json"))
    previous=loads(read(root,"shortlist-receipt.json"))
    need(all(w["status"]=="signed_key_excluded" for w in two["windows"])
         and previous["selected"]["status"]=="entire_signed_key_excluded","unsealed predecessor")
    closed={tuple(previous["key"]),*(tuple(w["key"]) for w in two["windows"])}
    need(len(closed)==3,"post-3033 ledger overlaps")
    remaining=[r for r in previous["open_key_map"] if tuple(r["key"]) not in closed]
    need(len(remaining)==50,"wrong 50-key scope")
    ordered=sorted(remaining,key=lambda r:(r["signed_addresses"],r["key"]))
    shortlist=ordered[:3]
    need([tuple(r["key"]) for r in shortlist]==list(EXPECTED),"wrong bounded shortlist")

    mixed=run_path(str(root/"shortlist-replay.py"))
    scope=run_path(str(root/"scope-replay.py"))
    ar=run_path(str(root/"singleton-replay.py"))
    projection,F,B,el,eu,floors,h30,h31,lanes=scope["authenticate"](root)
    gate_data=loads(read(root,"signed-route.json"))
    gates=dict(gate_data["gate_data"])
    N=ar["original_N"]()
    H=ar["cyclotomic3"](15504)*ar["exact"](ar["cyclotomic3"](139536),5302369)
    handoff=loads((root/"handoff.json").read_bytes())
    need(digest(format(N,"x").encode())==handoff["original_N_sha256"]
         and gate_data["route"]["key"]==[1,17],"wrong original N or base gate")
    bind_receiver_17(root)
    rules=scope["compatible_rules"](floors)
    plans={}
    aux={}
    records=[]
    for row in shortlist:
        key=tuple(row["key"])
        s,sign=key
        E=F*s
        if s not in plans:
            plans[s]=mixed["wheel_plan"](ar,gates,s,E)
        need(all(gcd(E,p)==1 for p in gates if p!=17),"another singular gate must be treated")
        rule=gate17(E,N,H)
        window=next(w for w in projection["windows"] if (w["s"],w["phase"])==key)
        live,removed=mixed["derive_bands"](window,projection,rules,(floors,h30,h31,lanes),
                                          F,el,eu,scope["oriented_hits"])
        need(sum(b["addresses"] for b in live)==row["signed_addresses"],"wrong signed AP sum")
        orientations=sorted({tuple(z["edge"]) for b in live for z in b["orientations"]})
        signature=[list(e) for e in sorted({tuple(sorted(o)) for o in orientations})]
        need(signature==row["allocation_signature"],"wrong actual allocation inventory")
        nine=final=0
        for band in live:
            a,n=band["first"],band["addresses"]
            need(a%17 in rule["allowed"] and STEP%323==0 and s*a%19 in gates[19],
                 "nonunit17 or unit19 band differs")
            band["original_mod17"]=dict(depth=rule["depth"],u_mod17=a%17,
                                        necessary_square_classes=rule["allowed"][a%17])
            m,L,q,R=mixed["shift_wheels"](plans[s],a)
            count=mixed["count_join"](m,L,q,R,n)
            band["nine_gate_count"]=count
            nine+=count
        need(nine==EXPECTED[key][0]<=CAP,"shortlist metadata count exceeds guard")
        # Counts only for the later gates. No stock is accessed here.
        for band in live:
            a,n=band["first"],band["addresses"]
            rows=ar["join"](*mixed["shift_wheels"](plans[s],a),n)
            count=sum(all(s*(a+STEP*i)%p in gates[p] for p in (7,13)) for i in rows)
            band["all_gate_count"]=count
            final+=count
        need(final==EXPECTED[key][1],"terminal gate count differs")
        records.append(dict(key=key,signed_addresses=row["signed_addresses"],v17_e=rule["depth"],
                            nine_gate_count=nine,all_gate_count=final,bands=live,removed_bands=removed))
        aux[key]=(window,rule,E)

    # Admit at most two of the bounded shortlist, smallest exact workload
    # first. The remaining two entries are count-only estimates.
    selected=[]
    remaining_cap=CAP
    for record in sorted(records,key=lambda r:(r["all_gate_count"],r["key"])):
        n=record["all_gate_count"]
        if len(selected)<2 and n<=remaining_cap:
            selected.append(record)
            remaining_cap-=n
    need([r["key"] for r in selected]==[TARGET] and sum(r["all_gate_count"] for r in selected)==18921,
         "bounded admission changed")
    chosen=selected[0]
    need(len(chosen["bands"])==1,"selected key is not the pinned single band")
    band=chosen["bands"][0]
    window,rule,E=aux[TARGET]
    s,sign=TARGET
    a,n=band["first"],band["addresses"]
    L,U=window["physical"]
    need(rule["depth"]==2 and [z["edge"] for z in band["orientations"]]==[(31,),(31,31)]
         and all(z["first"]==a for z in band["orientations"])
         and a%32==17 and a%9==5,"selected allocation or depth differs")
    # In a pair, equal primes would be a square mod 32, impossible at
    # 17 mod 32 for a block-31 prime (each p is 1 mod 16). Thus both
    # the singleton and pair require full u dividing the same stock.
    stocks=dict(loads((root/"stocks.json").read_bytes()))
    M=int(stocks[31],16)
    need(gate_data["stock31_sha256"]==digest(stocks[31].encode())
         and gcd(E,M)==1 and ar["exact"](N,E)%M==0,"original N or stock allocation differs")
    m,Ltab,q,Rtab=mixed["shift_wheels"](plans[s],a)
    forward=sorted(ar["join"](m,Ltab,q,Rtab,n))
    reverse=sorted(ar["join"](q,Rtab,m,Ltab,n))
    need(forward==reverse and len(forward)==len(set(forward))==23929,"opposite exact joins differ")
    ids=[i for i in forward if all(s*(a+STEP*i)%p in gates[p] for p in (7,13))]
    need(len(ids)==18921,"scalar work differs from its admitted count")
    residue=projection["root"][str(sign)]*(1+3**18)
    stream=sha256()
    nonunits=[]
    unresolved=[]
    for i in ids:
        u=a+STEP*i
        e=E*u
        need(L<=u<=U and el<=e<=eu and original_phase(e,sign,residue)
             and legal_u(s,u,gates,rule),"projected product lost its original signed gate")
        g=gcd(u,M)
        stream.update(canonical([i,g]))
        if g!=1:
            detail=dict(i=i,u=u,e=e,stock_gcd=g,exact_stock_divisor=g==u)
            nonunits.append(detail)
            if g==u:
                k=ar["exact"](N,e)
                unresolved.append(dict(**detail,k_sha256=digest(format(k,"x").encode()),
                                       pending="original prime allocation and both exact squares"))
    first_i=ids[0]
    first_u=a+STEP*first_i
    samples=[]
    for lo,hi in ((0,512),(first_i-256,first_i+256)):
        direct=[i for i in range(lo,hi) if legal_u(s,a+STEP*i,gates,rule)]
        need(direct==ids[bisect_left(ids,lo):bisect_left(ids,hi)],"direct control differs")
        samples.append(dict(indices=[lo,hi],passing=direct))

    # An original-height signed address in the wrong 17-adic class.
    r=crt(2,17,a%19,19)
    rr=crt(r,323,a%32,32)
    signed_u=crt(rr,P,a%Q,Q)
    negative=L+(signed_u-L)%STEP
    need(L<=negative<=U and original_phase(E*negative,sign,residue)
         and negative%17==2 and 2 not in rule["allowed"],"depth-two negative control differs")

    plan_map=[]
    by_key={r["key"]:r for r in records}
    for row in ordered:
        key=tuple(row["key"])
        record=by_key.get(key)
        mode="tested" if key==TARGET else "count_only" if record else (
            "metadata_only" if row["single_wheel_period"] else "beyond_one_wheel_period")
        plan_map.append(dict(key=key,mode=mode,signed_addresses=row["signed_addresses"],
                             bands=row["bands"],allocation_signature=row["allocation_signature"],
                             unit_gcd_cover=row["unit_gcd_cover"],
                             nine_gate_count=record["nine_gate_count"] if record else None,
                             scalar_count=record["all_gate_count"] if record else None))
    return dict(phase=9,source_commit=UPSTREAM,preexisting_open_count=50,scope_map=plan_map,
                shortlist=records,admitted=[TARGET],scalar_cap=CAP,scalar_tests=len(ids),
                unspent_scalar_budget=remaining_cap,stock_stream_sha256=stream.hexdigest(),
                original_N_sha256=handoff["original_N_sha256"],original_height=[el,eu],
                selected=dict(key=TARGET,denominator=E,AP_stride=STEP,candidate_index_sha256=digest(canonical(ids)),
                              original_v17=2,product_gcd_nonunits=nonunits,unresolved_products=unresolved,
                              status="signed_key_excluded" if not unresolved else "open_stock_products"),
                controls=dict(positive_projection=dict(i=first_i,u=first_u,e=E*first_u,
                                    square_classes_mod17=rule["allowed"][first_u%17],
                                    original_division_remainder=N%(E*first_u)),
                              original_height_17_negative=dict(u=negative,e=E*negative,
                                    square_classes_mod17=rule["residues"][negative%17]),
                              direct_samples=samples))


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--inputs",type=Path,required=True)
    args=parser.parse_args()
    print(canonical(run(args.inputs)).decode(),end="")

