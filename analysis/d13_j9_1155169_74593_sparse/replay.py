#!/usr/bin/env python3
"""Replay two bounded original j=9 signed keys and a count-only control."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

COMMIT = "cb142b18c2ef21124aa16a7814f331f4ce094673"
PINS = {
    "3035-receipt.json": "5c57979fd13c1ff32ec3049aad2b207d248c207f7d663a62e45132b00bcd5244",
    "3038-receipt.json": "f211e4d1edda46e6a375e25cd65c1cea2729b64aa0620d2bacce49106450c0de",
    "3038-replay.py": "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b",
    "scope-replay.py": "811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7",
    "singleton-replay.py": "4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386",
    "shortlist-replay.py": "67d64c84cce0d518d5f9e48c08391e34f2b75a9db8842e2f81037638ae6bec19",
    "signed-route.json": "761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551",
}
CAP = 30000
THREE = 3**19
D = 32*323*THREE
EXPECTED = {
    (1155169,1):(0,48366,38272,13022,5962),
    (74593,17):(0,53563,42374,14676,6652),
    (693617,1):(1,80354,63644,21989,9905),
}
ADMITTED = tuple(EXPECTED)[:2]


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data):
    return sha256(data).hexdigest()


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def read(path,pin):
    raw = path.read_bytes()
    need(digest(raw)==pin,f"wrong input {path.name}")
    return raw


def valuation(n,p):
    d = 0
    while n%p==0:
        n //= p
        d += 1
    return d,n


def normalized_trace(E,u,p,power,native):
    """Trace modulo p**power for an actual stock product coprime to p."""
    g,H,N,_,_ = native
    d,E0 = valuation(E,p)
    n,N0 = valuation(N,p)
    need(u%p!=0 and d<=n,"nonunit stock product or p-adically impossible division")
    mod = p**power
    w = E0*u%mod
    return (g*p**(n-d)*N0*pow(w,-1,mod)-13*H*p**d*w)%mod


def gate17(old,E,native):
    """For the sampled unit and depth-one cases, check each exact residue twice."""
    p = 17
    A,sigma = native[3:]
    d,_ = valuation(E,p)
    need(valuation(native[2],p)[0]==2 and d in {0,1},"wrong 17-adic stratum")
    table = {}
    for u in range(1,p):
        t = normalized_trace(E,u,p,3,native)
        lo = (sigma-t*t)%p
        if d==1:
            hi,r = divmod((sigma+52*A-t*t)%p**3,p*p)
            need(r==0,"uncancelled upper radicand at 17")
        else:
            hi = (sigma+52*A-t*t)%p
        table[u] = (lo,hi)
    check = old["unit_gate"](E,p,native) if d==0 else old["nonunit17"](E,native)
    need(table==check,"independent table for the 17-adic stratum disagrees")
    return d,table


def new_gate(old,E,p,native):
    table = old["unit_gate"](E,p,native)
    A,sigma = native[3:]
    for u,pair in table.items():
        t = normalized_trace(E,u,p,1,native)
        need(pair==((sigma-t*t)%p,(sigma+52*A-t*t)%p),
             f"independent valuation formula differs at {p}")
    return table


def prepare(root,prior_dir,last_dir):
    paths = {
        "3035-receipt.json":prior_dir/"receipt.json",
        "3038-receipt.json":last_dir/"receipt.json",
        "3038-replay.py":last_dir/"replay.py",
    }
    raw = {name:read(paths.get(name,root/name),pin) for name,pin in PINS.items()}
    prior,last = (loads(raw[n]) for n in ("3035-receipt.json","3038-receipt.json"))
    need(last["remaining_after_post3035"]==47 and last["stock_hits"]==0 and
         prior["selected"]["status"]=="signed_key_excluded" and
         all(w["status"]=="signed_key_excluded" for w in last["windows"]),
         "unsealed carry")
    closed = {tuple(prior["selected"]["key"]),*(tuple(w["key"]) for w in last["windows"])}
    ledger = [r for r in prior["scope_map"] if tuple(r["key"]) not in closed]
    ledger.sort(key=lambda r:(r["signed_addresses"],r["key"]))
    need(len(ledger)==47 and len({tuple(r["key"]) for r in ledger})==47 and
         tuple(tuple(r["key"]) for r in ledger[:3])==tuple(EXPECTED),
         "wrong original open ledger or three-key shortlist")
    scope,ar,mixed,old = (run_path(str(paths.get(name,root/name))) for name in
        ("scope-replay.py","singleton-replay.py","shortlist-replay.py","3038-replay.py"))
    projection,F,floor,el,eu,floors,h30,h31,lanes = scope["authenticate"](root)
    *native,tags = old["receiver"](root,scope)
    N = native[2]
    hN = digest(format(N,"x").encode())
    need(N==ar["original_N"]() and hN==last["original_N_sha256"] and
         last["original_height"]==[el,eu] and floor>89 and F*floor**3>eu,
         "height, receiver or residual prime floor differs")
    inherited = dict(loads(raw["signed-route.json"])["gate_data"])
    old["inherited_gates"](F,inherited,native)
    _,t17F = gate17(old,F,native)
    need(sorted(old["allowed"](t17F,17))==inherited[17],"wrong unit mod-17 source")
    windows = {(w["s"],w["phase"]):w for w in projection["windows"]}
    records = []
    selected = {}
    rules = scope["compatible_rules"](floors)
    for row in ledger[:3]:
        key = tuple(row["key"])
        s,sign = key
        E = F*s
        window = windows[key]
        live,removed = mixed["derive_bands"](window,projection,rules,(floors,h30,h31,lanes),
                                            F,el,eu,scope["oriented_hits"])
        edges = {tuple(z["edge"]) for b in live for z in b["orientations"]}
        signature = sorted({tuple(sorted(edge)) for edge in edges})
        need(sum(b["addresses"] for b in live)==row["signed_addresses"] and
             len(live)==row["bands"] and [list(sig) for sig in signature]==row["allocation_signature"],
             "wrong signed transferred geometry")
        need(all(31 in edge for edge in edges),"block 31 does not hit every allocation")
        L,U = window["physical"]
        root3 = projection["root"][str(sign)]*(1+3**18)%THREE
        d,t17 = gate17(old,E,native)
        mod17 = old["allowed"](t17,17)
        table = {p:new_gate(old,E,p,native) for p in (29,53)}
        extra = {p:old["allowed"](t,p) for p,t in table.items()}
        plan = mixed["wheel_plan"](ar,inherited,s,E)
        out,entries,controls = [],[],{}
        for band in live:
            a,n,r = (band[k] for k in ("first","addresses","r"))
            end = a+D*(n-1)
            need(0<n and L<=a<=end<=U<end+D and all(o["first"]==a for o in band["orientations"])
                 and E*a%32==sign and E*a%THREE==root3 and a%17 in mod17
                 and s*a%19 in inherited[19] and a%323==r,
                 "inconsistent signed band, cofactor phase or endpoint")
            if (31,31) in edges:
                need(a%32==17 and scope["ORDERS"][31]%16==0,"repeated block-31 prime not controlled")
            m,X,q,Y = mixed["shift_wheels"](plan,a)
            ids = sorted(ar["join"](m,X,q,Y,n))
            need(ids==sorted(ar["join"](q,Y,m,X,n)) and
                 len(ids)==len(set(ids))==mixed["count_join"](m,X,q,Y,n),
                 "opposite sparse CRT traversals differ")
            counted = [len(ids),0,0,0]
            accepted = []
            for i in ids:
                u = a+D*i
                if any(s*u%p not in inherited[p] for p in (7,13)):
                    continue
                counted[1] += 1
                if u%29 not in extra[29]:
                    mode = "reject29"
                else:
                    counted[2] += 1
                    if u%53 not in extra[53]:
                        mode = "reject53"
                    else:
                        counted[3] += 1
                        accepted.append(i)
                        entries.append((r,i,u))
                        mode = "pass_both"
                if mode not in controls:
                    controls[mode] = dict(u=u,e=E*u,residue=r,index=i,mod17=t17[u%17],
                        mod29=table[29].get(u%29),mod53=table[53].get(u%53),original_N_mod_e=N%(E*u))
            center = accepted[0]
            start,stop = max(0,center-256),min(n,center+256)
            direct = []
            for i in range(start,stop):
                u = a+D*i
                if (u%17 in mod17 and all(s*u%p in rs for p,rs in inherited.items() if p!=17)
                    and all(u%p in roots for p,roots in extra.items())):
                    direct.append(i)
            need(direct==[i for i in accepted if start<=i<stop],"direct signed control differs")
            out.append(dict(band=band,last=end,counts=counted,joined_sha256=digest(canonical(accepted)),
                            direct_control=dict(indices=[start,stop],passing=direct)))
        counts = tuple(map(sum,zip(*(b["counts"] for b in out))))
        need((d,*counts)==EXPECTED[key] and len(entries)==len({u for _,_,u in entries})==counts[-1]
             and set(controls)=={"reject29","reject53","pass_both"},"wrong exact count or controls")
        records.append(dict(key=key,E=E,v17_e=d,u_inclusive=[L,U],e_phase=[sign,root3],
            allocation_signature=signature,counts=counts,removed_bands=removed,bands=out,
            mod17_allowed=sorted(mod17),new_gates={p:sorted(a) for p,a in extra.items()},controls=controls,
            status="admitted" if key in ADMITTED else "count_only"))
        if key in ADMITTED:
            selected[key] = entries

    total = sum(len(ids) for ids in selected.values())
    need(tuple(selected)==ADMITTED and total==12614<=CAP,"stock batch not admitted")
    result = dict(source_commit=COMMIT,phase=9,initially_open=47,shortlist=records,
                  original_height=[el,eu],original_N_sha256=hN,stride=D,receiver_tags=tags,
                  scalar_cap=CAP,admitted=total)
    return result,selected,native


def verify_stock(root,result,selected,native):
    g,H,N,A,sigma = native
    el,eu = result["original_height"]
    stocks = {i:int(h,16) for i,h in loads((root/"stocks.json").read_bytes())}
    m = stocks[31]
    total_nonunits = 0
    for row in result["shortlist"]:
        key = row["key"]
        if key not in selected:
            continue
        E = row["E"]
        edges = row["allocation_signature"]
        sig = sorted({b for edge in edges for b in edge})
        union = prod(stocks[b] for b in sig)
        quotient,rem = divmod(N,E)
        need(rem==0 and gcd(E,union)==1 and quotient%union==0,"wrong original stock divisibility")
        need(all(gcd(stocks[b],union//stocks[b])==1 for b in sig),"overlapping stocks")
        L,U = row["u_inclusive"]
        sign,root3 = row["e_phase"]
        stream = sha256()
        product = 1
        nonunits,unresolved = [],[]
        for r,i,u in selected[key]:
            e = E*u
            need(L<=u<=U and el<=e<=eu and e%32==sign and e%THREE==root3
                 and u%17 in row["mod17_allowed"] and all(u%p in a for p,a in row["new_gates"].items()),
                 "terminal gcd input left its signed gate")
            hit = gcd(u,m)
            product = product*u%m
            stream.update(canonical([r,i,u,hit]))
            if hit==1:
                continue
            whole_stock = [list(edge) for edge in edges
                           if prod(stocks[b] for b in set(edge))%u==0]
            item = dict([("band_residue",r),("index",i),("u",u),("e",e),("block31_gcd",hit),
                         ("original_N_mod_e",N%e),("compatible_full_stocks",whole_stock)])
            if whole_stock:
                k,rem = divmod(N,e)
                need(rem==0,"stock divisor lost literal N/e")
                t = g*k-13*H*e
                values = [sigma-t*t,sigma+52*A-t*t]
                item["squares"] = [v>=0 and isqrt(v)**2==v for v in values]
                item["original_k_sha256"] = digest(format(k,"x").encode())
                if all(item["squares"]):
                    unresolved.append(item)
            nonunits.append(item)
        fold_gcd = gcd(product,m)
        need((fold_gcd==1)==(not nonunits),"block-31 product gcd and scalar stream disagree")
        total_nonunits += len(nonunits)
        row.update(stock_tests=len(selected[key]),stock_stream_sha256=stream.hexdigest(),
                   modular_product_sha256=digest(format(product,"x").encode()),product_gcd=fold_gcd,
                   stock_nonunits=nonunits,unresolved=unresolved,
                   status="open" if unresolved else "signed_key_excluded")
    result.update(stock_tests=result["admitted"],stock_nonunits=total_nonunits,
         block31_sha256=digest(format(m,"x").encode()),
         open_after=47-sum(w["status"]=="signed_key_excluded" for w in result["shortlist"]))
    return result


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--prior-3035",type=Path,required=True)
    p.add_argument("--prior-3038",type=Path,required=True)
    p.add_argument("--count-only",action="store_true")
    args = p.parse_args()
    result,selected,native = prepare(args.inputs,args.prior_3035,args.prior_3038)
    if not args.count_only:
        result = verify_stock(args.inputs,result,selected,native)
    print(canonical(result).decode(),end="")
