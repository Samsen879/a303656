#!/usr/bin/env python3
"""Compact continuation from pinned D13 j=9 head #3094."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HEAD = "77cb3ae5d3abbe69b9b32027d04ac8eb82e55890"
PINS = {
    "replay.py":"ead52bd8020649cdb187468f03e0785d58ca4dab9079586d7cc08f40428ac322",
    "continuation.json":"e51d65c5c3ebff722f22dfa95620b02bb7ac27a5671c5124462883725d7f07e8",
    "receipt.json":"a7dfbdbeb4b8ddead62b54c0e5468ae7dc3c695878a4e44daa827a1e8692413b",
    "projection_digests.json":"d29300f47663a04f72c87e365b0bd8f4314f792b2ed67f562460f1556068be0d",
}
PRIORS = ("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063",
          "3068","3073","3078","3079","3085","3091","3094")


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def read(path,pin):
    raw = path.read_bytes()
    need(digest(raw)==pin,f"wrong immutable file: {path}")
    return raw


def append_head(ledger,prior,seal,step,cfg,reducer):
    need(step["id"]=="3094" and step["commit"]==HEAD and
         step["receipt_sha256"]==PINS["receipt.json"] and seal["phase"]==9 and
         seal["source_commit"]==seal["policy"]["source_commit"]==cfg["source_commit"] and
         seal["policy"]["initial_open"]==step["before"] and
         canonical(prior)==canonical(seal["ledger_fold"]),"detached #3094 receipt")
    final,rec = reducer(ledger,seal,step)
    retired = prior["retired"]+rec["retired"]
    tests = prior["cumulative_stock_tests"]+rec["prior_stock_tests"]
    need(prior["new_keys_sha256"]==rec["old_keys_sha256"] and prior["after"]==rec["before"]
         and len(retired)==len({tuple(k) for k in retired})==prior["before"]-len(final),
         "conflicting or incomplete #3094 retirement")
    steps = prior["steps"]+[dict(id="3094",commit=HEAD,predecessor=cfg["source_commit"],
        receipt_sha256=PINS["receipt.json"],transition=rec,cumulative_retires=len(retired),
        cumulative_stock_tests=tests)]
    return final,dict(before=prior["before"],after=len(final),retired=retired,
        cumulative_retires=len(retired),cumulative_stock_tests=tests,steps=steps,
        old_keys_sha256=prior["old_keys_sha256"],new_keys_sha256=rec["new_keys_sha256"])


def wrong_stock(result,engine):
    for row in result["windows"]:
        for band in row["live_bands"]:
            live = [x for x in band["orientations"] if not x["prior_cover"]]
            cover = band["cover"]["blocks"]
            if cover!=(31,) or not any(tuple(x["edge"])==(31,) for x in live):
                continue
            engine["validate_cover"](live,cover)
            missing = sorted({tuple(x["edge"]) for x in live if 29 not in x["edge"]})
            try:
                engine["validate_cover"](live,(29,))
            except ValueError as exc:
                need(str(exc)=="uncovered allocation" and (31,) in missing,
                     "wrong native negative-cover result")
                return dict(key=row["key"],r=band["r"],valid=cover,
                            tests=[dict(deleted=31,mutant=[29],missing=missing)])
            raise ValueError("wrong stock passed on actual singleton")
    raise ValueError("missing original singleton control")


def run(root,paths,config,mode):
    current = paths["3094"]
    raw = {n:read(current/n,pin) for n,pin in PINS.items()}
    head = run_path(str(current/"replay.py"))
    cfg,seal = (loads(raw[n]) for n in ("continuation.json","receipt.json"))
    need(canonical(head["projection_digests"](seal))==raw["projection_digests.json"],
         "prior signed projections differ")
    path91 = paths["3091"]
    read(path91/"replay.py",head["PINS"]["replay.py"])
    prev = run_path(str(path91/"replay.py"))
    cfg91 = loads(read(path91/"continuation.json",head["PINS"]["continuation.json"]))
    seal91 = loads(read(path91/"receipt.json",head["PINS"]["receipt.json"]))
    need(canonical(prev["projection_digests"](seal91))==
         read(path91/"projection_digests.json",head["PINS"]["projection_digests.json"]),
         "prior provenance projections differ")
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
    need(config["source_commit"]==HEAD and seal["open_after"]==18 and
         seal["source_commit"]==cfg["source_commit"]==head["HEAD"] and
         gates==config["translated_unit_gates"] and gates[-1]==71 and
         1<=config["max_keys"]<=2 and 1<=config["max_stock_tests"]<=30000,
         "wrong exact source, stock cap or gate order")
    audit = []

    def transition(ledger,policy):
        need(not audit and policy==pol,"wrong authenticated entry ledger")
        a,one = fold["fold"](ledger,plan["steps"],raws,trust,pol,helper["apply_delta"])
        b,two = loader["append_receipt"](a,one,cfg68["tail"],seal63,fold["HEAD"],helper["apply_delta"])
        c,three = old73["extend"](b,two,seal68,cfg73["tail"],cfg68,helper["apply_delta"])
        d,four = old78["append_seal"](c,three,seal73,cfg78["tail"],cfg73,helper["apply_delta"])
        e,five = old79["append_receipt"](d,four,seal78,cfg79["tail"],cfg78["source_commit"],helper["apply_delta"])
        f,six = latest["append_head"](e,five,seal79,cfg85["tail"],cfg79,helper["apply_delta"])
        h,seven = prev["append_current"](f,six,seal85,cfg91["tail"],cfg85,helper["apply_delta"])
        j,eight = head["append_head"](h,seven,seal91,cfg["tail"],cfg91,helper["apply_delta"])
        final,rec = append_head(j,eight,seal,config["tail"],cfg,helper["apply_delta"])
        need(len(final)==rec["after"]==18 and rec["cumulative_retires"]==20,"wrong #3094 ledger")
        audit.append(rec)
        return final,dict(policy,source_commit=HEAD,initial_open=18,max_keys=config["max_keys"],
            max_stock_tests=config["max_stock_tests"],translated_unit_gates=gates)

    engine,wrapped = helper["load_engine"](paths["3059"]/"replay.py",transition)
    result,entries,native,stocks = engine["prepare"](root,paths,pol)
    need(len(audit)==1 and result["initially_open"]==18 and
         result["admitted"]<=config["max_stock_tests"],"wrong exact admission")
    hist = latest["unit_histogram"](result,seal,native,71)
    negative = wrong_stock(result,engine)
    provenance = prev["stock_provenance"](root,result,native,stocks,negative)
    if mode!="count":
        result = engine["stock_tests"](result,entries,native,stocks,mode=="product")
    result.update(source_commit=HEAD,engine_source_sha256=helper["ENGINE_SHA"],
        engine_with_ledger_hook_sha256=wrapped,ledger_fold=audit[0],
        mod71_audit=hist,stock_provenance=provenance,cover_negative=negative)
    return result


def signed_projection(result,key,whole_sha):
    row = next(w for w in result["windows"] if tuple(w["key"])==tuple(key))
    return dict(source_commit=result["source_commit"],phase=result["phase"],
                original_height=result["original_height"],original_N_sha256=result["original_N_sha256"],
                stride=result["stride"],engine_source_sha256=result["engine_source_sha256"],
                input_ledger_sha256=result["ledger_fold"]["new_keys_sha256"],
                collective_receipt_sha256=whole_sha,window=row)


def projection_digests(result,whole_sha=None):
    whole_sha = whole_sha or digest(canonical(result))
    return dict(collective_receipt_sha256=whole_sha,
        projections=[dict(key=w["key"],sha256=digest(canonical(signed_projection(result,w["key"],whole_sha))))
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
