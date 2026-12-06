#!/usr/bin/env python3
"""Original D13 j=9 continuation after the byte-pinned #3105 closure."""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HEAD = "cc79d13c3dc021b696dd9703aecadd17d654f6ac"
PINS = {
    "replay.py":"73ca747a5d943d4ede524f8b5d8dd3e517eb9a195ee8793c3ea463e969f1a6b2",
    "continuation.json":"4cba3e746dadff289f38323eba35319a37b3fe1c4ec36db10117a0b8e8d9b795",
    "receipt.json":"f1486aaa1c6286c204f73cfd29fac2f25feec36acd2dd7e7d74e12e5252687a5",
    "projection_digests.json":"90eed0c77a3ba52c1277d0ad3a03b081e8d3f74c080e8cd58cf2d1d53cb76e84",
}
PRIORS = ("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063","3068",
          "3073","3078","3079","3085","3091","3094","3098","3105")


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
    need(step["id"]=="3105" and step["commit"]==HEAD and
         step["receipt_sha256"]==PINS["receipt.json"] and seal["phase"]==9 and
         seal["source_commit"]==seal["policy"]["source_commit"]==cfg["source_commit"] and
         seal["policy"]["initial_open"]==step["before"] and
         canonical(prior)==canonical(seal["ledger_fold"]),"detached #3105 receipt")
    final,rec = reducer(ledger,seal,step)
    retired = prior["retired"]+rec["retired"]
    tests = prior["cumulative_stock_tests"]+rec["prior_stock_tests"]
    need(prior["new_keys_sha256"]==rec["old_keys_sha256"] and prior["after"]==rec["before"]
         and len(retired)==len({tuple(k) for k in retired})==prior["before"]-len(final),
         "conflicting or incomplete #3105 retirement")
    steps = prior["steps"]+[dict(id="3105",commit=HEAD,predecessor=cfg["source_commit"],
         receipt_sha256=PINS["receipt.json"],transition=rec,cumulative_retires=len(retired),
         cumulative_stock_tests=tests)]
    return final,dict(before=prior["before"],after=len(final),retired=retired,
        cumulative_retires=len(retired),cumulative_stock_tests=tests,steps=steps,
        old_keys_sha256=prior["old_keys_sha256"],new_keys_sha256=rec["new_keys_sha256"])


def run(root,paths,config,mode):
    path = paths["3105"]
    raw = {n:read(path/n,pin) for n,pin in PINS.items()}
    old = run_path(str(path/"replay.py"))
    cfg,seal = (loads(raw[n]) for n in ("continuation.json","receipt.json"))
    need(canonical(old["projection_digests"](seal))==raw["projection_digests.json"] and
         seal["source_commit"]==cfg["source_commit"]==old["HEAD"] and
         seal["open_after"]==14,"wrong published #3105 scope")
    current,cfg98,seal98 = old["package"](paths["3098"],old["PINS"])
    head,cfg94,seal94 = old["package"](paths["3094"],current["PINS"])
    prev,cfg91,seal91 = old["package"](paths["3091"],head["PINS"])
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
    cap = config["max_stock_tests"]
    need(config["source_commit"]==HEAD and gates==config["translated_unit_gates"] and
         gates[-1]==73 and config["max_keys"]==2 and 1<=cap<=30000,"wrong gate policy or budget")
    audits = []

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
        l,ten = old["append_head"](k,nine,seal98,cfg["tail"],cfg98,helper["apply_delta"])
        final,rec = append_head(l,ten,seal,config["tail"],cfg,helper["apply_delta"])
        need(len(final)==rec["after"]==14 and rec["cumulative_retires"]==24,"wrong #3105 ledger")
        audits.append(rec)
        return final,dict(policy,source_commit=HEAD,initial_open=14,max_keys=2,
            max_stock_tests=cap,translated_unit_gates=gates)

    engine,wrapped = helper["load_engine"](paths["3059"]/"replay.py",transition)
    result,entries,native,stocks = engine["prepare"](root,paths,pol)
    need(len(audits)==1 and result["initially_open"]==14 and len(entries)==2 and
         result["admitted"]<=cap,"incomplete exact admission")
    hist = latest["unit_histogram"](result,seal,native,73)
    negative = current["wrong_stock"](result,engine)
    provenance = prev["stock_provenance"](root,result,native,stocks,negative)
    if mode=="scalar":
        product_input = deepcopy(result)
        result = engine["stock_tests"](result,entries,native,stocks,False)
        if all(not b["stock_nonunits"] for w in result["windows"] for b in w["live_bands"]):
            independent = engine["stock_tests"](product_input,entries,native,stocks,True)
            need(canonical(independent)==canonical(result),
                 "scalar and independent modular product receipts differ")
    elif mode=="product":
        result = engine["stock_tests"](result,entries,native,stocks,True)
    result.update(source_commit=HEAD,engine_source_sha256=helper["ENGINE_SHA"],
        engine_with_ledger_hook_sha256=wrapped,ledger_fold=audits[0],
        mod73_audit=hist,stock_provenance=provenance,cover_negative=negative)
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
