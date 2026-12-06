#!/usr/bin/env python3
"""Two original D13 signed keys after the authenticated #3117 receipt."""
from argparse import ArgumentParser
from array import array
from collections import Counter
from copy import deepcopy
from fractions import Fraction
from hashlib import sha256
from json import dumps, loads
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path

HERE = Path(__file__).resolve().parent
CHAIN = ("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063","3068",
         "3073","3078","3079","3085","3091","3094","3098","3105","3110")
LOCAL = {
    "replay.py": "3e5fe056d71e49fdf5190cd3ac507c8b34ced775beaf577f089d9bbe03db695a",
    "continuation.json": "1d8b324908f222077d4f6214c4aec9a91aed648976be9b70eff946e729244846",
    "receipt.json": "5bf5873f112bda5a472a1ebbeb6b2fe2b3d9b2adba13fda27264cbc08c579153",
    "projection_digests.json": "ae117c9d64101809780f31d6b4b92eb9e30968e7a359be16453491aec73adbb7",
}
HEAD = "a90227f0edccb2b539f3591a12aeec25519c1ba2"
CAP = 30000
PAIR = ((769,17),(289,17))


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(x):
    return sha256(x).hexdigest()


def read(path,expected):
    raw = path.read_bytes()
    need(digest(raw)==expected,f"wrong byte pin: {path}")
    return raw


def replace(source,needle,patch):
    need(source.count(needle)==1,"pinned source splice moved")
    return source.replace(needle,patch,1)


def choose_gate(result,native,selector,root):
    baseline = sum(w["counts"][-1] for w in result["windows"])
    if baseline<=CAP:
        return None,{},set(),{},baseline
    g,H,N,A,sigma = native
    floor = result["residual_floor"]
    gates = set(dict(loads((root/"signed-route.json").read_bytes())["gate_data"]))
    gates.update(result["policy"]["translated_unit_gates"])
    denominators = [w["E"] for w in result["windows"]]
    # Choose on normalized receiver density, before testing any actual address
    # at a new prime. Exactly one new histogram is taken, if needed.
    choices = []
    for p in range(83,258,2):
        if p in gates or any(p%q==0 for q in range(2,isqrt(p)+1)):
            continue
        if gcd(p,result["stride"])!=1 or any(E%p==0 for E in denominators):
            continue
        residues = {x*x%p for x in range(p)}
        m,h,l,v = (g*N%p,13*H%p,sigma%p,(sigma+52*A)%p)
        size = sum(all((C*e*e-(m-h*e*e)**2)%p in residues for C in (l,v)) for e in range(1,p))
        choices.append((Fraction(size,p),p,size))
    need(bool(choices),"no receiver unit gate")
    _,p,size = min(choices)
    table,allowed,translated = selector(p,denominators,gates,native,floor)
    need(len(allowed)==size and gcd(result["stride"],p)==1,
         "independent receiver score differs")
    return p,table,allowed,translated,baseline


def budget(result,candidates,native,selector,root):
    p,table,allowed,translated,baseline = choose_gate(result,native,selector,root)
    g,H,N,A,sigma = native
    stride = result["stride"]
    negative = None
    rows,entries = [],{}
    for w in result["windows"]:
        E=w["E"]
        group_counts=Counter()
        retained={}
        before=after=0
        counts=w["counts"]
        if p is not None:
            w["unit_gates"][p]=sorted(translated[E])
        for band in w["live_bands"]:
            start=band["live"]["first"]
            old=candidates.pop((E,band["r"]))
            need(len(old)==band["counts"][-1] and
                 digest(canonical(list(old)))==band["index_sha256"],"baseline sequence differs")
            if p is None:
                new=list(old)
            else:
                hist=Counter((start+stride*i)%p for i in old)
                new=[i for i in old if (start+stride*i)%p in translated[E]]
                count=sum(hist[r] for r in translated[E])
                need(len(old)==sum(hist.values()) and len(new)==count and
                     sum(hist[r] for r in range(1,p) if (E*r)%p in allowed)==count,
                     "one-gate histogram mismatch")
                band["counts"]=tuple(band["counts"])+(count,)
                band["index_sha256"]=digest(canonical(new))
                band["residue_histograms"][p]=sorted(hist.items())
                if negative is None:
                    i=next((i for i in old if (start+stride*i)%p not in translated[E]
                            and (start+stride*i)%p),None)
                    if i is not None:
                        u=start+stride*i
                        e=E*u
                        T=(g*N*pow(e,-1,p)-13*H*e)%p
                        rad=((sigma-T*T)%p,(sigma+52*A-T*T)%p)
                        el,eu=result["original_height"]
                        need(rad==table[e%p] and e%p not in allowed and el<=e<=eu and
                             (e%32,e%3**19)==tuple(w["e_phase"]),"bad new-gate control")
                        negative=dict(key=w["key"],r=band["r"],index=i,u=u,e=e,
                                      radicands=rad,N_mod_e=N%e)
            before+=len(old)
            after+=len(new)
            group_counts[band["cover"]["blocks"]]+=len(new)
            retained[band["r"]]=[(i,start+stride*i) for i in new]
        for group in w["groups"]:
            group["candidates"]=group_counts.pop(group["blocks"])
        need(not group_counts and before==counts[-1],"lost count or stock cover")
        if p is not None:
            w["counts"]=tuple(counts)+(after,)
        rows.append(dict(key=w["key"],before=before,after=after))
        entries[tuple(w["key"])]=retained
    final=sum(w["after"] for w in rows)
    need(not candidates and baseline==sum(w["before"] for w in rows)
         and (p is None or negative is not None),"incomplete one-gate ledger")
    gate_record=dict(prime=p,baseline=baseline,candidates=final,rows=rows)
    if p is not None:
        result["policy"]["translated_unit_gates"].append(p)
        gate_record.update(allowed_e=sorted(allowed),native_negative=negative,
                           receiver_constants=[g*N%p,13*H%p,sigma%p,(sigma+52*A)%p])
    result["admitted"]=final
    return gate_record,entries


def cover_control(result,engine,stocks):
    for window in result["windows"]:
        for band in window["live_bands"]:
            edges=[r for r in band["orientations"] if not r["prior_cover"]]
            required=band["cover"]["blocks"]
            if len(required)!=1 or not any(tuple(r["edge"])==required for r in edges):
                continue
            block=required[0]
            other=next(i for i in (29,30,31,32,33,35) if i!=block and gcd(stocks[i],stocks[block])==1)
            missing=sorted({tuple(r["edge"]) for r in edges if other not in r["edge"]})
            engine["validate_cover"](edges,required)
            try:
                engine["validate_cover"](edges,(other,))
            except ValueError as exc:
                need(str(exc)=="uncovered allocation" and required in missing,
                     "wrong stock substitution failure")
                return dict(key=window["key"],r=band["r"],valid=required,
                            tests=[dict(deleted=block,mutant=(other,),missing=missing)],
                            substitute_stock_sha256=engine["ihash"](stocks[other]))
            raise ValueError("incorrect native stock passed substitution")
    raise ValueError("missing singleton control")


def depth_two_control(result,native):
    row=next(w for w in result["windows"] if tuple(w["key"])==(289,17))
    E=row["E"]
    g,H,N,A,sigma=native
    p=17
    need(row["depth17"]==2 and N%p**2==E%p**2==0 and
         (E//p**2)%p and (N//p**2)%p,"wrong depth-two fixture")
    # The actual depth-one table for E/p is an adverse transfer control.
    squares={x*x%p for x in range(p)}
    good=[]
    changed=[]
    for u in range(1,p):
        w=E//p**2*u%p
        t2=g*(N//p**2)*pow(w,-1,p)%p
        pair=((sigma-t2*t2)%p,(sigma+52*A-t2*t2)%p)
        if all(x in squares for x in pair):
            good.append(u)
        t1=(g*(N//p**2)*pow(w,-1,p)-13*H*w)%p
        a1=(sigma%p,(1-t1*t1)%p)
        if all(a in squares for a in a1)!=all(a in squares for a in pair):
            changed.append(dict(u_mod17=u,depth_two=pair,wrong_depth_one=a1))
    need(good==row["allowed17"] and changed,"no native normalization control")
    return dict(key=row["key"],E=E,correct_allowed17=good,counterexample=changed[0])


def projections(raw):
    # JSON turns integer modulus keys into strings. Use the sealed bytes
    # for projection order, including the three-digit prime 223.
    result=loads(raw)
    seal=digest(raw)
    fields=("source_commit","phase","original_height","original_N_sha256","stride","engine_source_sha256")
    common={k:result[k] for k in fields}
    common.update(collective_receipt_sha256=seal,
                  input_ledger_sha256=result["ledger_3117"]["transition"]["new_keys_sha256"])
    return dict(collective_receipt_sha256=seal,projections=[
        dict(key=w["key"],sha256=digest(canonical(dict(common,window=w)))) for w in result["windows"]])


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--local",type=Path,default=HERE.parent/"D13_j9_post3110_prime97")
    modes=p.add_mutually_exclusive_group()
    modes.add_argument("--count-only",action="store_true")
    modes.add_argument("--product-only",action="store_true")
    p.add_argument("--verify-dir",type=Path)
    for n in CHAIN:
        p.add_argument(f"--prior-{n}",type=Path,required=True)
    a=p.parse_args()
    if a.verify_dir and not a.product_only:
        p.error("--verify-dir needs the independent product-only mode")
    paths={n:getattr(a,f"prior_{n}") for n in CHAIN}
    raw={name:read(a.local/name,h) for name,h in LOCAL.items()}
    seal=loads(raw["receipt.json"])
    local=run_path(str(a.local/"replay.py"))
    need(canonical(local["projection_digests"](seal))==raw["projection_digests.json"],
         "provisional projection mismatch")
    pending=[]
    candidates={}

    def planning(ledger,record,reducer):
        need(canonical(record)==canonical(seal["ledger_fold"]),"detached provisional receipt")
        step=dict(before=12,after=10,retire=[[13073,17],[3281,17]])
        keep,delta=reducer(ledger,seal,step)
        need(tuple(tuple(w["key"]) for w in keep[:2])==PAIR,"unexpected next ordered pair")
        retired=record["retired"]+delta["retired"]
        tests=record["cumulative_stock_tests"]+delta["prior_stock_tests"]
        need(record["new_keys_sha256"]==delta["old_keys_sha256"] and
             record["after"]==delta["before"] and len(retired)==len(set(retired))==28,
             "conflicting #3117 transition")
        step=dict(id="3117",commit=HEAD,predecessor=local["HEAD"],
                  receipt_sha256=LOCAL["receipt.json"],transition=delta,
                  cumulative_retires=len(retired),cumulative_stock_tests=tests)
        pending.append((step,dict(before=record["before"],after=len(keep),retired=retired,
                                 cumulative_retires=len(retired),cumulative_stock_tests=tests,
                                 steps=record["steps"]+[step],old_keys_sha256=record["old_keys_sha256"],
                                 new_keys_sha256=delta["new_keys_sha256"])))
        return keep

    def counted_sift(original):
        def wrapped(band,plan,gates,extra,t17,s,E,mods,ar,mixed):
            entries=original(band,plan,gates,extra,t17,s,E,mods,ar,mixed)
            key=(E,band["r"])
            need(key not in candidates,"duplicate native band")
            candidates[key]=array("Q",(i for i,_ in entries))
            return entries
        return wrapped

    def summarize(result,native,stocks,engine,old73,prev,controls):
        need(len(pending)==1 and result["initially_open"]==10 and
             tuple(tuple(w["key"]) for w in result["windows"])==PAIR and len(controls)==2,
             "invalid prepared scope")
        negative=cover_control(result,engine,stocks)
        owners=prev["stock_provenance"](a.inputs,result,native,stocks,negative)
        depth_control=depth_two_control(result,native)
        source=paths["3048"]/"replay.py"
        read(source,"290d45a3ac252573fb12506df59d173288953dc94c130fbb9dd9863683120191")
        gate,entries=budget(result,candidates,native,run_path(str(source))["select_gate"],a.inputs)
        native_count=dict(source_sha256=local["NATIVE_SOURCE"],bridge_sha256=local["BRIDGE"],
                          python_controls=controls)
        result.update(source_commit=HEAD,gate_budget=gate,stock_provenance=owners,
                      cover_negative=negative,depth_two_control=depth_control,
                      native_census=native_count)
        for w in result["windows"]:
            w["status"]="counted_only"
        if a.count_only or gate["candidates"]>CAP:
            if gate["candidates"]>CAP:
                result["status"]="open_over_budget"
            return result
        independent_input=deepcopy(result) if not a.product_only else None
        result=engine["stock_tests"](result,entries,native,stocks,a.product_only)
        if independent_input is not None and all(not b["stock_nonunits"] for w in result["windows"]
                                                 for b in w["live_bands"]):
            independent=engine["stock_tests"](independent_input,entries,native,stocks,True)
            need(canonical(independent)==canonical(result),"scalar and modular receipts disagree")
        return result

    source=raw["replay.py"].decode()
    source=replace(source,"        audits.append(rec)","        final = planning(final,rec,helper['apply_delta'])\n        audits.append(rec)")
    source=replace(source,"initial_open=12,max_keys=2,","initial_open=10,max_keys=2,")
    source=replace(source,"return final,dict(policy,source_commit=HEAD,initial_open=10,",
                   "return final,dict(policy,source_commit=PUBLISHED,initial_open=10,")
    source=replace(source,'engine["sift"] = bridge["accelerated_sift"](engine,binary,controls,negatives)',
                   'engine["sift"] = counted_sift(bridge["accelerated_sift"](engine,binary,controls,negatives))')
    first=source.index("    need(len(audits)==1 and result")
    last=source.index("\n\ndef signed_projection",first)
    source=source[:first]+"    result.update(engine_source_sha256=helper['ENGINE_SHA'],engine_with_ledger_hook_sha256=wrapped)\n    return summarize(result,native,stocks,engine,old73,prev,controls)\n"+source[last:]
    ns={"__file__":str(a.local/"replay.py"),"__name__":"count_only_preflight",
        "planning":planning,"counted_sift":counted_sift,"summarize":summarize,"PUBLISHED":HEAD}
    exec(compile(source,str(a.local/"replay.py"),"exec"),ns)
    result=ns["run"](a.inputs,paths,loads(raw["continuation.json"]),"count",(a.local/"census").resolve())
    result["ledger_3117"],result["ledger_fold"]=pending[0]
    raw_result=canonical(result)
    if a.verify_dir:
        need(raw_result==(a.verify_dir/"receipt.json").read_bytes(),
             "independent product receipt differs")
        need(canonical(projections(raw_result))==(a.verify_dir/"projection_digests.json").read_bytes(),
             "signed projection digests differ")
        print("independent product replay matches both signed projections")
    else:
        print(raw_result.decode(),end="")


if __name__=="__main__":
    main()
