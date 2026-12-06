#!/usr/bin/env python3
"""Exact two-key signed receipt after the published #3134 closure."""
from argparse import ArgumentParser
from array import array
from copy import deepcopy
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
SCAFFOLD="3e5fe056d71e49fdf5190cd3ac507c8b34ced775beaf577f089d9bbe03db695a"
SCAFFOLD_PLAN="1d8b324908f222077d4f6214c4aec9a91aed648976be9b70eff946e729244846"
BUDGET_SOURCE="bda51e6363bc17065b25f25eb8255dd85e8c04092151f1b74f77bf9f96aeb394"
NATIVE_SOURCE="5a9d2ac23f62369cbfdda8d3cba29dc5af953e7dcac9edd57dca36907c773841"
HEAD="0f81c20d82e22a3968e5248894e7a52bc52e26e3"
GATES=[29,53,43,59,67,71,73,97,223,173]
PAIR=((193,1),(17,1))
CAP=30000
BASE=("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063","3068","3073",
      "3078","3079","3085","3091","3094","3098","3105","3110")
CARRY={
    "3117":("D13_j9_post3110_prime97","5bf5873f112bda5a472a1ebbeb6b2fe2b3d9b2adba13fda27264cbc08c579153"),
    "3124":("D13_j9_post3117_stock","d74a3e5ee9bb9f223443ed4cbd6378dfde85c309f85ddf341ead5618effb4cc0"),
    "3129":("D13_j9_post3124_stock","ae5d2f5dbd222c2a7595348ef465e33584ec1e357b115f787624754c3aabb192"),
    "3134":("D13_j9_post3129_nonunit97","a5168a63c25a81e06c85a93084512eef09bfa18bcdb113909342366bee14d490"),
}


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def read(path,h):
    raw=path.read_bytes()
    need(digest(raw)==h,f"wrong byte pin: {path}")
    return raw


def replace(source,old,new):
    need(source.count(old)==1,"pinned source splice moved: "+old[:70])
    return source.replace(old,new,1)


def advance(ledger,prior,closure,plan,reducer):
    need(canonical(closure["ledger_fold"])==canonical(prior),"detached original ledger")
    transition=plan["transition"]
    proposal=dict(before=transition["before"],after=transition["after"],retire=transition["retired"])
    keep,delta=reducer(ledger,closure,proposal)
    need(canonical(delta)==canonical(plan["transition"]) and
         delta["old_keys_sha256"]==prior["new_keys_sha256"],"wrong actual signed transition")
    retired=prior["retired"]+delta["retired"]
    spent=prior["cumulative_stock_tests"]+delta["prior_stock_tests"]
    need(len(retired)==len(set(retired))==plan["cumulative_retires"] and
         spent==plan["cumulative_stock_tests"],"wrong inherited retire counts")
    record=dict(before=prior["before"],after=len(keep),retired=retired,
                cumulative_retires=len(retired),cumulative_stock_tests=spent,
                steps=prior["steps"]+[plan],old_keys_sha256=prior["old_keys_sha256"],
                new_keys_sha256=delta["new_keys_sha256"])
    return keep,record


def mod17_reads(result,native):
    g,H,N,A,L=native
    U=L+52*A
    p=17
    squares={r*r%p for r in range(p)}
    need(N%p**2==0 and N%p**3 and L%p==9 and U%p**3==p**2,
         "wrong native mod-17 order or square constants")
    records=[]
    for row in result["windows"]:
        E=row["E"]
        q,r=divmod(N,E)
        depth=int(E%p==0)
        need(r==0 and E%p**2 and row["depth17"]==depth and E%97 and
             tuple(row["key"])==PAIR[depth],"wrong signed denominator branch")
        table={}
        for u in range(1,p):
            if depth:
                v=(g*(q//p)*pow(u,-1,p)-13*H*(E//p)*u)%p
                need(q%p==0,"nonintegral normalized original quotient")
                table[u]=(L%p,(U//p**2-v*v)%p)
            else:
                t=(g*q*pow(u,-1,p)-13*H*E*u)%p
                table[u]=((L-t*t)%p,(U-t*t)%p)
        good=[u for u,pair in table.items() if all(a in squares for a in pair)]
        need(good==row["allowed17"],"independent original mod-17 table differs")
        record=dict(key=row["key"],E=E,v17_E=depth,v17_N=2,allowed_u=good)
        if depth:
            u=next(u for u in range(1,p) if u not in good)
            need(all(a in squares for a in (9,0)) and any(a not in squares for a in table[u]),
                 "invalid shallow transport control")
            record["negative"]=dict(u_mod17=u,correct_scaled_radicals=table[u],
                                    wrong_unscaled_radicals=(9,0))
        records.append(record)
    return records


def projections(raw):
    result=loads(raw)
    fields=("source_commit","phase","original_height","original_N_sha256","stride")
    sig={k:result[k] for k in fields}
    seal=digest(raw)
    sig.update(collective_receipt_sha256=seal,input_ledger_sha256=result["ledger_fold"]["new_keys_sha256"])
    return dict(collective_receipt_sha256=seal,projections=[
        dict(key=w["key"],sha256=digest(canonical(dict(sig,window=w)))) for w in result["windows"]])


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    modes=p.add_mutually_exclusive_group()
    modes.add_argument("--count-only",action="store_true")
    modes.add_argument("--product-only",action="store_true")
    p.add_argument("--verify-dir",type=Path)
    for n,(folder,_) in CARRY.items():
        p.add_argument(f"--prior-{n}",type=Path,default=HERE.parent/folder)
    for n in BASE:
        p.add_argument(f"--prior-{n}",type=Path,required=True)
    args=p.parse_args()
    paths={n:getattr(args,f"prior_{n}") for n in BASE}
    if args.verify_dir and not args.product_only:
        p.error("--verify-dir requires --product-only")
    prior_paths={n:getattr(args,f"prior_{n}") for n in CARRY}
    carry={n:loads(read(prior_paths[n]/"receipt.json",h)) for n,(_,h) in CARRY.items()}
    need(carry["3134"]["open_after"]==4 and carry["3134"]["stock_tests"]==9578 and
         carry["3134"]["policy"]["translated_unit_gates"]==GATES and
         carry["3134"]["policy"]["nonunit_gates"]==[97],"incorrect local four-key baseline")
    old=prior_paths["3117"]
    budget_path=prior_paths["3124"]/"replay.py"
    read(budget_path,BUDGET_SOURCE)
    budget=run_path(str(budget_path))
    read(HERE/"census.cpp",NATIVE_SOURCE)
    source=read(old/"replay.py",SCAFFOLD).decode()
    assumption=[]
    ids={}

    def frontier(ledger,prior,reducer):
        for n,next_n in (("3117","3124"),("3124","3129"),("3129","3134")):
            step=carry[next_n][f"ledger_{n}"]
            need(step["id"]==n and step["receipt_sha256"]==CARRY[n][1],"wrong carry source")
            ledger,prior=advance(ledger,prior,carry[n],step,reducer)
        seal=carry["3134"]
        need(canonical(seal["ledger_fold"])==canonical(prior),"detached local-only receipt")
        keep,delta=reducer(ledger,seal,dict(before=6,after=4,retire=[[97,1],[97,17]]))
        need(tuple(tuple(w["key"]) for w in keep[:2])==PAIR and
             delta["old_keys_sha256"]==prior["new_keys_sha256"],"different ordered original frontier")
        retired=prior["retired"]+delta["retired"]
        tests=prior["cumulative_stock_tests"]+delta["prior_stock_tests"]
        need(len(retired)==len(set(retired))==34,"wrong four-key retire count")
        step=dict(id="3134",commit=HEAD,predecessor=prior["steps"][-1]["commit"],
                  receipt_sha256=CARRY["3134"][1],transition=delta,
                  cumulative_retires=len(retired),cumulative_stock_tests=tests)
        fold=dict(before=prior["before"],after=len(keep),retired=retired,
                  cumulative_retires=len(retired),cumulative_stock_tests=tests,
                  steps=prior["steps"]+[step],old_keys_sha256=prior["old_keys_sha256"],
                  new_keys_sha256=delta["new_keys_sha256"])
        assumption.append((step,fold))
        return keep

    def capture(sift):
        def run(band,plan,gates,extra,t17,s,E,mods,ar,mixed):
            got=sift(band,plan,gates,extra,t17,s,E,mods,ar,mixed)
            key=(E,band["r"])
            need(key not in ids,"duplicate signed band key")
            ids[key]=array("Q",(i for i,_ in got))
            return got
        return run

    def report(result,native,stocks,engine,old73,prev,controls):
        need(len(assumption)==1 and result["initially_open"]==4 and len(controls)==2 and
             tuple(tuple(row["key"]) for row in result["windows"])==PAIR and
             result["policy"]["translated_unit_gates"]==GATES,"wrong count-only scope")
        depth_control=mod17_reads(result,native)
        one=budget["cover_control"](result,engine,stocks)
        ownership=prev["stock_provenance"](args.inputs,result,native,stocks,one)
        many=None
        if any(len(b["cover"]["blocks"])>1 for row in result["windows"] for b in row["live_bands"]):
            many=old73["cover_control"](result,engine)
            prev["stock_provenance"](args.inputs,result,native,stocks,many)
        unit=paths["3048"]/"replay.py"
        read(unit,"290d45a3ac252573fb12506df59d173288953dc94c130fbb9dd9863683120191")
        gate,entries=budget["budget"](result,ids,native,run_path(str(unit))["select_gate"],args.inputs)
        result["policy"]["source_commit"]=HEAD
        result.update(source_commit=HEAD,ledger_3134=assumption[0][0],ledger_fold=assumption[0][1],
                      gate_budget=gate,stock_provenance=ownership,mod17_control=depth_control,
                      cover_negative=one,multiblock_negative=many,
                      native_source_sha256=NATIVE_SOURCE,python_controls=controls)
        for row in result["windows"]:
            row["status"]="counted_only"
        if args.count_only or gate["candidates"]>CAP:
            if gate["candidates"]>CAP:
                result["status"]="over_budget"
            return result
        need(sum(len(v) for row in entries.values() for v in row.values())==gate["candidates"]<=CAP,
             "inexact stock-test admission")
        separate=deepcopy(result) if not args.product_only else None
        result=engine["stock_tests"](result,entries,native,stocks,args.product_only)
        if separate is not None and all(not b["stock_nonunits"] for w in result["windows"]
                                        for b in w["live_bands"]):
            independent=engine["stock_tests"](separate,entries,native,stocks,True)
            need(canonical(independent)==canonical(result),"scalar and modular products differ")
        return result

    source=replace(source,"        audits.append(rec)",
                   "        final = frontier(final,rec,helper['apply_delta'])\n        audits.append(rec)")
    source=replace(source,'initial_open=12,max_keys=2,','initial_open=4,max_keys=2,')
    source=replace(source,'translated_unit_gates=gates+[p])','translated_unit_gates=gates+[p,223,173])')
    source=replace(source,'engine["sift"] = bridge["accelerated_sift"](engine,binary,controls,negatives)',
                   'engine["sift"] = capture(bridge["accelerated_sift"](engine,binary,controls,negatives))')
    start=source.index("    need(len(audits)==1 and result")
    end=source.index("\n\ndef signed_projection",start)
    source=source[:start]+"    return report(result,native,stocks,engine,old73,prev,controls)\n"+source[end:]
    ns={"__file__":str(old/"replay.py"),"__name__":"frontier",
        "frontier":frontier,"capture":capture,"report":report}
    exec(compile(source,str(old/"replay.py"),"exec"),ns)
    result=ns["run"](args.inputs,paths,loads(read(old/"continuation.json",SCAFFOLD_PLAN)), "count",
                     (HERE/"census").resolve())
    raw=canonical(result)
    if args.verify_dir:
        need(raw==(args.verify_dir/"receipt.json").read_bytes(),"different independent product receipt")
        need(canonical(projections(raw))==(args.verify_dir/"projection_digests.json").read_bytes(),
             "different independently signed digests")
        print("independent product receipt and both signed projections verified")
    else:
        print(raw.decode(),end="")


if __name__=="__main__":
    main()
