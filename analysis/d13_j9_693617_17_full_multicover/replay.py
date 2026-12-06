#!/usr/bin/env python3
"""Original D13 j=9 signed multi-cover proof for (693617,17)."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from runpy import run_path

COMMIT = "af06b8274c8bc7d84f48cabd62e31c755360f34d"
SOURCE = "b3c9dfbee265030c0aead358740872dea23bb45769d092776cf06f77d744460a"
RECEIPT = "1068091a8934d611bdf1375f7f27b6000bfe3e58b60d7a4df6fc103987c3bfae"
KEY = (693617,17)
CHAIN = ("3035","3038","3041","3044","3048","3052")
CAP = 30000
THREE = 3**19
D = 32*323*THREE
EXPECTED = {
    (29,):(70,24735384204,[401461,317393,109156,49440,18569]),
    (29,32):(14,4947076841,[80097,63192,21846,9864,3667]),
}


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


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


def prepare(root,paths):
    path = paths["3052"]/"replay.py"
    read(path,SOURCE)
    upstream = run_path(str(path))
    ledger,prev48,old,valuation,gate_module = upstream["load_sources"](root,paths)
    current = loads(read(paths["3052"]/"receipt.json",RECEIPT))
    closed = {tuple(w["key"]) for w in current["windows"] if w["status"]=="signed_key_excluded"
              and w["product_gcd"]==1 and w["stock_nonunits"]==[]}
    ledger = [r for r in ledger if tuple(r["key"]) not in closed]
    need(closed==set(upstream["KEYS"]) and current["initially_open"]==41 and
         current["open_after"]==len(ledger)==39,"wrong exact open ledger")
    row = next(r for r in ledger if tuple(r["key"])==KEY)
    carry = current["cover_control"]
    need(tuple(carry["key"])==KEY and carry["stock_tests"]==0 and carry["status"]=="open_metadata_only",
         "wrong metadata predecessor")
    scope,ar,mixed = (run_path(str(root/n)) for n in
                      ("scope-replay.py","singleton-replay.py","shortlist-replay.py"))
    proj,F,floor,el,eu,floors,h30,h31,lanes = scope["authenticate"](root)
    *native,tags = old["receiver"](root,scope)
    N = native[2]
    need(N==ar["original_N"]() and ihash(N)==current["original_N_sha256"] and
         [el,eu]==current["original_height"] and floor==current["residual_floor"]
         and floor>89 and F*floor**3>eu,"wrong native receiver, height or floor")
    inherited = dict(loads((root/"signed-route.json").read_bytes())["gate_data"])
    old["inherited_gates"](F,inherited,native)
    s,sign = KEY
    E = F*s
    trace43,accepted43,translated = gate_module["select_gate"](43,[E],set(inherited)|{29,53},native,floor)
    need(sorted(accepted43)==current["mod43_allowed_e"]==prev48["mod43"]["allowed_e"]
         and N%E==0,"wrong translated mod-43 source or original N/E")
    d,t17 = valuation["gate17"](old,E,native)
    a17 = old["allowed"](t17,17)
    need(d==carry["v17_e"]==1 and sorted(a17)==carry["mod17_allowed"],
         "wrong actual depth-one 17 gate")
    extra = {p:old["allowed"](valuation["new_gate"](old,E,p,native),p) for p in (29,53)}
    extra[43] = translated[E]
    win = next(w for w in proj["windows"] if (w["s"],w["phase"])==KEY)
    root3 = proj["root"][str(sign)]*(1+3**18)%THREE
    live,removed = mixed["derive_bands"](win,proj,scope["compatible_rules"](floors),
                                        (floors,h30,h31,lanes),F,el,eu,scope["oriented_hits"])
    signature = sorted({tuple(sorted(o["edge"])) for b in live for o in b["orientations"]})
    need([list(e) for e in signature]==row["allocation_signature"]
         and len(live)==row["bands"]==84 and len(removed)==carry["removed_bands"]==56
         and len({b["r"] for b in live+removed})==140
         and sum(b["addresses"] for b in live)==row["signed_addresses"]==29682461045
         and sum(b["addresses"] for b in removed)==19788307363
         and sum(b["addresses"] for b in live+removed)==win["counts"][8],
         "whole original signed band coverage differs")
    stocks = {b:int(h,16) for b,h in loads((root/"stocks.json").read_bytes())}
    global_cover = upstream["cover"](signature,stocks)
    need(canonical(global_cover)==canonical(carry["cover"]),"wrong overall cover")
    L,U = win["physical"]
    bands,entries = [],{}
    groups = defaultdict(lambda:[0,0,[0]*5])
    controls = {}
    plan = mixed["wheel_plan"](ar,inherited,s,E)
    for band,saved in zip(live,carry["retained_bands"]):
        a,n,r = (band[k] for k in ("first","addresses","r"))
        end = a+D*(n-1)
        need(n>0 and L<=a<=end<=U<end+D and a-D<L and a%323==r and
             all(o["first"]==a for o in band["orientations"]) and
             E*a%32==sign and E*a%THREE==root3 and a%17 in a17
             and s*a%19 in inherited[19],"band left the actual signed height or nonunit gate")
        local = sorted({tuple(sorted(o["edge"])) for o in band["orientations"]})
        cover = upstream["cover"](local,stocks)
        meta = dict(r=r,first=a,addresses=n,cover=cover)
        need(canonical(meta)==canonical(saved),"band differs from authenticated #3052 cover")
        blocks = cover["blocks"]
        need(blocks in EXPECTED,"unexpected local cover")
        m,X,q,Y = mixed["shift_wheels"](plan,a)
        indices = sorted(ar["join"](m,X,q,Y,n))
        need(indices==sorted(ar["join"](q,Y,m,X,n)) and
             len(indices)==len(set(indices))==mixed["count_join"](m,X,q,Y,n),
             "two sparse joins or independent count disagree")
        counts,hist,accept = [len(indices),0,0,0,0],Counter(),[]
        for i in indices:
            u = a+D*i
            if any(s*u%p not in inherited[p] for p in (7,13)):
                continue
            counts[1] += 1
            if u%29 not in extra[29]:
                continue
            counts[2] += 1
            if u%53 not in extra[53]:
                continue
            counts[3] += 1
            hist[u%43] += 1
            passed = u%43 in extra[43]
            if passed:
                counts[4] += 1
                accept.append((i,u))
            label = (blocks,passed)
            if label not in controls:
                e = E*u
                need(el<=e<=eu and e%32==sign and e%THREE==root3,"control left the literal phase")
                controls[label] = dict(blocks=blocks,passes43=passed,r=r,i=i,u=u,e=e,
                   square_classes_mod17=t17[u%17],square_classes_mod43=trace43.get(e%43),N_mod_e=N%e)
        need(sum(hist.values())==counts[3] and sum(hist[x] for x in extra[43])==counts[4],
             "translated receiver histogram disagrees")
        ai = [i for i,_ in accept]
        coords = ((0,128),(max(0,ai[0]-256),min(n,ai[0]+256)),(n-128,n))
        direct = []
        for lo,hi in coords:
            got = []
            for i in range(lo,hi):
                u = a+D*i
                if (u%17 in a17 and all(s*u%p in rs for p,rs in inherited.items() if p!=17)
                    and all(u%p in rs for p,rs in extra.items())):
                    got.append(i)
            need(got==[i for i in ai if lo<=i<hi],"bounded direct native control disagrees")
            direct.append(dict(indices=[lo,hi],passing=got))
        group = groups[blocks]
        group[0] += 1
        group[1] += n
        group[2] = [x+y for x,y in zip(group[2],counts)]
        entries[r] = accept
        bands.append(dict(band=band,last=end,cover=cover,counts=counts,mod43_histogram=sorted(hist.items()),
                          candidate_indices_sha256=digest(canonical(ai)),direct_controls=direct))
    need({k:tuple(v) for k,v in groups.items()}==EXPECTED and len(controls)==4 and
         len(entries)==84 and len({u for us in entries.values() for _,u in us})==
         sum(len(us) for us in entries.values())==22236<=CAP,"wrong group counts or scalar cap")
    result = dict(source_commit=COMMIT,phase=9,key=KEY,initially_open=39,scalar_cap=CAP,admitted=22236,
                  E=E,e_phase=[sign,root3],u_inclusive=[L,U],original_height=[el,eu],stride=D,
                  receiver_tags=tags,original_N_sha256=ihash(N),residual_floor=floor,
                  depth17=d,allowed17=sorted(a17),allowed43_u=sorted(extra[43]),
                  original_allocation_signature=signature,overall_cover=global_cover,
                  bands=bands,inherited_covered_bands=removed,
                  groups=[dict(blocks=k,bands=v[0],signed_addresses=v[1],counts=v[2])
                          for k,v in sorted(groups.items())],
                  controls=[controls[k] for k in sorted(controls)])
    return result,entries,native,stocks


def test_stocks(result,entries,native,stocks,product_only):
    g,H,N,A,sigma = native
    E = result["E"]
    sign,root3 = result["e_phase"]
    L,U = result["u_inclusive"]
    el,eu = result["original_height"]
    Q0,div_rem = divmod(N,E)
    need(div_rem==0,"original denominator does not divide N")
    # Check ownership of all stocks represented by an actual remaining edge.
    used = {b for edge in result["original_allocation_signature"] for b in edge}
    union = prod(stocks[b] for b in used)
    need(Q0%union==0 and gcd(E,union)==1 and
         all(gcd(stocks[b],union//stocks[b])==1 for b in used),"wrong original stock support")
    mm = {g["blocks"]:prod(stocks[b] for b in g["blocks"]) for g in result["groups"]}
    products = {k:1 for k in mm}
    counters = Counter()
    streams = {k:sha256() for k in mm}
    unresolved = []
    for item in result["bands"]:
        cover = item["cover"]
        blocks = cover["blocks"]
        modulus = mm[blocks]
        r = item["band"]["r"]
        values = entries[r]
        need(all(b in blocks and b in edge for edge,b in cover["witnesses"])
             and len(values)==item["counts"][-1],"wrong live stock cover")
        if product_only:
            band_prod = 1
            for _,u in values:
                band_prod = band_prod*u%modulus
        else:
            band_prod = prod(u for _,u in values)%modulus
        fold = gcd(band_prod,modulus)
        if product_only:
            need(fold==1,"nonunit product requires literal scalar follow-up")
        hits = []
        stream = sha256()
        for i,u in values:
            e = E*u
            need(L<=u<=U and el<=e<=eu and e%32==sign and e%THREE==root3
                 and u%17 in result["allowed17"] and u%43 in result["allowed43_u"],
                 "stock check outside the native domain")
            hit = 1 if product_only else gcd(u,modulus)
            encoded = canonical([r,i,u,hit])
            stream.update(encoded)
            streams[blocks].update(encoded)
            if hit==1:
                continue
            k,rem = divmod(N,e)
            record = dict(r=r,i=i,u=u,e=e,cover_gcd=hit,N_mod_e=rem)
            hits.append(record)
            if not rem:
                T = g*k-13*H*e
                pair = (sigma-T*T,sigma+52*A-T*T)
                record["square_tests"] = [v>=0 and isqrt(v)**2==v for v in pair]
                record["original_k_sha256"] = ihash(k)
                if all(record["square_tests"]):
                    unresolved.append(record)
        need((fold==1)==(not hits),"scalar and per-band gcd differ")
        item.update(stock_tests=len(values),product_residue_hex=format(band_prod,"x"),
                    product_gcd=fold,stock_nonunits=hits,stock_stream_sha256=stream.hexdigest())
        products[blocks] = products[blocks]*band_prod%modulus
        counters[blocks] += len(values)
    for g in result["groups"]:
        blocks = g["blocks"]
        P = products[blocks]
        need(counters[blocks]==g["counts"][-1],"group lost a live band")
        g.update(modulus_sha256=ihash(mm[blocks]),stock_tests=counters[blocks],
                 product_residue_hex=format(P,"x"),product_gcd=gcd(P,mm[blocks]),
                 stock_stream_sha256=streams[blocks].hexdigest())
    need(sum(counters.values())==result["admitted"],"unverified candidate tail")
    result.update(stock_tests=result["admitted"],unresolved=unresolved,
                   status="open" if unresolved else "signed_key_excluded",
                   open_after=39 if unresolved else 38)
    return result


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    for n in CHAIN:
        p.add_argument(f"--prior-{n}",type=Path,required=True)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--count-only",action="store_true")
    mode.add_argument("--product-only",action="store_true")
    args = p.parse_args()
    result,entries,native,stocks = prepare(args.inputs,{n:getattr(args,f"prior_{n}") for n in CHAIN})
    if not args.count_only:
        result = test_stocks(result,entries,native,stocks,args.product_only)
    print(canonical(result).decode(),end="")
