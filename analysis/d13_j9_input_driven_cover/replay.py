#!/usr/bin/env python3
"""Input-driven original j=9 signed cover replay at the #3056 head."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

HEAD = "75e87bd4c609526b75b59a12cf36723983299708"
SOURCE = "37fb40c40c667655e98d14c9a94539dd890f23a20b8aea0791ec7462ecada993"
RECEIPT = "cae6fbf6ea47a942eb281e49d618a11f338dae0d7094e0daaaa5e84c97c20487"
CHAIN = ("3035","3038","3041","3044","3048","3052","3056")
M0, Q = 32*323,3**19
D = M0*Q


def need(ok,message):
    if not ok:
        raise ValueError(message)


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(x):
    return sha256(x).hexdigest()


def ihash(n):
    return digest(format(n,"x").encode())


def read(path,pin):
    raw = path.read_bytes()
    need(digest(raw)==pin,f"wrong immutable input: {path}")
    return raw


def interval(first,last):
    need(first<=last and (last-first)%D==0,"wrong signed interval")
    return dict(first=first,last=last,count=1+(last-first)//D)


def validate_cover(orientations,blocks):
    need(all(set(entry["edge"]).intersection(blocks) for entry in orientations),
         "uncovered allocation")


def geometry(key,win,proj,F,heights,rules,cover_args,scope,mixed,metadata):
    """Rebuild original orientation tails and each inherited prefix, with exact endpoints."""
    s,sign = key
    E = F*s
    el,eu = heights
    L,U = win["physical"]
    lo = scope["ceil"]
    need((L,U)==(lo(el,E),eu//E),"wrong original inclusive height")
    root3 = proj["root"][str(sign)]*(1+3**18)%Q
    u3,u32 = root3*pow(E,-1,Q)%Q,sign*pow(E,-1,32)%32
    live,fully_covered = mixed["derive_bands"](win,proj,rules,cover_args,F,el,eu,
                                               scope["oriented_hits"])
    open_by_r = {b["r"]:b for b in live}
    covered_by_r = {b["r"]:b for b in fully_covered}
    signed,dead = [],[]
    before,retained = 0,0
    for r,base,top,_,deep,alpha,gamma,counts in win["states"]:
        need(base%323==r and base%32==u32 and top==(U-base)//M0,"bad archived signed column")
        res = base+M0*((u3-base)*pow(M0,-1,Q)%Q)
        need((alpha+gamma*3**18-res//M0)%Q==0,"wrong archived Hensel lift")
        end = U-(U-res)%D
        labels,orientations = [],[]
        for edge,order,floor in rules:
            start = lo(max(L,floor)-base,M0)
            if (res-1)%order or start>top:
                continue
            labels.append([list(edge),start])
            first = max(L,floor)+(res-max(L,floor))%D
            if first>end:
                continue
            hits = scope["oriented_hits"](edge,U,u3%9,u32,r%17,*cover_args)
            orientations.extend(dict(edge=o,span=interval(first,end),prior_cover=h) for o,h in hits.items())
        need(deep is not None and labels==deep[1],"wrong archived order labels")
        if not orientations:
            need(counts[8]==0 and r not in open_by_r and r not in covered_by_r,"missing occupied column")
            continue
        first = min(x["span"]["first"] for x in orientations)
        original = interval(first,end)
        need(original["count"]==counts[8],"wrong archived column count")
        before += original["count"]
        active = [x for x in orientations if not x["prior_cover"]]
        record = dict(r=r,original=original,orientations=orientations)
        cut = min((x["span"]["first"] for x in active),default=end+D)
        if cut>first:
            prefix = interval(first,cut-D)
            need(all(x["prior_cover"] or x["span"]["first"]>prefix["last"] for x in orientations),
                 "a live orientation crosses the inherited prefix")
            record["prior_covered_prefix"] = prefix
        else:
            record["prior_covered_prefix"] = None
        if not active:
            old = covered_by_r[r]
            need(old["first"]==first and old["addresses"]==original["count"] and
                 sorted({b for x in orientations for b in x["prior_cover"]})==old["cover_blocks"],
                 "fully inherited span differs")
            dead.append(record)
            continue
        span = interval(cut,end)
        old = open_by_r[r]
        want = sorted([dict(edge=x["edge"],first=x["span"]["first"]) for x in active],
                      key=lambda x:x["edge"])
        need(old["first"]==cut and old["addresses"]==span["count"] and old["orientations"]==want,
             "live span differs from independent stock transfer")
        record.update(live=span)
        retained += span["count"]
        signed.append(record)
    pref = sum((r["prior_covered_prefix"] or {"count":0})["count"] for r in signed+dead)
    sig = sorted({tuple(sorted(x["edge"])) for r in signed for x in r["orientations"] if not x["prior_cover"]})
    need(len(signed)==len(live)==metadata["bands"] and len(dead)==len(fully_covered)
         and len({b["r"] for b in signed+dead})==len(signed)+len(dead)
         and before==pref+retained==win["counts"][8] and retained==metadata["signed_addresses"]
         and [list(e) for e in sig]==metadata["allocation_signature"],"band partition is incomplete")
    return signed,dead,(L,U),(sign,root3),sig


def gate17(E,native,old,valuation):
    g,H,N,A,sigma = native
    p = 17
    d,Eu = valuation["valuation"](E,p)
    n,Nu = valuation["valuation"](N,p)
    need(n==2 and d<=n and sigma%p==9 and (sigma+52*A)%p**3==p*p,
         "unverified 17-adic branch")
    if d<2:
        return valuation["gate17"](old,E,native)
    square_set = {x*x%p for x in range(p)}
    table = {}
    c = g*Nu%p
    for u in range(1,p):
        w = Eu*u%p
        t = valuation["normalized_trace"](E,u,p,1,native)
        pair = ((sigma-t*t)%p,(sigma+52*A-t*t)%p)
        clear = ((sigma*w*w-c*c)%p,((sigma+52*A)*w*w-c*c)%p)
        need(tuple(x*w*w%p for x in pair)==clear and
             all(x in square_set for x in pair)==all(x in square_set for x in clear),
             "independent depth-two cleared radicands disagree")
        table[u] = pair
    return d,table


def sift(band,plan,gates,extra,t17,s,E,mods,ar,mixed):
    a,n = (band["live"][k] for k in ("first","count"))
    need(a%17 in t17 and s*a%19 in gates[19],"inherited band fails original special gate")
    m,X,q,Y = mixed["shift_wheels"](plan,a)
    left = sorted(ar["join"](m,X,q,Y,n))
    need(left==sorted(ar["join"](q,Y,m,X,n)) and
         len(left)==len(set(left))==mixed["count_join"](m,X,q,Y,n),"independent sparse joins disagree")
    counts = [len(left),0]+[0]*len(mods)
    hist = [Counter() for _ in mods]
    accepted = []
    for i in left:
        u = a+D*i
        if any(s*u%p not in gates[p] for p in (7,13)):
            continue
        counts[1] += 1
        for j,p in enumerate(mods):
            hist[j][u%p] += 1
            if u%p not in extra[p]:
                break
            counts[j+2] += 1
        else:
            accepted.append((i,u))
    for j,p in enumerate(mods):
        need(sum(hist[j].values())==counts[j+1] and
             sum(hist[j][x] for x in extra[p])==counts[j+2],"translated histogram differs")
    ids = [i for i,_ in accepted]
    controls = []
    for lo,hi in ((0,min(n,128)),(max(0,n-128),n)) if not accepted else (
            (0,min(n,128)),(max(0,ids[0]-128),min(n,ids[0]+128)),(max(0,n-128),n)):
        direct = []
        for i in range(lo,hi):
            u = a+D*i
            if (u%17 in t17 and all(s*u%p in rs for p,rs in gates.items() if p!=17)
                and all(u%p in rs for p,rs in extra.items())):
                direct.append(i)
        need(direct==[i for i in ids if lo<=i<hi],"direct native control differs")
        controls.append(dict(indices=[lo,hi],passing=direct))
    band.update(counts=counts,index_sha256=digest(canonical(ids)),direct_controls=controls,
                residue_histograms={p:sorted(h.items()) for p,h in zip(mods,hist)})
    return accepted


def prepare(root,paths,policy):
    need(policy["source_commit"]==HEAD and 1<=policy["max_keys"]<=2
         and 1<=policy["max_stock_tests"]<=30000 and policy["translated_unit_gates"]
         and len(set(policy["translated_unit_gates"]))==len(policy["translated_unit_gates"]),
         "inadmissible or unpinned input policy")
    path = paths["3056"]/"replay.py"
    read(path,SOURCE)
    source = run_path(str(path))
    path = paths["3052"]/"replay.py"
    read(path,source["SOURCE"])
    covers = run_path(str(path))
    ledger,sealed48,old,valuation,unit = covers["load_sources"](root,paths)
    sealed52 = loads(read(paths["3052"]/"receipt.json",source["RECEIPT"]))
    sealed56 = loads(read(paths["3056"]/"receipt.json",RECEIPT))
    closed52 = {tuple(w["key"]) for w in sealed52["windows"] if w["status"]=="signed_key_excluded"
                and w["product_gcd"]==1 and not w["stock_nonunits"]}
    need(len(closed52)==2 and sealed52["initially_open"]==41 and sealed52["open_after"]==39
         and sealed56["status"]=="signed_key_excluded" and sealed56["initially_open"]==39
         and sealed56["open_after"]==38 and tuple(sealed56["key"])==source["KEY"]
         and all(w["product_gcd"]==1 and not w["stock_nonunits"] for w in sealed56["bands"]),
         "prior ledger lacks exact signed closures")
    closed = closed52|{tuple(sealed56["key"])}
    ledger = [r for r in ledger if tuple(r["key"]) not in closed]
    need(len(ledger)==len({tuple(r["key"]) for r in ledger})==38==policy["initial_open"],
         "prior open ledger differs")
    scope,ar,mixed = (run_path(str(root/n)) for n in
                      ("scope-replay.py","singleton-replay.py","shortlist-replay.py"))
    proj,F,floor,el,eu,floors,h30,h31,lanes = scope["authenticate"](root)
    *native,tags = old["receiver"](root,scope)
    N = native[2]
    need(N==ar["original_N"]() and ihash(N)==sealed56["original_N_sha256"]
         and [el,eu]==sealed56["original_height"] and floor==sealed56["residual_floor"]
         and floor>89 and F*floor**3>eu,"original dividend, height or floor differs")
    inherited = dict(loads((root/"signed-route.json").read_bytes())["gate_data"])
    old["inherited_gates"](F,inherited,native)
    need(sorted(old["allowed"](old["unit_gate"](F,17,native),17))==inherited[17],
         "inherited mod-17 table differs")
    stocks = {b:int(x,16) for b,x in loads((root/"stocks.json").read_bytes())}
    windows = {(w["s"],w["phase"]):w for w in proj["windows"]}
    rules = scope["compatible_rules"](floors)
    mods = policy["translated_unit_gates"]
    records,entries = [],{}
    budget = policy["max_stock_tests"]
    negative = None
    for row in ledger[:policy["max_keys"]]:
        key = tuple(row["key"])
        s,_ = key
        E = F*s
        win = windows[key]
        live,dead,physical,phase,signatures = geometry(key,win,proj,F,(el,eu),rules,
            (floors,h30,h31,lanes),scope,mixed,row)
        need(N%E==0 and gcd(E,19)==1,"unverified original quotient or special gate")
        depth,t17 = gate17(E,native,old,valuation)
        a17 = old["allowed"](t17,17)
        extra = {}
        for p in mods:
            _,allowed,translated = unit["select_gate"](p,[E],set(inherited),native,floor)
            if p==43:
                need(sorted(allowed)==sealed48["mod43"]["allowed_e"],"prior receiver table differs")
            need(translated[E]==old["allowed"](valuation["new_gate"](old,E,p,native),p),
                 "independent translated gate differs")
            extra[p] = translated[E]
        plan = mixed["wheel_plan"](ar,inherited,s,E)
        retained = {}
        grouped = defaultdict(lambda:[0,0,0])
        for band in live:
            active = [x for x in band["orientations"] if not x["prior_cover"]]
            # Take a cover of the union of active tails.  A later-starting
            # allocation can add a condition, but can never escape this cover.
            edges = sorted({tuple(sorted(x["edge"])) for x in active})
            cover = covers["cover"](edges,stocks)
            blocks = cover["blocks"]
            validate_cover(active,blocks)
            if negative is None:
                for b in sorted(stocks):
                    missing = sorted({tuple(x["edge"]) for x in active if b not in x["edge"]})
                    if missing:
                        try:
                            validate_cover(active,(b,))
                        except ValueError as ex:
                            need(str(ex)=="uncovered allocation","wrong negative")
                            negative = dict(key=key,r=band["r"],valid=blocks,mutant=[b],missing=missing)
                            break
                        raise ValueError("invalid cover accepted")
            band["cover"] = cover
            accept = sift(band,plan,inherited,extra,a17,s,E,mods,ar,mixed)
            retained[band["r"]] = accept
            group = grouped[blocks]
            group[0] += 1
            group[1] += band["live"]["count"]
            group[2] += len(accept)
        counts = tuple(map(sum,zip(*(b["counts"] for b in live))))
        total = sum(len(v) for v in retained.values())
        need(len({u for vs in retained.values() for _,u in vs})==total==counts[-1],"wrong admitted count")
        admitted = total<=budget
        if admitted:
            budget -= total
            entries[key] = retained
        records.append(dict(key=key,E=E,e_phase=phase,u_inclusive=physical,depth17=depth,
                       allowed17=sorted(a17),unit_gates={p:sorted(rs) for p,rs in extra.items()},
                       original_allocation_signature=signatures,counts=counts,status="admitted" if admitted else "open_over_budget",
                       live_bands=live,inherited_bands=dead,groups=[
                           dict(blocks=k,bands=v[0],addresses=v[1],candidates=v[2])
                           for k,v in sorted(grouped.items())]))
    need(negative is not None and entries,"no valid admitted scope and control")
    return dict(source_commit=HEAD,phase=9,policy=policy,initially_open=len(ledger),
                original_N_sha256=ihash(N),receiver_tags=tags,original_height=[el,eu],
                residual_floor=floor,stride=D,admitted=policy["max_stock_tests"]-budget,
                missing_cover=negative,windows=records),entries,native,stocks


def stock_tests(result,entries,native,stocks,product_only):
    g,H,N,A,sigma = native
    el,eu = result["original_height"]
    for row in result["windows"]:
        key,E = row["key"],row["E"]
        sign,root3 = row["e_phase"]
        if key not in entries:
            continue
        used = {b for edge in row["original_allocation_signature"] for b in edge}
        U = prod(stocks[b] for b in used)
        need(N%E==0 and (N//E)%U==0 and gcd(E,U)==1 and
             all(gcd(stocks[b],U//stocks[b])==1 for b in used),"unverified stock union")
        moduli = {x["blocks"]:prod(stocks[b] for b in x["blocks"]) for x in row["groups"]}
        products = {k:1 for k in moduli}
        groups = {k:sha256() for k in moduli}
        group_counts = Counter()
        unresolved = []
        for band in row["live_bands"]:
            r,blocks = band["r"],band["cover"]["blocks"]
            validate_cover([x for x in band["orientations"] if not x["prior_cover"]],blocks)
            M = moduli[blocks]
            values = entries[key][r]
            need(len(values)==band["counts"][-1],"lost candidate band")
            if product_only:
                P = 1
                for _,u in values:
                    P = P*u%M
            else:
                P = prod(u for _,u in values)%M
            h = gcd(P,M)
            if product_only:
                need(h==1,"nonunit product requires the literal scalar branch")
            stream = sha256()
            hits = []
            for i,u in values:
                e = E*u
                need(band["live"]["first"]+D*i==u and u<=band["live"]["last"] and
                     el<=e<=eu and e%32==sign and e%Q==root3,"stock test left original geometry")
                f = 1 if product_only else gcd(u,M)
                raw = canonical([r,i,u,f])
                stream.update(raw)
                groups[blocks].update(raw)
                if f==1:
                    continue
                k,rem = divmod(N,e)
                hit = dict(r=r,i=i,u=u,e=e,cover_gcd=f,N_mod_e=rem)
                hits.append(hit)
                if not rem:
                    T = g*k-13*H*e
                    squares = (sigma-T*T,sigma+52*A-T*T)
                    hit["square_tests"] = [v>=0 and isqrt(v)**2==v for v in squares]
                    hit["original_k_sha256"] = ihash(k)
                    if all(hit["square_tests"]):
                        unresolved.append(hit)
            need((h==1)==(not hits),"scalar and exact product disagree")
            band.update(stock_nonunits=hits,product_gcd=h,product_residue_hex=format(P,"x"),
                        stock_stream_sha256=stream.hexdigest())
            products[blocks] = products[blocks]*P%M
            group_counts[blocks] += len(values)
        for group in row["groups"]:
            k = group["blocks"]
            value,M = products[k],moduli[k]
            need(group_counts[k]==group["candidates"],"incomplete group coverage")
            group.update(modulus_sha256=ihash(M),product_residue_hex=format(value,"x"),
                         product_gcd=gcd(value,M),stock_stream_sha256=groups[k].hexdigest())
        row.update(stock_tests=sum(group_counts.values()),unresolved=unresolved,
                   status="open" if unresolved else "signed_key_excluded")
    tests = sum(w.get("stock_tests",0) for w in result["windows"])
    need(tests==result["admitted"]<=result["policy"]["max_stock_tests"],"stock count exceeds admission")
    result.update(stock_tests=tests,open_after=result["initially_open"]-sum(
                  w["status"]=="signed_key_excluded" for w in result["windows"]))
    return result


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--plan",type=Path,default=Path(__file__).with_name("plan.json"))
    for n in CHAIN:
        p.add_argument(f"--prior-{n}",type=Path,required=True)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--count-only",action="store_true")
    mode.add_argument("--product-only",action="store_true")
    args = p.parse_args()
    result,entries,native,stocks = prepare(args.inputs,{n:getattr(args,f"prior_{n}") for n in CHAIN},
                                          loads(args.plan.read_bytes()))
    if not args.count_only:
        result = stock_tests(result,entries,native,stocks,args.product_only)
    print(canonical(result).decode(),end="")
