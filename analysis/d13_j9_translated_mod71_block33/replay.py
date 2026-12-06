#!/usr/bin/env python3
"""Continue the native D13 ledger after #3091 with one exact trial census."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HEAD = "7f135b795027396c5b5df54f0e54d982847d5e3c"
PINS = {
    "replay.py":"07ac95a6874380506a4084f924a4d8008aa8720bd0c6dec33b02e1865c3b0356",
    "continuation.json":"6510bd274850ad504ca3e8b47decf8d7bd22db0a6d11cc58b5a349b9b5cbc14b",
    "receipt.json":"d04b985d260510f1394325f7ea5ca70194024b5a941430780613ebd623e69666",
    "projection_digests.json":"93694546f754e734e6eac3a2561e03e3cbc1c71e40eeb43cd2bf8624e546f3a1",
}
PRIOR_FOLD = ("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063",
              "3068","3073","3078","3079","3085","3091")


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def read(path,pin):
    raw = path.read_bytes()
    need(digest(raw)==pin,f"wrong immutable input: {path}")
    return raw


def append_head(ledger,prior,seal,step,cfg,reducer):
    need(step["id"]=="3091" and step["commit"]==HEAD
         and step["receipt_sha256"]==PINS["receipt.json"] and seal["phase"]==9
         and seal["source_commit"]==seal["policy"]["source_commit"]==cfg["source_commit"]
         and seal["policy"]["initial_open"]==step["before"]
         and canonical(prior)==canonical(seal["ledger_fold"]),"detached #3091 receipt")
    final,rec = reducer(ledger,seal,step)
    retired = prior["retired"]+rec["retired"]
    tests = prior["cumulative_stock_tests"]+rec["prior_stock_tests"]
    need(prior["new_keys_sha256"]==rec["old_keys_sha256"] and prior["after"]==rec["before"]
         and len(retired)==len({tuple(k) for k in retired})==prior["before"]-len(final),
         "conflicting or incomplete #3091 retirement")
    steps = prior["steps"]+[dict(id="3091",commit=HEAD,predecessor=cfg["source_commit"],
         receipt_sha256=PINS["receipt.json"],transition=rec,cumulative_retires=len(retired),
         cumulative_stock_tests=tests)]
    return final,dict(before=prior["before"],after=len(final),retired=retired,
        cumulative_retires=len(retired),cumulative_stock_tests=tests,steps=steps,
        old_keys_sha256=prior["old_keys_sha256"],new_keys_sha256=rec["new_keys_sha256"])


def negative_cover(result,engine):
    # The genuine two-edge row needs the common stock. One alternative alone is insufficient.
    row = next(w for w in result["windows"] if w["key"]==(55777,1))
    want = {(29,33),(32,33)}
    for band in row["live_bands"]:
        live = [x for x in band["orientations"] if not x["prior_cover"]]
        sig = {tuple(sorted(x["edge"])) for x in live}
        if sig==want:
            break
    else:
        raise ValueError("no original two-edge control band")
    cover = band["cover"]["blocks"]
    need(cover==(33,),"wrong original one-stock cover")
    engine["validate_cover"](live,cover)
    tests = []
    for stock in (29,32):
        missing = sorted({tuple(o["edge"]) for o in live if stock not in o["edge"]})
        try:
            engine["validate_cover"](live,(stock,))
        except ValueError as exc:
            need(str(exc)=="uncovered allocation" and missing,"wrong actual cover error")
            tests.append(dict(deleted=33,mutant=[stock],missing=missing))
        else:
            raise ValueError("incomplete cover passed")
    return dict(key=row["key"],r=band["r"],valid=cover,tests=tests)


def run(root,paths,config,mode):
    head = paths["3091"]
    raw = {name:read(head/name,h) for name,h in PINS.items()}
    prev = run_path(str(head/"replay.py"))
    cfg,seal = (loads(raw[n]) for n in ("continuation.json","receipt.json"))
    need(canonical(prev["projection_digests"](seal))==raw["projection_digests.json"],
         "prior compact hashes differ")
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
    p = config["trial_prime"]
    need(config["source_commit"]==HEAD and seal["open_after"]==20 and
         seal["source_commit"]==cfg["source_commit"]==prev["HEAD"] and
         gates==config["baseline_primes"] and p==71 and p not in gates and
         config["max_keys"]==2 and 1<=cap<=30000,"wrong source, cap or gate order")
    audit = []

    def transition(ledger,policy):
        need(not audit and policy==pol,"wrong authenticated entry ledger")
        a,one = fold["fold"](ledger,plan["steps"],raws,trust,pol,helper["apply_delta"])
        b,two = loader["append_receipt"](a,one,cfg68["tail"],seal63,fold["HEAD"],helper["apply_delta"])
        c,three = old73["extend"](b,two,seal68,cfg73["tail"],cfg68,helper["apply_delta"])
        d,four = old78["append_seal"](c,three,seal73,cfg78["tail"],cfg73,helper["apply_delta"])
        e,five = old79["append_receipt"](d,four,seal78,cfg79["tail"],cfg78["source_commit"],helper["apply_delta"])
        f,six = latest["append_head"](e,five,seal79,cfg85["tail"],cfg79,helper["apply_delta"])
        h,seven = prev["append_current"](f,six,seal85,cfg["tail"],cfg85,helper["apply_delta"])
        final,rec = append_head(h,seven,seal,config["tail"],cfg,helper["apply_delta"])
        need(len(final)==rec["after"]==20 and rec["cumulative_retires"]==18,"wrong #3091 ledger")
        audit.append(rec)
        return final,dict(policy,source_commit=HEAD,initial_open=20,max_keys=2,
                          max_stock_tests=cap,translated_unit_gates=gates+[p])

    engine,wrapped = helper["load_engine"](paths["3059"]/"replay.py",transition)
    result,entries,native,stocks = engine["prepare"](root,paths,pol)
    need(len(audit)==1 and result["initially_open"]==20 and len(entries)==2,"incomplete admission")
    trial = old79["trial_audit"](result,native,p,cap)
    path41 = paths["3041"]/"replay.py"
    read(path41,"02f045e99c25f717b5c61b71bf47d68f0dc62e108f293feb3857d0aa57fd2f41")
    pins = run_path(str(path41))["PINS"]
    neg_gate = old79["negative_control"](root,result,native,p,pins)
    neg_cover = negative_cover(result,engine)
    provenance = prev["stock_provenance"](root,result,native,stocks,neg_cover)
    if mode!="count":
        result = engine["stock_tests"](result,entries,native,stocks,mode=="product")
    result.update(source_commit=HEAD,engine_source_sha256=helper["ENGINE_SHA"],
        engine_with_ledger_hook_sha256=wrapped,ledger_fold=audit[0],trial_gate=trial,
        trial_negative=neg_gate,cover_negative=neg_cover,stock_provenance=provenance)
    return result


def signed_receipt(result,key):
    row = next(w for w in result["windows"] if tuple(w["key"])==tuple(key))
    return dict(source_commit=result["source_commit"],phase=result["phase"],
                original_height=result["original_height"],original_N_sha256=result["original_N_sha256"],
                stride=result["stride"],engine_source_sha256=result["engine_source_sha256"],
                input_ledger_sha256=result["ledger_fold"]["new_keys_sha256"],
                collective_receipt_sha256=digest(canonical(result)),window=row)


def projection_digests(result):
    return dict(collective_receipt_sha256=digest(canonical(result)),
                projections=[dict(key=w["key"],sha256=digest(canonical(signed_receipt(result,w["key"]))))
                             for w in result["windows"]])


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--plan",type=Path,default=Path(__file__).with_name("continuation.json"))
    for name in PRIOR_FOLD:
        p.add_argument(f"--prior-{name}",type=Path,required=True)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--count-only",action="store_true")
    mode.add_argument("--product-only",action="store_true")
    output = p.add_mutually_exclusive_group()
    output.add_argument("--key",nargs=2,type=int,metavar=("S","SIGN"))
    output.add_argument("--projection-digests",action="store_true")
    args = p.parse_args()
    how = "count" if args.count_only else "product" if args.product_only else "scalar"
    result = run(args.inputs,{n:getattr(args,f"prior_{n}") for n in PRIOR_FOLD},
                 loads(args.plan.read_bytes()),how)
    if args.key:
        result = signed_receipt(result,args.key)
    if args.projection_digests:
        result = projection_digests(result)
    print(canonical(result).decode(),end="")
