#!/usr/bin/env python3
"""Compact D13 j=9 continuation of the byte-pinned #3079 ledger."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HEAD = "90b1c3410a907218d8229e50a39d187f4a221d5a"
PINS = {
    "replay.py":"e0818169473c0f21a6607fc7e17bf77e5f18386901a6a51ac4dec9e051133a7a",
    "continuation.json":"d64564300afbbee8c80cff4dd305dc59cfffc8fc2e1e66b61aef1e407214ec69",
    "receipt.json":"04ca5370a6d156f4d69e66aef8bb58272fbd87cefa451609df8b5aaa962216ef",
    "projection_digests.json":"c63c0c0d3775c231020764d35fd5290488ab6efcdb578691f283d8b1157e04a2",
}
PRIORS = ("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063","3068","3073","3078","3079")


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


def compact_package(path,pins):
    data = {n:read(path/n,pin) for n,pin in pins.items()}
    module = run_path(str(path/"replay.py"))
    cfg,seal = (loads(data[n]) for n in ("continuation.json","receipt.json"))
    need(canonical(module["projection_digests"](seal))==data["projection_digests.json"],
         "compact projection digest disagrees")
    return module,cfg,seal


def append_head(ledger,prior,seal,step,cfg,reducer):
    need(step["id"]=="3079" and step["commit"]==HEAD and
         step["receipt_sha256"]==PINS["receipt.json"] and seal["phase"]==9 and
         seal["source_commit"]==seal["policy"]["source_commit"]==cfg["source_commit"] and
         seal["policy"]["initial_open"]==step["before"] and
         canonical(prior)==canonical(seal["ledger_fold"]),"detached #3079 receipt")
    final,rec = reducer(ledger,seal,step)
    retired = prior["retired"]+rec["retired"]
    tests = prior["cumulative_stock_tests"]+rec["prior_stock_tests"]
    need(prior["new_keys_sha256"]==rec["old_keys_sha256"] and prior["after"]==rec["before"]
         and len(retired)==len({tuple(k) for k in retired})==prior["before"]-len(final),
         "conflicting or incomplete retirement")
    steps = prior["steps"]+[dict(id="3079",commit=HEAD,predecessor=cfg["source_commit"],
         receipt_sha256=PINS["receipt.json"],transition=rec,cumulative_retires=len(retired),
         cumulative_stock_tests=tests)]
    return final,dict(before=prior["before"],after=len(final),retired=retired,
        cumulative_retires=len(retired),cumulative_stock_tests=tests,steps=steps,
        old_keys_sha256=prior["old_keys_sha256"],new_keys_sha256=rec["new_keys_sha256"])


def unit_histogram(result,prior,native,p):
    g,H,N,A,sigma = native
    qr = {x*x%p for x in range(p)}
    allowed_e = {e for e in range(1,p)
                 if all((C*e*e-(g*N-13*H*e*e)**2)%p in qr for C in (sigma,sigma+52*A))}
    need(sorted(allowed_e)==prior["trial_gate"]["allowed_e"],"pinned receiver table differs")
    rows = []
    for row in result["windows"]:
        E = row["E"]
        U = set(row["unit_gates"][p])
        need(p<result["residual_floor"] and E%p!=0 and N%E==0 and
             {E*u%p for u in U}==allowed_e,"unverified current denominator translation")
        counts = Counter()
        for band in row["live_bands"]:
            h = dict(band["residue_histograms"][p])
            need(sum(h.values())==band["counts"][-2] and
                 sum(h.get(r,0) for r in U)==band["counts"][-1],"wrong live-band histogram")
            counts.update(h)
        need(sum(counts.values())==row["counts"][-2] and
             sum(counts[r] for r in U)==row["counts"][-1],"wrong whole-key histogram")
        rows.append(dict(key=row["key"],before=row["counts"][-2],after=row["counts"][-1],
                         histogram=sorted(counts.items())))
    return dict(prime=p,allowed_e=sorted(allowed_e),rows=rows)


def negative_cover(result,engine):
    row,band = next((row,b) for row in result["windows"] for b in row["live_bands"]
                    if len(b["cover"]["blocks"])>1)
    blocks = band["cover"]["blocks"]
    live = [x for x in band["orientations"] if not x["prior_cover"]]
    engine["validate_cover"](live,blocks)
    controls = []
    for x in blocks:
        mutant = tuple(b for b in blocks if b!=x)
        missing = sorted({tuple(o["edge"]) for o in live if set(o["edge"]).isdisjoint(mutant)})
        try:
            engine["validate_cover"](live,mutant)
        except ValueError as exc:
            need(str(exc)=="uncovered allocation" and missing,"wrong negative-control error")
            controls.append(dict(deleted=x,mutant=mutant,missing=missing))
        else:
            raise ValueError("incomplete original cover was accepted")
    return dict(key=row["key"],r=band["r"],actual_blocks=blocks,controls=controls)


def run(root,paths,config,mode):
    latest,cfg,seal = compact_package(paths["3079"],PINS)
    compact,cfg78,seal78 = compact_package(paths["3078"],latest["PINS"])
    read(paths["3073"]/"replay.py",compact["PINS"]["replay.py"])
    old = run_path(str(paths["3073"]/"replay.py"))
    cfg73 = loads(read(paths["3073"]/"continuation.json",compact["PINS"]["continuation.json"]))
    seal73 = loads(read(paths["3073"]/"receipt.json",compact["PINS"]["receipt.json"]))
    loader,seal68,cfg68,fold,plan,helper,pol,trust,raws = old["load_head"](paths)
    seal63 = loads(read(paths["3063"]/"receipt.json",loader["SEAL_SHA"]))
    old_primes = seal["policy"]["translated_unit_gates"]
    need(seal["source_commit"]==cfg["source_commit"]==latest["HEAD"] and seal["open_after"]==24
         and config["source_commit"]==HEAD and config["translated_unit_gates"]==old_primes
         and old_primes[-1]==67 and 1<=config["max_keys"]<=2 and
         1<=config["max_stock_tests"]<=30000,"inadmissible scope, cap or gate list")
    audit = []

    def transition(ledger,policy):
        need(not audit and policy==pol,"wrong authenticated entry ledger")
        a,one = fold["fold"](ledger,plan["steps"],raws,trust,pol,helper["apply_delta"])
        b,two = loader["append_receipt"](a,one,cfg68["tail"],seal63,fold["HEAD"],helper["apply_delta"])
        c,three = old["extend"](b,two,seal68,cfg73["tail"],cfg68,helper["apply_delta"])
        d,four = compact["append_seal"](c,three,seal73,cfg78["tail"],cfg73,helper["apply_delta"])
        e,five = latest["append_receipt"](d,four,seal78,cfg["tail"],cfg78["source_commit"],helper["apply_delta"])
        final,record = append_head(e,five,seal,config["tail"],cfg,helper["apply_delta"])
        need(len(final)==record["after"]==24 and record["cumulative_retires"]==14,
             "wrong exact #3079 ledger")
        audit.append(record)
        return final,dict(policy,source_commit=HEAD,initial_open=24,max_keys=config["max_keys"],
            max_stock_tests=config["max_stock_tests"],translated_unit_gates=old_primes)

    engine,wrapped = helper["load_engine"](paths["3059"]/"replay.py",transition)
    result,entries,native,stocks = engine["prepare"](root,paths,pol)
    need(len(audit)==1 and result["initially_open"]==24 and
         result["admitted"]<=config["max_stock_tests"],"wrong final stock admission")
    hist = unit_histogram(result,seal,native,67)
    negative = negative_cover(result,engine)
    if mode!="count":
        result = engine["stock_tests"](result,entries,native,stocks,mode=="product")
    result.update(source_commit=HEAD,engine_source_sha256=helper["ENGINE_SHA"],
        engine_with_ledger_hook_sha256=wrapped,ledger_fold=audit[0],
        mod67_audit=hist,multiblock_negative=negative)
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
    for n in PRIORS:
        p.add_argument(f"--prior-{n}",type=Path,required=True)
    modes = p.add_mutually_exclusive_group()
    modes.add_argument("--count-only",action="store_true")
    modes.add_argument("--product-only",action="store_true")
    output = p.add_mutually_exclusive_group()
    output.add_argument("--key",nargs=2,type=int,metavar=("S","SIGN"))
    output.add_argument("--projection-digests",action="store_true")
    args = p.parse_args()
    mode = "count" if args.count_only else "product" if args.product_only else "scalar"
    result = run(args.inputs,{n:getattr(args,f"prior_{n}") for n in PRIORS},loads(args.plan.read_bytes()),mode)
    if args.key:
        result = signed_receipt(result,args.key)
    if args.projection_digests:
        result = projection_digests(result)
    print(canonical(result).decode(),end="")
