#!/usr/bin/env python3
"""Original D13 j=9 sparse mod-43 continuation and stock-cover proof."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

COMMIT = "2464998aead03bf2b920cac90b03c771af8e0e91"
CHAIN = ("3035","3038","3041","3044","3048")
FILES = {
    "3044-replay":"bc9ddf021e521c4e6bb44f238ea4a0451ed661c1f887211646ed9652bd64f4be",
    "3044-receipt":"134f162acf95d5c49965e660b6572d28d0d2622a5036bb558fc0388a01523e29",
    "3048-replay":"290d45a3ac252573fb12506df59d173288953dc94c130fbb9dd9863683120191",
    "3048-receipt":"8e33be24c7afc42690f939030998d7443054d33d507c03c56e0793f2ac980aac",
}
KEYS = ((148417,17),(111361,17))
COUNTS = ((107103,84593,29167,13223,4897),(142872,113231,39283,17751,6672))
COVER_CONTROL = (693617,17)
CAP = 30000
D = 32*323*3**19
P = 43


def need(ok, message):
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


def cover(signature,stocks):
    """Minimum bit-cost cover and explicit witness on every allocation."""
    edges = [set(edge) for edge in signature]
    need(edges and all(edge and edge<=stocks.keys() for edge in edges),"unknown allocation")
    vertices = sorted(set().union(*edges))
    candidates = (part for k in range(1,len(vertices)+1) for part in combinations(vertices,k))
    cost = lambda part:(sum(stocks[b].bit_length() for b in part),part)
    chosen = min((part for part in candidates if all(set(part)&edge for edge in edges)),key=cost)
    return dict(blocks=chosen,bit_cost=cost(chosen)[0],
                witnesses=[(edge,min(set(edge)&set(chosen))) for edge in signature],
                missed_after_deletion={b:[edge for edge in signature if not set(edge)&(set(chosen)-{b})]
                                       for b in chosen})


def load_sources(root,paths):
    head = {}
    for n in ("3044","3048"):
        path = paths[n]/"replay.py"
        read(path,FILES[n+"-replay"])
        head[n] = run_path(str(path))
    carry_module,gate_module = (head[n] for n in ("3044","3048"))
    earlier = {n:loads(read(paths[n]/"receipt.json",pin)) for n,pin in carry_module["RECEIPTS"].items()}
    ledger,_ = carry_module["carry"](earlier)
    closed = set()
    for n,input_count,output_count in (("3044",45,43),("3048",43,41)):
        seal = loads(read(paths[n]/"receipt.json",FILES[n+"-receipt"]))
        keys = {tuple(w["key"]) for w in seal["windows"] if w["status"]=="signed_key_excluded"
                and w["product_gcd"]==1 and w["stock_nonunits"]==[]}
        need(seal["initially_open"]==input_count and seal["open_after"]==output_count
             and len(keys)==2 and not closed&keys,"invalid earlier signed closure")
        closed.update(keys)
    ledger = [row for row in ledger if tuple(row["key"]) not in closed]
    need(len(ledger)==41 and tuple(tuple(row["key"]) for row in ledger[:2])==KEYS and
         tuple(next(row["key"] for row in ledger if len(row["unit_gcd_cover"])>1))==COVER_CONTROL,
         "incorrect open ledger or bounded choice")
    old = {}
    for n,pin in carry_module["SOURCES"].items():
        path = paths[n]/"replay.py"
        read(path,pin)
        old[n] = run_path(str(path))
    reader,valuation_reader = (old[n] for n in ("3038","3041"))
    for name in ("scope-replay.py","singleton-replay.py","shortlist-replay.py","signed-route.json"):
        read(root/name,valuation_reader["PINS"][name])
    return ledger,seal,reader,valuation_reader,gate_module


def prepare(root,paths):
    ledger,previous,old,valuation_reader,gate_module = load_sources(root,paths)
    scope,ar,mixed = (run_path(str(root/n)) for n in
                      ("scope-replay.py","singleton-replay.py","shortlist-replay.py"))
    projection,F,floor,el,eu,floors,h30,h31,lanes = scope["authenticate"](root)
    *native,tags = old["receiver"](root,scope)
    N = native[2]
    need(N==ar["original_N"]() and ihash(N)==previous["original_N_sha256"] and
         [el,eu]==previous["original_height"] and floor>89 and F*floor**3>eu,
         "original height, receiver or floor changed")
    inherited = dict(loads((root/"signed-route.json").read_bytes())["gate_data"])
    old["inherited_gates"](F,inherited,native)
    need(sorted(old["allowed"](old["unit_gate"](F,17,native),17))==inherited[17],
         "wrong inherited mod-17 unit table")
    den = [F*s for s,_ in KEYS]
    trace43,accepted43,translated = gate_module["select_gate"](P,den,set(inherited)|{29,53},native,floor)
    need(sorted(accepted43)==previous["mod43"]["allowed_e"],"receiver mod-43 table changed")
    stocks = {b:int(h,16) for b,h in loads((root/"stocks.json").read_bytes())}
    win = {(w["s"],w["phase"]):w for w in projection["windows"]}
    rules = scope["compatible_rules"](floors)

    def geometry(key,row):
        live,removed = mixed["derive_bands"](win[key],projection,rules,(floors,h30,h31,lanes),
                                             F,el,eu,scope["oriented_hits"])
        signature = sorted({tuple(sorted(o["edge"])) for b in live for o in b["orientations"]})
        need([list(e) for e in signature]==row["allocation_signature"] and
             len(live)==row["bands"] and sum(b["addresses"] for b in live)==row["signed_addresses"],
             "wrong original order allocation map")
        return live,removed,signature

    # Only band arithmetic for the first open key with no common block.
    control_row = next(row for row in ledger if tuple(row["key"])==COVER_CONTROL)
    live,control_removed,signature = geometry(COVER_CONTROL,control_row)
    E0 = F*COVER_CONTROL[0]
    depth,table17 = valuation_reader["gate17"](old,E0,native)
    allowed = old["allowed"](table17,17)
    need(depth==1 and N%E0==0 and all(b["first"]%17 in allowed for b in live),"depth-one control differs")
    across = cover(signature,stocks)
    control_modulus = prod(stocks[b] for b in across["blocks"])
    need((N//E0)%control_modulus==0 and gcd(E0,control_modulus)==1,
         "metadata cover is not stock from the original quotient")
    band_types = defaultdict(lambda:[0,0])
    band_controls = []
    for b in live:
        sig = sorted({tuple(sorted(o["edge"])) for o in b["orientations"]})
        h = cover(sig,stocks)
        band_types[h["blocks"]][0] += 1
        band_types[h["blocks"]][1] += b["addresses"]
        band_controls.append(dict(r=b["r"],first=b["first"],addresses=b["addresses"],cover=h))
    need(across["blocks"]==(29,32) and not set.intersection(*(set(e) for e in signature))
         and len(control_removed)==56
         and band_types=={(29,):[70,24735384204],(29,32):[14,4947076841]},
         "multiblock control or partition differs")

    selected,records = {},[]
    for row,E,expected in zip(ledger[:2],den,COUNTS):
        key = tuple(row["key"])
        s,sign = key
        live,removed,signature = geometry(key,row)
        cert = cover(signature,stocks)
        need(signature==[(31,33)] and cert["blocks"]==(31,),"unexpected tested stock families")
        L,U = win[key]["physical"]
        root3 = projection["root"][str(sign)]*(1+3**18)%3**19
        d,t17 = valuation_reader["gate17"](old,E,native)
        gate17 = old["allowed"](t17,17)
        gates = {p:old["allowed"](valuation_reader["new_gate"](old,E,p,native),p) for p in (29,53)}
        extra = translated[E]
        need(d==0 and N%E==0,"tested denominator depth or divisibility differs")
        plan = mixed["wheel_plan"](ar,inherited,s,E)
        outputs,details,controls = [],[],{}
        for b in live:
            a,n,r = (b[k] for k in ("first","addresses","r"))
            last = a+D*(n-1)
            need(n>0 and L<=a<=last<=U<last+D and a-D<L and
                 all(o["first"]==a for o in b["orientations"]) and a%323==r
                 and E*a%32==sign and E*a%3**19==root3 and
                 a%17 in gate17 and s*a%19 in inherited[19],"wrong signed band endpoint")
            m,X,q,Y = mixed["shift_wheels"](plan,a)
            indices = sorted(ar["join"](m,X,q,Y,n))
            need(indices==sorted(ar["join"](q,Y,m,X,n)) and
                 len(indices)==len(set(indices))==mixed["count_join"](m,X,q,Y,n),
                 "opposite sparse joins disagree")
            counts,hist,accepted = [len(indices),0,0,0,0],Counter(),[]
            for i in indices:
                u = a+D*i
                if any(s*u%p not in inherited[p] for p in (7,13)):
                    continue
                counts[1] += 1
                if u%29 not in gates[29]:
                    continue
                counts[2] += 1
                if u%53 not in gates[53]:
                    continue
                counts[3] += 1
                hist[u%P] += 1
                e = E*u
                if u%P in extra:
                    counts[4] += 1
                    outputs.append((r,i,u))
                    accepted.append(i)
                    label = "passes43"
                else:
                    label = "rejects43"
                if label not in controls:
                    controls[label] = dict(u=u,e=e,band=r,index=i,radicands=trace43.get(e%P),N_mod_e=N%e)
            need(sum(hist.values())==counts[3] and sum(hist[u] for u in extra)==counts[4],
                 "exact gate histogram differs")
            lo,hi = max(0,accepted[0]-256),min(n,accepted[0]+256)
            direct = []
            for i in range(lo,hi):
                u = a+D*i
                if (u%17 in gate17 and all(s*u%p in rs for p,rs in inherited.items() if p!=17)
                    and all(u%p in rs for p,rs in gates.items()) and E*u%P in accepted43):
                    direct.append(i)
            need(direct==[i for i in accepted if lo<=i<hi],"direct signed control differs")
            details.append(dict(band=b,last=last,counts=counts,mod43_histogram=sorted(hist.items()),
                             joined_sha256=digest(canonical(accepted)),
                             direct_control=dict(indices=[lo,hi],passing=direct)))
        totals = tuple(map(sum,zip(*(b["counts"] for b in details))))
        need(totals==expected and len(outputs)==len({u for _,_,u in outputs})==totals[-1] and
             set(controls)=={"passes43","rejects43"},"wrong exact count or controls")
        records.append(dict(key=key,E=E,e_phase=[sign,root3],u_inclusive=[L,U],v17_e=d,
              mod17_allowed=sorted(gate17),mod43_allowed_u=sorted(extra),counts=totals,
              signed_addresses=row["signed_addresses"],allocation_signature=signature,cover=cert,
              bands=details,removed_bands=removed,controls=controls))
        selected[key] = outputs
    total = sum(len(xs) for xs in selected.values())
    need(total==11569<=CAP,"over the exact scalar budget")
    result = dict(source_commit=COMMIT,phase=9,initially_open=41,scalar_cap=CAP,admitted=total,stride=D,
                original_height=[el,eu],original_N_sha256=ihash(N),receiver_tags=tags,
                residual_floor=floor,mod43_allowed_e=sorted(accepted43),windows=records,
                cover_control=dict(key=COVER_CONTROL,v17_e=depth,mod17_allowed=sorted(allowed),
                   status="open_metadata_only",stock_tests=0,cover=across,retained_bands=band_controls,
                   removed_bands=len(control_removed),cover_modulus_sha256=ihash(control_modulus),
                   groups=[(k,*v) for k,v in sorted(band_types.items())]))
    return result,selected,native,stocks


def test_stocks(result,selected,native,stocks,product_only):
    g,H,N,A,sigma = native
    el,eu = result["original_height"]
    for w in result["windows"]:
        key,E = w["key"],w["E"]
        L,U = w["u_inclusive"]
        sign,root3 = w["e_phase"]
        blocks = w["cover"]["blocks"]
        hitting = prod(stocks[b] for b in blocks)
        all_stocks = {b for e in w["allocation_signature"] for b in e}
        union = prod(stocks[b] for b in all_stocks)
        need(N%E==0 and (N//E)%union==0 and gcd(E,union)==1 and
             all(gcd(stocks[b],union//stocks[b])==1 for b in all_stocks) and
             all(b in edge and b in blocks for edge,b in w["cover"]["witnesses"]),
             "unverified cover stock on original dividend")
        entries = selected[key]
        # The scalar mode folds exact band products separately from its gcd loop.
        # Product-only mode uses independent incremental modular multiplication.
        product = 1
        if product_only:
            for _,_,u in entries:
                product = product*u%hitting
        else:
            off = 0
            for b in w["bands"]:
                n = b["counts"][-1]
                part = entries[off:off+n]
                need(len(part)==n and all(r==b["band"]["r"] for r,_,_ in part),"incomplete product band")
                product = product*(prod(u for _,_,u in part)%hitting)%hitting
                off += n
            need(off==len(entries),"lost candidate tail")
        stock_gcd = gcd(product,hitting)
        if product_only:
            need(stock_gcd==1,"nonunit product requires original scalar checks")
        stream = sha256()
        hits,unresolved = [],[]
        for r,i,u in entries:
            e = E*u
            need(L<=u<=U and el<=e<=eu and e%32==sign and e%3**19==root3
                 and u%17 in w["mod17_allowed"] and u%P in w["mod43_allowed_u"],
                 "stock check left the actual signed domain")
            hit = 1 if product_only else gcd(u,hitting)
            stream.update(canonical([r,i,u,hit]))
            if hit==1:
                continue
            k,rem = divmod(N,e)
            info = dict(r=r,i=i,u=u,e=e,cover_gcd=hit,N_mod_e=rem)
            hits.append(info)
            if not rem:
                T = g*k-13*H*e
                radicands = (sigma-T*T,sigma+52*A-T*T)
                info["original_k_sha256"] = ihash(k)
                info["square_tests"] = [v>=0 and isqrt(v)**2==v for v in radicands]
                if all(info["square_tests"]):
                    unresolved.append(info)
        need((stock_gcd==1)==(not hits),"scalar and product gcd disagree")
        w.update(stock_tests=len(entries),cover_modulus_sha256=ihash(hitting),
                 product_residue_hex=format(product,"x"),product_gcd=stock_gcd,
                 stock_nonunits=hits,unresolved=unresolved,stock_stream_sha256=stream.hexdigest(),
                 status="open" if unresolved else "signed_key_excluded")
    result.update(stock_tests=result["admitted"],
         open_after=41-sum(w["status"]=="signed_key_excluded" for w in result["windows"]))
    return result


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    for n in CHAIN:
        p.add_argument(f"--prior-{n}",type=Path,required=True)
    group = p.add_mutually_exclusive_group()
    group.add_argument("--count-only",action="store_true")
    group.add_argument("--product-only",action="store_true")
    args = p.parse_args()
    result,selected,native,stocks = prepare(args.inputs,{n:getattr(args,f"prior_{n}") for n in CHAIN})
    if not args.count_only:
        result = test_stocks(result,selected,native,stocks,args.product_only)
    print(canonical(result).decode(),end="")
