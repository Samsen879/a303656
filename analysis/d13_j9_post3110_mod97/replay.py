#!/usr/bin/env python3
"""Original D13 j=9 continuation from pinned #3110 with native sparse CRT census."""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HEAD = "39c4e50761baa8104e2f75a5a6f0cfc0b53c55fa"
PINS = {
    "replay.py":"b707573e0b5a1120216a54094c2acf444a4fb306696374ad0575472692701161",
    "continuation.json":"ca67885b4af47292bb5f5d69edb16ea4a0abec8567f1ee91e6afd8cdf92d5214",
    "receipt.json":"a30160104057de9308fcee417177bd32aac3f4c211a99eb38677f8a5cd182611",
    "projection_digests.json":"3ec347649cfe094ba5f4acb8dfdd2a9548ad09c866821e2349109062af437e8a",
}
BRIDGE = "9a0625450697ade1fe708c28ad3192aeda6a4e95ef672f1529c9768b6f129357"
NATIVE_SOURCE = "5d80f47d47734f3be5544f40494e07bb5de6062d6b14292fd00129627c67a93d"
PRIORS = ("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063","3068",
          "3073","3078","3079","3085","3091","3094","3098","3105","3110")
HERE = Path(__file__).resolve().parent


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def read(path,pin):
    raw = path.read_bytes()
    need(digest(raw)==pin,f"wrong byte pin: {path}")
    return raw


def append_head(ledger,prior,seal,step,cfg,reducer):
    need(step["id"]=="3110" and step["commit"]==HEAD and
         step["receipt_sha256"]==PINS["receipt.json"] and seal["phase"]==9 and
         seal["source_commit"]==seal["policy"]["source_commit"]==cfg["source_commit"] and
         seal["policy"]["initial_open"]==step["before"] and
         canonical(prior)==canonical(seal["ledger_fold"]),"detached #3110 receipt")
    final,rec = reducer(ledger,seal,step)
    retired = prior["retired"]+rec["retired"]
    tests = prior["cumulative_stock_tests"]+rec["prior_stock_tests"]
    need(prior["new_keys_sha256"]==rec["old_keys_sha256"] and prior["after"]==rec["before"]
         and len(retired)==len({tuple(k) for k in retired})==prior["before"]-len(final),
         "conflicting or incomplete #3110 retirement")
    steps = prior["steps"]+[dict(id="3110",commit=HEAD,predecessor=cfg["source_commit"],
        receipt_sha256=PINS["receipt.json"],transition=rec,cumulative_retires=len(retired),
        cumulative_stock_tests=tests)]
    return final,dict(before=prior["before"],after=len(final),retired=retired,
        cumulative_retires=len(retired),cumulative_stock_tests=tests,steps=steps,
        old_keys_sha256=prior["old_keys_sha256"],new_keys_sha256=rec["new_keys_sha256"])


def check_trial_control(trace,result,native,p):
    item = trace[0]
    row = next(w for w in result["windows"] if w["E"]==item["E"])
    g,H,N,A,sigma = native
    E,u = item["E"],item["u"]
    e = E*u
    t = (g*N*pow(e,-1,p)-13*H*e)%p
    pair = ((sigma-t*t)%p,(sigma+52*A-t*t)%p)
    qr = {x*x%p for x in range(p)}
    el,eu = result["original_height"]
    need(el<=e<=eu and e%32==row["e_phase"][0] and e%3**19==row["e_phase"][1]
         and any(x not in qr for x in pair),"native negative failed literal radicand check")
    return dict(**item,key=row["key"],e=e,radicands=pair,literal_N_mod_e=N%e)


def run(root,paths,config,mode,binary):
    path = paths["3110"]
    raw = {n:read(path/n,h) for n,h in PINS.items()}
    prev10 = run_path(str(path/"replay.py"))
    cfg,seal = (loads(raw[n]) for n in ("continuation.json","receipt.json"))
    need(canonical(prev10["projection_digests"](seal))==raw["projection_digests.json"],
         "prior projection digests differ")
    old73pub = paths["3105"]
    raw73 = {n:read(old73pub/n,h) for n,h in prev10["PINS"].items()}
    pre10 = run_path(str(old73pub/"replay.py"))
    cfg05,seal05 = (loads(raw73[n]) for n in ("continuation.json","receipt.json"))
    need(canonical(pre10["projection_digests"](seal05))==raw73["projection_digests.json"],
         "oldest mod-73 projections differ")
    current,cfg98,seal98 = pre10["package"](paths["3098"],pre10["PINS"])
    head,cfg94,seal94 = pre10["package"](paths["3094"],current["PINS"])
    prev,cfg91,seal91 = pre10["package"](paths["3091"],head["PINS"])
    latest,cfg85,seal85 = prev["package"](paths["3085"],prev["PINS"])
    old79,cfg79,seal79 = latest["compact_package"](paths["3079"],latest["PINS"])
    old78,cfg78,seal78 = latest["compact_package"](paths["3078"],old79["PINS"])
    path73 = paths["3073"]/"replay.py"
    read(path73,old78["PINS"]["replay.py"])
    old73 = run_path(str(path73))
    cfg73 = loads(read(paths["3073"]/"continuation.json",old78["PINS"]["continuation.json"]))
    seal73 = loads(read(paths["3073"]/"receipt.json",old78["PINS"]["receipt.json"]))
    loader,seal68,cfg68,fold,plan,helper,pol,trust,raws = old73["load_head"](paths)
    seal63 = loads(read(paths["3063"]/"receipt.json",loader["SEAL_SHA"]))
    gates = seal["policy"]["translated_unit_gates"]
    cap,p = config["max_stock_tests"],config["trial_prime"]
    need(config["source_commit"]==HEAD and seal["open_after"]==12 and
         seal["source_commit"]==cfg["source_commit"]==prev10["HEAD"] and
         gates==config["baseline_primes"] and gates[-1]==73 and p==97 and p not in gates
         and config["max_keys"]==2 and 1<=cap<=30000,"wrong prior head, gate policy or cap")
    audits=[]

    def transition(ledger,policy):
        need(not audits and policy==pol,"wrong authenticated ledger entry")
        a,one = fold["fold"](ledger,plan["steps"],raws,trust,pol,helper["apply_delta"])
        b,two = loader["append_receipt"](a,one,cfg68["tail"],seal63,fold["HEAD"],helper["apply_delta"])
        c,three = old73["extend"](b,two,seal68,cfg73["tail"],cfg68,helper["apply_delta"])
        d,four = old78["append_seal"](c,three,seal73,cfg78["tail"],cfg73,helper["apply_delta"])
        e,five = old79["append_receipt"](d,four,seal78,cfg79["tail"],cfg78["source_commit"],helper["apply_delta"])
        f,six = latest["append_head"](e,five,seal79,cfg85["tail"],cfg79,helper["apply_delta"])
        h,seven = prev["append_current"](f,six,seal85,cfg91["tail"],cfg85,helper["apply_delta"])
        j,eight = head["append_head"](h,seven,seal91,cfg94["tail"],cfg91,helper["apply_delta"])
        k,nine = current["append_head"](j,eight,seal94,cfg98["tail"],cfg94,helper["apply_delta"])
        l,ten = pre10["append_head"](k,nine,seal98,cfg05["tail"],cfg98,helper["apply_delta"])
        o,eleven = prev10["append_head"](l,ten,seal05,cfg["tail"],cfg05,helper["apply_delta"])
        final,rec = append_head(o,eleven,seal,config["tail"],cfg,helper["apply_delta"])
        need(len(final)==rec["after"]==12 and rec["cumulative_retires"]==26,"wrong #3110 ledger")
        audits.append(rec)
        return final,dict(policy,source_commit=HEAD,initial_open=12,max_keys=2,
                   max_stock_tests=cap,translated_unit_gates=gates+[p])

    engine,wrapped = helper["load_engine"](paths["3059"]/"replay.py",transition)
    pathbridge = HERE/"native_bridge.py"
    read(pathbridge,BRIDGE)
    read(HERE/"census.cpp",NATIVE_SOURCE)
    bridge = run_path(str(pathbridge))
    controls,negatives = [],[]
    engine["sift"] = bridge["accelerated_sift"](engine,binary,controls,negatives)
    result,entries,native,stocks = engine["prepare"](root,paths,pol)
    need(len(audits)==1 and result["initially_open"]==12 and len(entries)==2 and
         len(controls)==2 and len(negatives)==1,"incomplete exact census")
    trial = old79["trial_audit"](result,native,p,cap)
    need(len(trial["allowed_e"])==20 and native[2]%p==0,"unexpected selected receiver table")
    gate_negative = check_trial_control(negatives,result,native,p)
    cover_negative = old73["cover_control"](result,engine)
    provenance = prev["stock_provenance"](root,result,native,stocks,cover_negative)
    if mode=="scalar":
        product_input = deepcopy(result)
        result = engine["stock_tests"](result,entries,native,stocks,False)
        if all(not b["stock_nonunits"] for w in result["windows"] for b in w["live_bands"]):
            independent = engine["stock_tests"](product_input,entries,native,stocks,True)
            need(canonical(independent)==canonical(result),"scalar and modular receipts differ")
    elif mode=="product":
        result = engine["stock_tests"](result,entries,native,stocks,True)
    result.update(source_commit=HEAD,engine_source_sha256=helper["ENGINE_SHA"],
        engine_with_ledger_hook_sha256=wrapped,ledger_fold=audits[0],trial_gate=trial,
        trial_negative=gate_negative,cover_negative=cover_negative,stock_provenance=provenance,
        native_census=dict(source_sha256=NATIVE_SOURCE,bridge_sha256=BRIDGE,python_controls=controls))
    return result


def signed_projection(result,key,whole):
    row = next(w for w in result["windows"] if tuple(w["key"])==tuple(key))
    return dict(source_commit=result["source_commit"],phase=result["phase"],
                original_height=result["original_height"],original_N_sha256=result["original_N_sha256"],
                stride=result["stride"],engine_source_sha256=result["engine_source_sha256"],
                input_ledger_sha256=result["ledger_fold"]["new_keys_sha256"],
                collective_receipt_sha256=whole,window=row)


def projection_digests(result,whole=None):
    whole = whole or digest(canonical(result))
    return dict(collective_receipt_sha256=whole,
        projections=[dict(key=w["key"],sha256=digest(canonical(signed_projection(result,w["key"],whole))))
                     for w in result["windows"]])


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--plan",type=Path,default=HERE/"continuation.json")
    p.add_argument("--native",type=Path,default=HERE/"census")
    for n in PRIORS:
        p.add_argument(f"--prior-{n}",type=Path,required=True)
    modes = p.add_mutually_exclusive_group()
    modes.add_argument("--count-only",action="store_true")
    modes.add_argument("--product-only",action="store_true")
    output = p.add_mutually_exclusive_group()
    output.add_argument("--key",nargs=2,type=int,metavar=("S","SIGN"))
    output.add_argument("--projection-digests",action="store_true")
    output.add_argument("--verify-dir",type=Path)
    args = p.parse_args()
    if args.verify_dir and not args.product_only:
        p.error("--verify-dir requires independent --product-only arithmetic")
    mode = "count" if args.count_only else "product" if args.product_only else "scalar"
    result = run(args.inputs,{n:getattr(args,f"prior_{n}") for n in PRIORS},
                 loads(args.plan.read_bytes()),mode,args.native.resolve())
    raw = canonical(result)
    whole = digest(raw)
    if args.verify_dir:
        need(raw==(args.verify_dir/"receipt.json").read_bytes() and
             canonical(projection_digests(result,whole))==(args.verify_dir/"projection_digests.json").read_bytes(),
             "combined receipt or projection digests differ")
        print("independent product replay matches combined receipt and both signed projections")
    elif args.key:
        print(canonical(signed_projection(result,args.key,whole)).decode(),end="")
    elif args.projection_digests:
        print(canonical(projection_digests(result,whole)).decode(),end="")
    else:
        print(raw.decode(),end="")
