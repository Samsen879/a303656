#!/usr/bin/env python3
"""Advance the pinned #3059 ledger and invoke the same band/stock engine."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from pathlib import Path

ENGINE_COMMIT = "fd450f7bbdf1a590ee185e00951e71cecff76214"
ENGINE_SHA = "1797ae464d57e382e6055640a80a964e43e917755bfcb80203eb671827b3adeb"
BASE_PLAN_SHA = "98a1ed561b361b1ff9922a59bb662e9ddc0282408903b6da7bdbe6449739bad4"
CLOSURE_SHA = "3245971b2dcd24f65b12105c00c1eab8a2f8b85f335b8ad58c70042db306d985"
CHAIN = ("3035","3038","3041","3044","3048","3052","3056","3059")
ANCHOR = (
    b'    need(len(ledger)==len({tuple(r["key"]) for r in ledger})==38==policy["initial_open"],\n'
    b'         "prior open ledger differs")\n'
)
CALL = b"    ledger,policy = apply_audited_delta(ledger,policy)\n"


def need(ok,message):
    if not ok:
        raise ValueError(message)


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(data):
    return sha256(data).hexdigest()


def pinned(path,expected):
    raw = path.read_bytes()
    need(digest(raw)==expected,f"wrong pinned file: {path}")
    return raw


def apply_delta(ledger,closure,delta):
    """Authenticate one state transition without rebuilding the prior stock tests."""
    keys = [tuple(x["key"]) for x in ledger]
    before = delta["before"]
    after = delta["after"]
    need(len(set(keys))==len(keys)==before==closure["initially_open"]
         and closure["open_after"]==after,"wrong consecutive ledger counts")
    retired = []
    for w in closure["windows"]:
        if w["status"]!="signed_key_excluded":
            continue
        need(w["unresolved"]==[] and w["stock_tests"]==w["counts"][-1] and
             sum(g["candidates"] for g in w["groups"])==w["stock_tests"] and
             sum(b["counts"][-1] for b in w["live_bands"])==w["stock_tests"] and
             all(g["product_gcd"]==1 for g in w["groups"]) and
             all(b["product_gcd"]==1 and b["stock_nonunits"]==[] for b in w["live_bands"]),
             "prior exclusion did not authenticate")
        retired.append(tuple(w["key"]))
    need(retired==[tuple(k) for k in delta["retire"]] and len(set(retired))==before-after
         and set(retired)<=set(keys) and
         sum(w.get("stock_tests",0) for w in closure["windows"])==closure["stock_tests"],
         "wrong or duplicate retired keys")
    keep = [r for r in ledger if tuple(r["key"]) not in set(retired)]
    kept = [tuple(r["key"]) for r in keep]
    need(len(keep)==after,"ledger transition does not conserve key count")
    audit = dict(before=before,after=after,retired=retired,old_keys_sha256=digest(canonical(keys)),
                 new_keys_sha256=digest(canonical(kept)),prior_stock_tests=closure["stock_tests"])
    return keep,audit


def load_engine(path,transition):
    raw = pinned(path,ENGINE_SHA)
    need(raw.count(ANCHOR)==1 and CALL not in raw,"engine splice anchor is not unique")
    adapted = raw.replace(ANCHOR,ANCHOR+CALL,1)
    need(adapted.replace(ANCHOR+CALL,ANCHOR,1)==raw,"the engine differs outside the ledger hook")
    namespace = {"__name__":"pinned_3059_engine","__file__":str(path),
                 "apply_audited_delta":transition}
    exec(compile(adapted,str(path),"exec"),namespace)
    return namespace,digest(adapted)


def run(root,paths,delta,mode):
    head = paths["3059"]
    base = loads(pinned(head/"plan.json",BASE_PLAN_SHA))
    closure = loads(pinned(head/"receipt.json",CLOSURE_SHA))
    need(delta["source_commit"]==ENGINE_COMMIT and delta["before"]==38 and delta["after"]==36
         and delta["closure_receipt_sha256"]==CLOSURE_SHA and 1<=delta["max_keys"]<=2
         and 1<=delta["max_stock_tests"]<=30000 and delta["translated_unit_gates"]
         and len(set(delta["translated_unit_gates"]))==len(delta["translated_unit_gates"])
         and closure["policy"]==base and closure["source_commit"]==base["source_commit"],
         "unpinned or inadmissible ledger delta")
    audit = []

    def transition(ledger,policy):
        need(not audit and policy==base,"repeated hook or wrong verified input policy")
        led,record = apply_delta(ledger,closure,delta)
        audit.append(record)
        overrides = {k:delta[k] for k in ("max_keys","max_stock_tests","translated_unit_gates")}
        return led,dict(policy,initial_open=delta["after"],source_commit=ENGINE_COMMIT,**overrides)

    engine,adapted_sha = load_engine(head/"replay.py",transition)
    result,entries,native,stocks = engine["prepare"](root,paths,base)
    need(len(audit)==1 and result["initially_open"]==delta["after"] and
         result["admitted"]<=delta["max_stock_tests"],"ledger injection or budget differs")
    if mode!="count":
        result = engine["stock_tests"](result,entries,native,stocks,mode=="product")
    result.update(source_commit=ENGINE_COMMIT,engine_source_sha256=ENGINE_SHA,
                  engine_with_ledger_hook_sha256=adapted_sha,ledger_audit=audit[0],
                  closure_receipt_sha256=CLOSURE_SHA)
    return result


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--delta",type=Path,default=Path(__file__).with_name("ledger_delta.json"))
    for n in CHAIN:
        p.add_argument(f"--prior-{n}",type=Path,required=True)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--count-only",action="store_true")
    mode.add_argument("--product-only",action="store_true")
    args = p.parse_args()
    mode = "count" if args.count_only else "product" if args.product_only else "scalar"
    result = run(args.inputs,{n:getattr(args,f"prior_{n}") for n in CHAIN},
                 loads(args.delta.read_bytes()),mode)
    print(canonical(result).decode(),end="")
