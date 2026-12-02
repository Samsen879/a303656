#!/usr/bin/env python3
"""Continue the original D13 j=9 ledger from pinned #3098."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HEAD = "f53f81a261baaec4e28b780539c01276be5e50f7"
PINS = {
    "replay.py":"05d158aed2d9eaa50b8d38e8a2c9a2e6a3f4f0d83baf1dcdbac996214e47c0e9",
    "continuation.json":"c755c1ebe519a4e01bdc8ec30b35ddf7422eecc6967669d7b463569927cc2295",
    "receipt.json":"4d37c9f5fa1dfb2aa3345ffc12ea7bee8972fca2b84264b6bdd4228a67b1a52f",
    "projection_digests.json":"d8ea0dd144078cc053629db22186d4073e73afc30ca62edc25125752f7608fc5",
}
PRIORS = ("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063",
          "3068","3073","3078","3079","3085","3091","3094","3098")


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


def package(path,pins):
    raw = {n:read(path/n,pin) for n,pin in pins.items()}
    module = run_path(str(path/"replay.py"))
    cfg,seal = (loads(raw[n]) for n in ("continuation.json","receipt.json"))
    need(canonical(module["projection_digests"](seal))==raw["projection_digests.json"],
         "compact signed projection digests disagree")
    return module,cfg,seal


def append_head(ledger,prior,seal,step,cfg,reducer):
    need(step["id"]=="3098" and step["commit"]==HEAD and
         step["receipt_sha256"]==PINS["receipt.json"] and seal["phase"]==9 and
         seal["source_commit"]==seal["policy"]["source_commit"]==cfg["source_commit"] and
         seal["policy"]["initial_open"]==step["before"] and
         canonical(prior)==canonical(seal["ledger_fold"]),"detached #3098 receipt")
    final,rec = reducer(ledger,seal,step)
    retired = prior["retired"]+rec["retired"]
    tests = prior["cumulative_stock_tests"]+rec["prior_stock_tests"]
    need(prior["new_keys_sha256"]==rec["old_keys_sha256"] and prior["after"]==rec["before"]
         and len(retired)==len({tuple(k) for k in retired})==prior["before"]-len(final),
         "conflicting or incomplete #3098 retirement")
    steps = prior["steps"]+[dict(id="3098",commit=HEAD,predecessor=cfg["source_commit"],
          receipt_sha256=PINS["receipt.json"],transition=rec,cumulative_retires=len(retired),
          cumulative_stock_tests=tests)]
    return final,dict(before=prior["before"],after=len(final),retired=retired,
        cumulative_retires=len(retired),cumulative_stock_tests=tests,steps=steps,
        old_keys_sha256=prior["old_keys_sha256"],new_keys_sha256=rec["new_keys_sha256"])


def run(root,paths,config,mode):
    current,cfg,seal = package(paths["3098"],PINS)
    head,cfg94,seal94 = package(paths["3094"],current["PINS"])
    prev,cfg91,seal91 = package(paths["3091"],head["PINS"])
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
    cap,p = (config[k] for k in ("max_stock_tests","trial_prime"))
    need(config["source_commit"]==HEAD and seal["open_after"]==16 and
         seal["source_commit"]==cfg["source_commit"]==current["HEAD"] and
         gates==config["baseline_primes"] and gates[-1]==71 and p==73 and p not in gates
         and config["max_keys"]==2 and 1<=cap<=30000,"wrong native source, gate order or cap")
    audits = []

    def transition(ledger,policy):
        need(not audits and policy==pol,"wrong authenticated entry ledger")
        a,one = fold["fold"](ledger,plan["steps"],raws,trust,pol,helper["apply_delta"])
        b,two = loader["append_receipt"](a,one,cfg68["tail"],seal63,fold["HEAD"],helper["apply_delta"])
        c,three = old73["extend"](b,two,seal68,cfg73["tail"],cfg68,helper["apply_delta"])
        d,four = old78["append_seal"](c,three,seal73,cfg78["tail"],cfg73,helper["apply_delta"])
        e,five = old79["append_receipt"](d,four,seal78,cfg79["tail"],cfg78["source_commit"],helper["apply_delta"])
        f,six = latest["append_head"](e,five,seal79,cfg85["tail"],cfg79,helper["apply_delta"])
        h,seven = prev["append_current"](f,six,seal85,cfg91["tail"],cfg85,helper["apply_delta"])
        j,eight = head["append_head"](h,seven,seal91,cfg94["tail"],cfg91,helper["apply_delta"])
        k,nine = current["append_head"](j,eight,seal94,cfg["tail"],cfg94,helper["apply_delta"])
        final,rec = append_head(k,nine,seal,config["tail"],cfg,helper["apply_delta"])
        need(len(final)==rec["after"]==16 and rec["cumulative_retires"]==22,"wrong #3098 ledger")
        audits.append(rec)
        return final,dict(policy,source_commit=HEAD,initial_open=16,max_keys=2,max_stock_tests=cap,
                          translated_unit_gates=gates+[p])

    engine,wrapped = helper["load_engine"](paths["3059"]/"replay.py",transition)
    result,entries,native,stocks = engine["prepare"](root,paths,pol)
    need(len(audits)==1 and result["initially_open"]==16 and len(entries)==2,"incomplete exact admission")
    trial = old79["trial_audit"](result,native,p,cap)
    path41 = paths["3041"]/"replay.py"
    read(path41,"02f045e99c25f717b5c61b71bf47d68f0dc62e108f293feb3857d0aa57fd2f41")
    pins = run_path(str(path41))["PINS"]
    gate_negative = old79["negative_control"](root,result,native,p,pins)
    cover_negative = current["wrong_stock"](result,engine)
    provenance = prev["stock_provenance"](root,result,native,stocks,cover_negative)
    if mode!="count":
        result = engine["stock_tests"](result,entries,native,stocks,mode=="product")
    result.update(source_commit=HEAD,engine_source_sha256=helper["ENGINE_SHA"],
        engine_with_ledger_hook_sha256=wrapped,ledger_fold=audits[0],trial_gate=trial,
        trial_negative=gate_negative,cover_negative=cover_negative,stock_provenance=provenance)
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
    p.add_argument("--plan",type=Path,default=Path(__file__).with_name("continuation.json"))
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
    result = run(args.inputs,{n:getattr(args,f"prior_{n}") for n in PRIORS},loads(args.plan.read_bytes()),mode)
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
