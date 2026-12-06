#!/usr/bin/env python3
"""Check only the original j=9 keys (693617,1) and (279089,17)."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

COMMIT = "26fec61841e5412bdab24be36d6081d514874401"
RECEIPTS = {
    "3035":"5c57979fd13c1ff32ec3049aad2b207d248c207f7d663a62e45132b00bcd5244",
    "3038":"f211e4d1edda46e6a375e25cd65c1cea2729b64aa0620d2bacce49106450c0de",
    "3041":"5d5a6d4b67d34f23b02d1f52e29f3972f80b00c62af83e825955aea4f36542c1",
}
SOURCES = {
    "3038":"12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b",
    "3041":"02f045e99c25f717b5c61b71bf47d68f0dc62e108f293feb3857d0aa57fd2f41",
}
CAP = 30000
THREE = 3**19
D = 32*323*THREE
KEYS = ((693617,1),(279089,17))
EXPECTED = ((80354,63644,21989,9905),(85425,67568,23103,10536))


def need(ok, message):
    if not ok:
        raise ValueError(message)


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def ihash(n):
    return digest(format(n,"x").encode())


def read(path, pin):
    raw = path.read_bytes()
    need(digest(raw)==pin,f"input pin differs: {path}")
    return raw


def carry(prior):
    a,b,c = (prior[k] for k in ("3035","3038","3041"))
    need(a["selected"]["status"]=="signed_key_excluded" and b["remaining_after_post3035"]==47
         and c["initially_open"]==47 and c["open_after"]==45
         and b["stock_hits"]==c["stock_nonunits"]==0,
         "carry does not give 45 open keys")
    windows = b["windows"] + [w for w in c["shortlist"] if w["status"]!="count_only"]
    need(len(windows)==4 and all(w["status"]=="signed_key_excluded" for w in windows),
         "invalid earlier closures")
    excluded = {tuple(a["selected"]["key"]),*(tuple(w["key"]) for w in windows)}
    ledger = sorted((x for x in a["scope_map"] if tuple(x["key"]) not in excluded),
                    key=lambda x:(x["signed_addresses"],x["key"]))
    need(len(excluded)==5 and len(ledger)==len({tuple(x["key"]) for x in ledger})==45
         and tuple(tuple(x["key"]) for x in ledger[:2])==KEYS,"wrong exact open shortlist")
    control = next(w for w in c["shortlist"] if tuple(w["key"])==KEYS[0])
    need(control["status"]=="count_only" and control["counts"]==list(EXPECTED[0]),
         "prepared control differs")
    return ledger,control


def prepare(root, past_dirs):
    prior = {name:loads(read(past_dirs[name]/"receipt.json",pin)) for name,pin in RECEIPTS.items()}
    ledger,control = carry(prior)
    modules = {}
    for name,pin in SOURCES.items():
        path = past_dirs[name]/"replay.py"
        read(path,pin)
        modules[name] = run_path(str(path))
    old,previous = (modules[k] for k in ("3038","3041"))
    for name,pin in previous["PINS"].items():
        if name in ("scope-replay.py","singleton-replay.py","shortlist-replay.py","signed-route.json"):
            read(root/name,pin)
    scope,ar,mixed = (run_path(str(root/name)) for name in
                      ("scope-replay.py","singleton-replay.py","shortlist-replay.py"))
    projection,F,floor,el,eu,floors,h30,h31,lanes = scope["authenticate"](root)
    *native,tags = old["receiver"](root,scope)
    N = native[2]
    hN = ihash(N)
    need(N==ar["original_N"]() and hN==prior["3041"]["original_N_sha256"]
         and prior["3041"]["original_height"]==[el,eu] and floor>89 and F*floor**3>eu,
         "wrong receiver, support or signed height")
    inherited = dict(loads((root/"signed-route.json").read_bytes())["gate_data"])
    old["inherited_gates"](F,inherited,native)
    windows = {(w["s"],w["phase"]):w for w in projection["windows"]}
    rules = scope["compatible_rules"](floors)
    records,selected = [],{}
    for row,expected in zip(ledger[:2],EXPECTED):
        key = tuple(row["key"])
        s,sign = key
        E = F*s
        window = windows[key]
        live,removed = mixed["derive_bands"](window,projection,rules,(floors,h30,h31,lanes),
                                            F,el,eu,scope["oriented_hits"])
        signature = sorted({tuple(sorted(o["edge"])) for b in live for o in b["orientations"]})
        need([list(e) for e in signature]==row["allocation_signature"]
             and all(len(e)==len(set(e))==2 and 31 in e for e in signature)
             and sum(b["addresses"] for b in live)==row["signed_addresses"]
             and len(live)==row["bands"],"wrong signed allocations or block-31 cover")
        L,U = window["physical"]
        root3 = projection["root"][str(sign)]*(1+3**18)%THREE
        depth,t17 = previous["gate17"](old,E,native)
        allowed17 = old["allowed"](t17,17)
        tables = {p:previous["new_gate"](old,E,p,native) for p in (29,53)}
        gates = {p:old["allowed"](t,p) for p,t in tables.items()}
        need(depth==1 and N%E==0,"wrong denominator depth or original quotient")
        plan = mixed["wheel_plan"](ar,inherited,s,E)
        entries,bands,controls = [],[],{}
        for band in live:
            a,n,r = (band[k] for k in ("first","addresses","r"))
            last = a+D*(n-1)
            need(0<n and L<=a<=last<=U<last+D and a- D<L
                 and all(o["first"]==a for o in band["orientations"])
                 and E*a%32==sign and E*a%THREE==root3
                 and a%323==r and a%17 in allowed17 and s*a%19 in inherited[19],
                 "signed band or valuation gate differs")
            m,X,q,Y = mixed["shift_wheels"](plan,a)
            indices = sorted(ar["join"](m,X,q,Y,n))
            need(indices==sorted(ar["join"](q,Y,m,X,n)) and
                 len(indices)==len(set(indices))==mixed["count_join"](m,X,q,Y,n),
                 "sparse CRT traversal differs")
            counts = [len(indices),0,0,0]
            accepted = []
            for i in indices:
                u = a+D*i
                if any(s*u%p not in inherited[p] for p in (7,13)):
                    continue
                counts[1] += 1
                if u%29 not in gates[29]:
                    label = "reject29"
                else:
                    counts[2] += 1
                    if u%53 not in gates[53]:
                        label = "reject53"
                    else:
                        counts[3] += 1
                        accepted.append(i)
                        entries.append((r,i,u))
                        label = "pass_both"
                if label not in controls:
                    e = E*u
                    controls[label] = dict(u=u,e=e,band=r,index=i,mod17=t17[u%17],
                         mod29=tables[29].get(u%29),mod53=tables[53].get(u%53),N_mod_e=N%e)
            lo,hi = max(0,accepted[0]-256),min(n,accepted[0]+256)
            direct = []
            for i in range(lo,hi):
                u = a+D*i
                if (u%17 in allowed17 and all(s*u%p in rs for p,rs in inherited.items() if p!=17)
                    and all(u%p in rs for p,rs in gates.items())):
                    direct.append(i)
            need(direct==[i for i in accepted if lo<=i<hi],"direct signed control differs")
            bands.append(dict(band=band,last=last,counts=counts,joined_sha256=digest(canonical(accepted)),
                              direct_control=dict(indices=[lo,hi],passing=direct)))
        totals = tuple(map(sum,zip(*(b["counts"] for b in bands))))
        need(totals==expected and len(entries)==len({u for _,_,u in entries})==totals[-1]
             and set(controls)=={"reject29","reject53","pass_both"},"wrong actual joined set")
        if key==KEYS[0]:
            fields = ("band","last","counts","joined_sha256","direct_control")
            need(loads(canonical(bands))==[{k:b[k] for k in fields} for b in control["bands"]]
                 and E==control["E"] and [L,U]==control["u_inclusive"]
                 and [sign,root3]==control["e_phase"] and removed==control["removed_bands"],
                 "the #3041 count-only addresses did not replay exactly")
        records.append(dict(key=key,E=E,v17_e=depth,e_phase=[sign,root3],u_inclusive=[L,U],
                     counts=totals,signed_addresses=row["signed_addresses"],bands=bands,removed_bands=removed,
                     allocation_signature=signature,mod17_allowed=sorted(allowed17),
                     new_gates={p:sorted(rs) for p,rs in gates.items()},controls=controls))
        selected[key] = entries
    count = sum(len(x) for x in selected.values())
    need(count==20441<=CAP,"combined scalar budget exceeded")
    return dict(source_commit=COMMIT,initially_open=45,phase=9,stride=D,original_height=[el,eu],
                original_N_sha256=hN,receiver_tags=tags,scalar_cap=CAP,admitted=count,
                windows=records),selected,native


def verify_stock(root,result,selected,native):
    g,H,N,A,sigma = native
    el,eu = result["original_height"]
    raw = dict(loads((root/"stocks.json").read_bytes()))
    stocks = {i:int(h,16) for i,h in raw.items()}
    m = stocks[31]
    for window in result["windows"]:
        E = window["E"]
        key = window["key"]
        signature = window["allocation_signature"]
        blocks = sorted({p for edge in signature for p in edge})
        union = prod(stocks[p] for p in blocks)
        q,r = divmod(N,E)
        need(r==0 and q%union==0 and gcd(E,union)==1 and
             all(gcd(stocks[p],union//stocks[p])==1 for p in blocks),
             "wrong stock allocation relative to N/E")
        L,U = window["u_inclusive"]
        sign,root3 = window["e_phase"]
        stream = sha256()
        nonunits,unresolved = [],[]
        for r,i,u in selected[key]:
            e = E*u
            need(L<=u<=U and el<=e<=eu and e%32==sign and e%THREE==root3
                 and u%17 in window["mod17_allowed"]
                 and all(u%p in rs for p,rs in window["new_gates"].items()),
                 "stock test outside original signed domain")
            hit = gcd(u,m)
            stream.update(canonical([r,i,u,hit]))
            if hit==1:
                continue
            options = [list(edge) for edge in signature if
                       prod(stocks[b] for b in edge)%u==0 and all(gcd(u,stocks[b])>1 for b in edge)]
            info = dict(u=u,e=e,band=r,index=i,block31_gcd=hit,N_mod_e=N%e,full_allocations=options)
            nonunits.append(info)
            if options:
                k,r0 = divmod(N,e)
                need(r0==0,"stock divisor failed the original quotient")
                T = g*k-13*H*e
                values = (sigma-T*T,sigma+52*A-T*T)
                info["both_squares"] = [v>=0 and isqrt(v)**2==v for v in values]
                info["original_k_sha256"] = ihash(k)
                if all(info["both_squares"]):
                    unresolved.append(info)
        # Separately fold all accepted addresses in exact per-band products.
        # The stock scalar stream above does not enter this computation.
        product,fold = 1,[]
        rows = selected[key]
        offset = 0
        for b in window["bands"]:
            n = b["counts"][-1]
            batch = rows[offset:offset+n]
            need(len(batch)==n and all(r==b["band"]["r"] for r,_,_ in batch),"lost factor band")
            value = prod(u for _,_,u in batch)%m
            fold.append(dict(r=b["band"]["r"],count=n,residue_hex=format(value,"x")))
            product = product*value % m
            offset += n
        fold_gcd = gcd(product,m)
        need(offset==len(rows) and (fold_gcd==1)==(not nonunits),"scalar and product gcd differ")
        window.update(status="open" if unresolved else "signed_key_excluded",
            stock_blocks=blocks,stock_tests=len(rows),stock_nonunits=nonunits,unresolved=unresolved,
            stock_stream_sha256=stream.hexdigest(),product_gcd=fold_gcd,
            product_residue_hex=format(product,"x"),product_bands=fold)
    result.update(stock_tests=result["admitted"],block31_sha256=digest(raw[31].encode()),
        open_after=45-sum(w["status"]=="signed_key_excluded" for w in result["windows"]))
    return result


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    for name in RECEIPTS:
        p.add_argument(f"--prior-{name}",type=Path,required=True)
    p.add_argument("--count-only",action="store_true")
    args = p.parse_args()
    result,selected,native = prepare(args.inputs,{n:getattr(args,f"prior_{n}") for n in RECEIPTS})
    if not args.count_only:
        result = verify_stock(args.inputs,result,selected,native)
    print(canonical(result).decode(),end="")
