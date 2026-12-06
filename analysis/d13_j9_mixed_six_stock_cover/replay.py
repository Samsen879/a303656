#!/usr/bin/env python3
"""Extend the byte-pinned D13 j=9 ledger through #3068."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HEAD = "2873337939ace1136df074d6c8535d7431b40bad"
PINS = {
    "replay.py":"a29fe9e49689036ca3d8ca5800a7e5516e5c1d42440eb372b0471eb835c1c0ce",
    "continuation.json":"9a7920405321b9588ec4948c0a6689fd8dc30251c4a0fb9c09e6bfbf8cfba264",
    "receipt.json":"8b5f60e30b4371f253e4c4cec7be15b665f66e191e7a467374cb88515fee4aa4",
    "key_166753_1.json":"b3b1f59dc66bff2beea9215bb889b78ceb4b6cb992d954680b8889e6bf85ca45",
    "key_9809_1.json":"aa93adf5980730d583e1f5e8f8969d73583156f4427a6b13769b3bd03c62b142",
}
PRIOR_FOLD = ("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063","3068")


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def read(path,pin):
    raw = path.read_bytes()
    need(digest(raw)==pin,f"wrong pinned input: {path}")
    return raw


def load_head(paths):
    path = paths["3068"]
    contents = {name:read(path/name,pin) for name,pin in PINS.items()}
    loader = run_path(str(path/"replay.py"))
    seal = loads(contents["receipt.json"])
    cfg = loads(contents["continuation.json"])
    p,plan,_,engine,baseline,trust,raws = loader["load_pins"](paths)
    need(cfg["source_commit"]==seal["source_commit"]==loader["HEAD"] and
         seal["engine_source_sha256"]==engine["ENGINE_SHA"] and seal["open_after"]==30
         and seal["gate_selection"]["used_prime"]==59,"wrong pinned engine, scope or gate")
    for row in seal["windows"]:
        name = "key_%d_%d.json"%tuple(row["key"])
        need(canonical(loader["signed_receipt"](seal,row["key"]))==contents[name],
             "signed prior receipt differs from its collective record")
    return loader,seal,cfg,p,plan,engine,baseline,trust,raws


def extend(ledger,prior,seal,step,cfg,reducer):
    need(step["id"]=="3068" and step["commit"]==HEAD
         and step["receipt_sha256"]==PINS["receipt.json"] and seal["phase"]==9
         and seal["policy"]["source_commit"]==seal["source_commit"]==cfg["source_commit"]
         and seal["policy"]["initial_open"]==step["before"]
         and canonical(prior)==canonical(seal["ledger_fold"]),"detached #3068 closure")
    new,record = reducer(ledger,seal,step)
    retired = prior["retired"]+record["retired"]
    tests = prior["cumulative_stock_tests"]+record["prior_stock_tests"]
    need(record["old_keys_sha256"]==prior["new_keys_sha256"]
         and prior["after"]==record["before"] and len(retired)==len({tuple(k) for k in retired})
         and len(retired)==prior["before"]-len(new),"incomplete or conflicting #3068 retirement")
    steps = prior["steps"]+[dict(id="3068",commit=HEAD,predecessor=cfg["source_commit"],
              receipt_sha256=PINS["receipt.json"],transition=record,
              cumulative_stock_tests=tests,cumulative_retires=len(retired))]
    return new,dict(before=prior["before"],after=len(new),retired=retired,
             cumulative_retires=len(retired),cumulative_stock_tests=tests,steps=steps,
             old_keys_sha256=prior["old_keys_sha256"],new_keys_sha256=record["new_keys_sha256"])


def histogram_audit(result,seal,native):
    p = 59
    g,H,N,A,sigma = native
    qr = {x*x%p for x in range(p)}
    # Independently form the cleared radicands on the receiver e classes.
    allowed_e = {e for e in range(1,p)
                 if all((C*e*e-(g*N-13*H*e*e)**2)%p in qr for C in (sigma,sigma+52*A))}
    need(len(allowed_e)==20,"true receiver mod-59 table differs")
    for row in seal["windows"]:
        E = row["E"]
        actual = {E*u%p for u in row["unit_gates"][str(p)]}
        need(actual==allowed_e,"pinned unit receiver table differs")
    controls = []
    for row in result["windows"]:
        E = row["E"]
        allow_u = set(row["unit_gates"][p])
        need(N%E==0 and E%p!=0 and p<result["residual_floor"]
             and {E*u%p for u in allow_u}==allowed_e,"illegal denominator translation")
        total = Counter()
        for band in row["live_bands"]:
            hist = dict(band["residue_histograms"][p])
            need(sum(hist.values())==band["counts"][-2]
                 and sum(hist.get(u,0) for u in allow_u)==band["counts"][-1],
                 "intermediate exact mod-59 histogram disagrees")
            total.update(hist)
        need(sum(total.values())==row["counts"][-2] and
             sum(total[u] for u in allow_u)==row["counts"][-1],"whole mod-59 histogram disagrees")
        controls.append(dict(key=row["key"],hist=sorted(total.items()),
                             before=row["counts"][-2],after=row["counts"][-1]))
    return dict(modulus=p,allowed_e=sorted(allowed_e),rows=controls)


def cover_control(result,engine):
    # Pick a real allocation requiring two or more stocks, then remove one.
    options = [(row,band) for row in result["windows"] for band in row["live_bands"]
               if len(band["cover"]["blocks"])>1]
    need(options,"expected original multiblock negative control")
    row,band = max(options,key=lambda x:len(x[1]["cover"]["blocks"]))
    blocks = band["cover"]["blocks"]
    active = [edge for edge in band["orientations"] if not edge["prior_cover"]]
    engine["validate_cover"](active,blocks)
    trials = []
    for b in blocks:
        mutant = tuple(k for k in blocks if k!=b)
        missing = sorted({tuple(edge["edge"]) for edge in active
                          if not set(edge["edge"]).intersection(mutant)})
        try:
            engine["validate_cover"](active,mutant)
        except ValueError as exc:
            need(str(exc)=="uncovered allocation" and missing,"wrong missing-block control")
            trials.append(dict(deleted=b,mutant=mutant,missing=missing))
        else:
            raise ValueError("incomplete original multiblock cover was accepted")
    return dict(key=row["key"],r=band["r"],valid=blocks,tests=trials)


def run(root,paths,config,mode):
    loader,seal,cfg,p,plan,helper,baseline,trust,raws = load_head(paths)
    need(config["source_commit"]==HEAD and 1<=config["max_keys"]<=2
         and 1<=config["max_stock_tests"]<=30000
         and config["translated_unit_gates"]==seal["policy"]["translated_unit_gates"],
         "inadmissible signed continuation")
    proof = []

    def transition(ledger,policy):
        need(not proof and policy==baseline,"wrong engine entry ledger")
        mid,first = p["fold"](ledger,plan["steps"],raws,trust,baseline,helper["apply_delta"])
        last,prior = loader["append_receipt"](mid,first,cfg["tail"],seal3063,p["HEAD"],helper["apply_delta"])
        new,audit = extend(last,prior,seal,config["tail"],cfg,helper["apply_delta"])
        need(len(new)==audit["after"]==30 and audit["cumulative_retires"]==8,"wrong #3068 ledger")
        proof.append(audit)
        return new,dict(policy,source_commit=HEAD,initial_open=30,max_keys=config["max_keys"],
            max_stock_tests=config["max_stock_tests"],translated_unit_gates=config["translated_unit_gates"])

    seal3063 = loads(read(paths["3063"]/"receipt.json",loader["SEAL_SHA"]))
    engine,wrapped = helper["load_engine"](paths["3059"]/"replay.py",transition)
    result,entries,native,stocks = engine["prepare"](root,paths,baseline)
    need(len(proof)==1 and result["initially_open"]==30 and
         result["admitted"]<=config["max_stock_tests"],"wrong final admission")
    hist = histogram_audit(result,seal,native)
    negative = cover_control(result,engine)
    if mode!="count":
        result = engine["stock_tests"](result,entries,native,stocks,mode=="product")
    result.update(source_commit=HEAD,engine_source_sha256=helper["ENGINE_SHA"],
                  engine_with_ledger_hook_sha256=wrapped,ledger_fold=proof[0],
                  mod59_audit=hist,multiblock_negative=negative)
    return result


def signed_receipt(result,key):
    row = next(w for w in result["windows"] if tuple(w["key"])==tuple(key))
    return dict(source_commit=result["source_commit"],phase=result["phase"],
                original_height=result["original_height"],original_N_sha256=result["original_N_sha256"],
                stride=result["stride"],engine_source_sha256=result["engine_source_sha256"],
                input_ledger_sha256=result["ledger_fold"]["new_keys_sha256"],
                collective_receipt_sha256=digest(canonical(result)),window=row)


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--plan",type=Path,default=Path(__file__).with_name("continuation.json"))
    for name in PRIOR_FOLD:
        p.add_argument(f"--prior-{name}",type=Path,required=True)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--count-only",action="store_true")
    mode.add_argument("--product-only",action="store_true")
    p.add_argument("--key",nargs=2,type=int,metavar=("S","SIGN"))
    args = p.parse_args()
    how = "count" if args.count_only else "product" if args.product_only else "scalar"
    result = run(args.inputs,{n:getattr(args,f"prior_{n}") for n in PRIOR_FOLD},
                 loads(args.plan.read_bytes()),how)
    print(canonical(signed_receipt(result,args.key) if args.key else result).decode(),end="")
