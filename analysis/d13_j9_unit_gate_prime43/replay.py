#!/usr/bin/env python3
"""Authenticate the original j=9 keys (633313,1), (148417,1) with the mod-43 gate."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

COMMIT = "ccd6b651e4bad6a12ea0daae49f184a7801a2620"
LATEST = "134f162acf95d5c49965e660b6572d28d0d2622a5036bb558fc0388a01523e29"
LATEST_SOURCE = "bc9ddf021e521c4e6bb44f238ea4a0451ed661c1f887211646ed9652bd64f4be"
CHAIN = ("3035","3038","3041","3044")
KEYS = ((633313,1),(148417,1))
COUNTS = ((106873,84549,29421,13459,4997),(107418,85022,29158,13153,4867))
CAP = 30000
Q = 3**19
D = 32*323*Q
P = 43


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def read(path,pin):
    raw = path.read_bytes()
    need(digest(raw)==pin,f"wrong immutable input {path}")
    return raw


def ihash(n):
    return digest(format(n,"x").encode())


def select_gate(p,denominators,unavailable,native,floor):
    """Build the exact necessary unit gate on e, and translate it to each u."""
    g,H,N,A,sigma = native
    need(p>2 and all(p%q for q in range(2,isqrt(p)+1)) and p<floor
         and p not in unavailable and gcd(p,D)==1,"inadmissible extra prime")
    need(all(N%E==0 and gcd(p,E)==1 for E in denominators),
         "unit gate cannot transfer to a nonunit or nondivisor denominator")
    qr = {x*x%p for x in range(p)}
    pair = {}
    for e in range(1,p):
        t = (g*N*pow(e,-1,p)-13*H*e)%p
        pair[e] = ((sigma-t*t)%p,(sigma+52*A-t*t)%p)
        t_num = (g*N-13*H*e*e)%p
        test = tuple((C*e*e-t_num*t_num)%p for C in (sigma,sigma+52*A))
        need(test==tuple(e*e*x%p for x in pair[e]) and
             all(x in qr for x in test)==all(x in qr for x in pair[e]),
             "independent denominator-cleared formula differs")
    accepted_e = {e for e,row in pair.items() if all(x in qr for x in row)}
    return pair,accepted_e,{E:{u for u in range(1,p) if E*u%p in accepted_e} for E in denominators}


def prepare(root,paths):
    path = paths["3044"]/"replay.py"
    read(path,LATEST_SOURCE)
    source = run_path(str(path))
    prior = {k:loads(read(paths[k]/"receipt.json",pin)) for k,pin in source["RECEIPTS"].items()}
    ledger,_ = source["carry"](prior)
    last = loads(read(paths["3044"]/"receipt.json",LATEST))
    closed = {tuple(w["key"]) for w in last["windows"]
              if w["status"]=="signed_key_excluded" and w["product_gcd"]==1 and w["stock_nonunits"]==[]}
    need(len(closed)==2 and tuple(tuple(x["key"]) for x in ledger[:2])==tuple(source["KEYS"])
         and closed==set(source["KEYS"]) and last["initially_open"]==45 and last["open_after"]==43,
         "wrong 3044 carry")
    ledger = [row for row in ledger if tuple(row["key"]) not in closed]
    need(len(ledger)==43 and tuple(tuple(row["key"]) for row in ledger[:2])==KEYS,"wrong shortlist")
    modules = {}
    for name,pin in source["SOURCES"].items():
        path = paths[name]/"replay.py"
        read(path,pin)
        modules[name] = run_path(str(path))
    old,prior_gate = (modules[k] for k in ("3038","3041"))
    for name in ("scope-replay.py","singleton-replay.py","shortlist-replay.py","signed-route.json"):
        read(root/name,prior_gate["PINS"][name])
    scope,ar,mixed = (run_path(str(root/n)) for n in
                      ("scope-replay.py","singleton-replay.py","shortlist-replay.py"))
    projection,F,floor,el,eu,floors,h30,h31,lanes = scope["authenticate"](root)
    *native,tags = old["receiver"](root,scope)
    g,H,N,A,sigma = native
    need(N==ar["original_N"]() and ihash(N)==last["original_N_sha256"]
         and [el,eu]==last["original_height"] and floor==296728550909 and F*floor**3>eu,
         "wrong original receiver, signed bounds or residual floor")
    inherited = dict(loads((root/"signed-route.json").read_bytes())["gate_data"])
    old["inherited_gates"](F,inherited,native)
    denominators = [F*s for s,_ in KEYS]
    gate_e,accepted_e,gate_u = select_gate(P,denominators,set(inherited)|{29,53},native,floor)
    need(len(accepted_e)==16 and tuple(i%P for i in (g*N,13*H,sigma,sigma+52*A))==(24,1,42,29),
         "receiver mod-43 trace constants differ")
    # Literal depth-one control carried from #3044. A unit transfer must fail.
    held = last["windows"][0]
    e0 = held["E"]
    d,held17 = prior_gate["gate17"](old,e0,native)
    u0 = held["controls"]["pass_both"]["u"]
    need(d==1 and e0%17==0 and list(held17[u0%17])==held["controls"]["pass_both"]["mod17"],
         "carried depth-one control differs")
    try:
        select_gate(17,[e0],set(),native,floor)
    except ValueError as exc:
        rejection = str(exc)
        need(rejection=="inadmissible extra prime","phase-locked gate refusal changed")
    else:
        raise ValueError("phase-locked nonunit transfer erroneously allowed")
    try:
        old["unit_gate"](e0,17,native)
    except ValueError as exc:
        unit_rejection = str(exc)
        need(unit_rejection=="nonunit denominator sent to a unit gate","nonunit refusal changed")
    else:
        raise ValueError("nonunit receiver sent to a unit formula")
    rules = scope["compatible_rules"](floors)
    windows = {(w["s"],w["phase"]):w for w in projection["windows"]}
    selected,docs = {},[]
    adverse = None
    for row,expected,E in zip(ledger[:2],COUNTS,denominators):
        key = tuple(row["key"])
        s,sign = key
        window = windows[key]
        live,removed = mixed["derive_bands"](window,projection,rules,(floors,h30,h31,lanes),
                                            F,el,eu,scope["oriented_hits"])
        signature = sorted({tuple(sorted(o["edge"])) for b in live for o in b["orientations"]})
        need([list(e) for e in signature]==row["allocation_signature"] and
             all(31 in e for e in signature) and len(live)==row["bands"] and
             sum(b["addresses"] for b in live)==row["signed_addresses"],"signed scope differs")
        L,U = window["physical"]
        root3 = projection["root"][str(sign)]*(1+3**18)%Q
        depth,t17 = prior_gate["gate17"](old,E,native)
        allowed17 = old["allowed"](t17,17)
        need(depth==0 and sorted(old["allowed"](old["unit_gate"](F,17,native),17))==inherited[17],
             "unit mod-17 history differs")
        gates = {p:old["allowed"](prior_gate["new_gate"](old,E,p,native),p) for p in (29,53)}
        extra = gate_u[E]
        plan = mixed["wheel_plan"](ar,inherited,s,E)
        entries,bands,controls = [],[],{}
        for band in live:
            a,n,r = (band[k] for k in ("first","addresses","r"))
            last_u = a+D*(n-1)
            need(0<n and L<=a<=last_u<=U<last_u+D and a-D<L and
                 all(o["first"]==a for o in band["orientations"]) and
                 E*a%32==sign and E*a%Q==root3 and a%323==r and a%17 in allowed17
                 and s*a%19 in inherited[19],"wrong exact signed endpoint")
            m,X,q,Y = mixed["shift_wheels"](plan,a)
            indices = sorted(ar["join"](m,X,q,Y,n))
            need(indices==sorted(ar["join"](q,Y,m,X,n)) and
                len(indices)==len(set(indices))==mixed["count_join"](m,X,q,Y,n),
                "opposite exact joins differ")
            totals,occupied,accepted = [len(indices),0,0,0,0],Counter(),[]
            for i in indices:
                u = a+D*i
                if any(s*u%p not in inherited[p] for p in (7,13)):
                    continue
                totals[1] += 1
                if u%29 not in gates[29]:
                    continue
                totals[2] += 1
                if u%53 not in gates[53]:
                    continue
                totals[3] += 1
                occupied[u%P] += 1
                e = E*u
                if u%P in extra:
                    totals[4] += 1
                    accepted.append(i)
                    entries.append((r,i,u))
                    label = "passes43"
                    if key==KEYS[1] and adverse is None and u%P not in gate_u[denominators[0]]:
                        wrong = denominators[0]*u%P
                        adverse = dict(key=key,u=u,e=e,band=r,index=i,u_mod43=u%P,
                                       correct_e_mod43=e%P,wrong_e_mod43=wrong,
                                       correct_square_classes=gate_e[e%P],wrong_square_classes=gate_e[wrong],
                                       N_mod_e=N%e)
                else:
                    label = "rejects43"
                if label not in controls:
                    controls[label] = dict(u=u,e=e,band=r,index=i,radicands=gate_e.get(e%P),
                                           N_mod_e=N%e)
            need(sum(occupied.values())==totals[3] and
                 sum(occupied[u] for u in extra)==totals[4],"histogram savings differ")
            lo,hi = max(0,accepted[0]-256),min(n,accepted[0]+256)
            direct = []
            for i in range(lo,hi):
                u = a+D*i
                if (u%17 in allowed17 and all(s*u%p in rs for p,rs in inherited.items() if p!=17)
                    and all(u%p in rs for p,rs in gates.items()) and E*u%P in accepted_e):
                    direct.append(i)
            need(direct==[i for i in accepted if lo<=i<hi],"direct coordinate control differs")
            bands.append(dict(band=band,last=last_u,counts=totals,digest=digest(canonical(accepted)),
                              mod43_histogram=sorted(occupied.items()),
                              direct_control=dict(indices=[lo,hi],passing=direct)))
        counts = tuple(map(sum,zip(*(b["counts"] for b in bands))))
        need(counts==expected and len(entries)==len({u for _,_,u in entries})==counts[-1]
             and set(controls)=={"passes43","rejects43"},"wrong retained signed count or controls")
        if (31,31) in signature:
            need(all(b["first"]%32==1 for b in live),"repeated-prime control left its actual phase")
        docs.append(dict(key=key,E=E,v17_e=depth,e_phase=[sign,root3],u_inclusive=[L,U],counts=counts,
                         passed43_u=sorted(extra),mod17_allowed=sorted(allowed17),controls=controls,
                         bands=bands,removed_bands=removed,allocation_signature=signature,
                         signed_addresses=row["signed_addresses"]))
        selected[key] = entries
    total = sum(len(v) for v in selected.values())
    need(adverse is not None and total==9864<=CAP and sum(w["counts"][-2] for w in docs)==26612,
         "stock cap or adverse control differs")
    return dict(source_commit=COMMIT,phase=9,initially_open=43,scalar_cap=CAP,admitted=total,
                before_extra_gate=26612,saved=26612-total,stride=D,original_height=[el,eu],
                original_N_sha256=ihash(N),receiver_tags=tags,residual_floor=floor,
                mod43=dict(allowed_e=sorted(accepted_e),trace_constants=[24,1,42,29]),
                invalid_transplant=adverse,nonunit_control=dict(key=held["key"],E=e0,u=u0,depth=d,
                   square_classes=held17[u0%17],phase_locked_refusal=rejection,unit_refusal=unit_rejection),
                windows=docs),selected,native


def stocks(root,result,selected,native,product_only):
    g,H,N,A,sigma = native
    el,eu = result["original_height"]
    raw = dict(loads((root/"stocks.json").read_bytes()))
    moduli = {b:int(x,16) for b,x in raw.items()}
    m = moduli[31]
    for w in result["windows"]:
        key,E = w["key"],w["E"]
        sign,root3 = w["e_phase"]
        L,U = w["u_inclusive"]
        blocks = sorted({b for edge in w["allocation_signature"] for b in edge})
        union = prod(moduli[b] for b in blocks)
        q,rem = divmod(N,E)
        need(rem==0 and q%union==0 and gcd(E,union)==1 and
             all(gcd(moduli[b],union//moduli[b])==1 for b in blocks),"wrong exact stock quotient")
        entries = selected[key]
        exact_product = 1
        if product_only:
            for _,_,u in entries:
                exact_product = exact_product*u % m
        else:
            offset = 0
            for b in w["bands"]:
                n = b["counts"][-1]
                part = entries[offset:offset+n]
                need(len(part)==n and all(r==b["band"]["r"] for r,_,_ in part),"lost product band")
                exact_product = exact_product*(prod(u for _,_,u in part)%m)%m
                offset += n
            need(offset==len(entries),"uncounted product tail")
        fold = gcd(exact_product,m)
        if product_only:
            need(fold==1,"nonunit product requires the scalar and exact-square branch")
        stream = sha256()
        hits,unresolved = [],[]
        for r,i,u in entries:
            e = E*u
            need(L<=u<=U and el<=e<=eu and e%32==sign and e%Q==root3 and
                 u%17 in w["mod17_allowed"] and u%P in w["passed43_u"],"stock address outside original phase")
            hit = 1 if product_only else gcd(u,m)
            stream.update(canonical([r,i,u,hit]))
            if hit==1:
                continue
            k,rem = divmod(N,e)
            item = dict(r=r,i=i,u=u,e=e,block31_gcd=hit,N_mod_e=rem)
            hits.append(item)
            # Repeated block 31 remains possible in sign 1. Use literal
            # N/e rather than assuming that a square divides the stock.
            if not rem:
                T = g*k-13*H*e
                pair = (sigma-T*T,sigma+52*A-T*T)
                item["original_k_sha256"] = ihash(k)
                item["square_tests"] = [v>=0 and isqrt(v)**2==v for v in pair]
                if all(item["square_tests"]):
                    unresolved.append(item)
        need((fold==1)==(not hits),"scalar and product gcd disagree")
        w.update(stock_tests=len(entries),stock_blocks=blocks,stock_nonunits=hits,unresolved=unresolved,
                 product_gcd=fold,product_residue_hex=format(exact_product,"x"),
                 stock_stream_sha256=stream.hexdigest(),status="open" if unresolved else "signed_key_excluded")
    result.update(block31_sha256=digest(raw[31].encode()),stock_tests=result["admitted"],
                  open_after=43-sum(w["status"]=="signed_key_excluded" for w in result["windows"]))
    return result


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    for name in CHAIN:
        p.add_argument(f"--prior-{name}",type=Path,required=True)
    group = p.add_mutually_exclusive_group()
    group.add_argument("--count-only",action="store_true")
    group.add_argument("--product-only",action="store_true")
    args = p.parse_args()
    result,selected,native = prepare(args.inputs,{n:getattr(args,f"prior_{n}") for n in CHAIN})
    if not args.count_only:
        result = stocks(args.inputs,result,selected,native,args.product_only)
    print(canonical(result).decode(),end="")
