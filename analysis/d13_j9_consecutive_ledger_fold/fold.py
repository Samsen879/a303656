#!/usr/bin/env python3
"""Fold consecutive signed closure receipts and use the byte-pinned native engine."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HEAD = "cefb860bab290dc1027ddd1b105f6b87d5943462"
ADAPTER_SHA = "3fb3fa02f8c5a4b02222012c8badf3532ddfba17353f6bd421facc5c5dc8815e"
DELTA_SHA = "1078d5fd41c8a1fe1fae8ef7be340b838201ef36f15967e459798099b986c344"
RECEIPT_SHA = "e273beab8747f2d04fe92c5a284d470523f30929f9e2c3bf64bc450f3a0d900f"


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def canonical(obj):
    return (dumps(obj,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def read(path,pin):
    raw = path.read_bytes()
    need(digest(raw)==pin,f"conflicting or unpinned file: {path.name}")
    return raw


def fold(ledger,steps,raws,trust,base,reducer):
    """Apply an ordered, complete, authenticated receipt chain to signed keys."""
    ids = [s["id"] for s in steps]
    expected_ids = list(trust)
    need(len(ids)==len(set(ids)),"conflicting closure identifiers")
    need(set(ids)==set(expected_ids)==raws.keys(),"missing or unexpected closure receipts")
    need(ids==expected_ids,"out-of-order closure receipts")
    predecessor = base["source_commit"]
    scope = None
    audits,retired = [],[]
    count0 = len(ledger)
    cumulative_stock_tests = 0
    for step in steps:
        name = step["id"]
        commit,pin = trust[name]
        need(step["commit"]==commit and step["receipt_sha256"]==pin and
             digest(raws[name])==pin,"conflicting closure receipt pin")
        receipt = loads(raws[name])
        need(receipt["source_commit"]==predecessor and receipt["phase"]==9,
             "wrong predecessor or phase")
        current_scope = (receipt["original_N_sha256"],receipt["original_height"],receipt["stride"])
        need(scope is None or scope==current_scope,"conflicting closure domain")
        scope = current_scope
        need(receipt["policy"]["initial_open"]==step["before"] and
             receipt["policy"]["source_commit"]==predecessor,"wrong receipt input policy")
        if audits:
            need(canonical(receipt["ledger_audit"])==canonical(audits[-1]["transition"]),
                 "conflicting predecessor audit")
        else:
            need(receipt["policy"]==base,"initial closure policy differs")
        ledger,audit = reducer(ledger,receipt,step)
        if audits:
            need(audit["old_keys_sha256"]==audits[-1]["transition"]["new_keys_sha256"],
                 "ordered ledger digest did not link")
        new = [tuple(k) for k in audit["retired"]]
        need(not set(retired).intersection(new),"conflicting retired key")
        retired.extend(new)
        cumulative_stock_tests += audit["prior_stock_tests"]
        need(count0-len(ledger)==len(retired),"cumulative retire count does not conserve keys")
        audits.append(dict(id=name,commit=commit,predecessor=predecessor,receipt_sha256=pin,
                           transition=audit,cumulative_retires=len(retired),
                           cumulative_stock_tests=cumulative_stock_tests))
        predecessor = commit
    return ledger,dict(before=count0,after=len(ledger),cumulative_retires=len(retired),
                      cumulative_stock_tests=cumulative_stock_tests,retired=retired,
                      old_keys_sha256=audits[0]["transition"]["old_keys_sha256"],
                      new_keys_sha256=audits[-1]["transition"]["new_keys_sha256"],steps=audits)


def test_bad_folds(ledger,steps,raws,trust,base,reducer):
    variants = {
        "out_of_order":(list(reversed(steps)),raws,"out-of-order closure receipts"),
        "missing":(steps[:-1],{steps[0]["id"]:raws[steps[0]["id"]]},"missing or unexpected closure receipts"),
        "conflicting":(steps,{s["id"]:raws[steps[0]["id"]] for s in steps},"conflicting closure receipt pin"),
    }
    observations = {}
    for name,(bad_steps,bad_raws,message) in variants.items():
        try:
            fold(ledger,bad_steps,bad_raws,trust,base,reducer)
        except ValueError as exc:
            need(str(exc)==message,"unexpected negative-control reason")
            observations[name] = str(exc)
        else:
            raise ValueError(f"invalid {name} chain was accepted")
    return observations


def run(root,paths,policy,mode):
    last = paths["3061"]
    path = last/"advance.py"
    read(path,ADAPTER_SHA)
    helper = run_path(str(path))
    trusted = {"3059":(helper["ENGINE_COMMIT"],helper["CLOSURE_SHA"]),"3061":(HEAD,RECEIPT_SHA)}
    base = loads(read(paths["3059"]/"plan.json",helper["BASE_PLAN_SHA"]))
    delta = loads(read(last/"ledger_delta.json",DELTA_SHA))
    raws = {n:read(paths[n]/"receipt.json",pin) for n,(_,pin) in trusted.items()}
    steps = policy["steps"]
    need(policy["source_commit"]==HEAD and 1<=policy["max_keys"]<=2
         and 1<=policy["max_stock_tests"]<=30000 and policy["translated_unit_gates"]
         and len(set(policy["translated_unit_gates"]))==len(policy["translated_unit_gates"]),
         "inadmissible or unpinned policy")
    need(steps and all(steps[0].get(k)==delta[k] for k in ("before","after","retire")),
         "first step differs from pinned delta")
    proof = []

    def transition(ledger,original_policy):
        need(not proof and original_policy==base,"wrong engine hook or baseline policy")
        advanced,audit = fold(ledger,steps,raws,trusted,base,helper["apply_delta"])
        need(audit["before"]==38 and audit["after"]==34 and audit["cumulative_retires"]==4,
             "incorrect final ledger scope")
        negatives = test_bad_folds(ledger,steps,raws,trusted,base,helper["apply_delta"])
        proof.append((audit,negatives))
        return advanced,dict(original_policy,source_commit=HEAD,initial_open=len(advanced),
            **{k:policy[k] for k in ("max_keys","max_stock_tests","translated_unit_gates")})

    engine,wrapped_sha = helper["load_engine"](paths["3059"]/"replay.py",transition)
    result,entries,native,stocks = engine["prepare"](root,paths,base)
    need(len(proof)==1 and result["initially_open"]==34 and
         result["admitted"]<=policy["max_stock_tests"],"wrong count or engine hook")
    if mode!="count":
        result = engine["stock_tests"](result,entries,native,stocks,mode=="product")
    audit,negatives = proof[0]
    result.update(source_commit=HEAD,engine_source_sha256=helper["ENGINE_SHA"],
                  engine_with_ledger_hook_sha256=wrapped_sha,ledger_fold=audit,
                  bad_chain_controls=negatives)
    return result


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--chain",type=Path,default=Path(__file__).with_name("ledger_chain.json"))
    for name in ("3035","3038","3041","3044","3048","3052","3056","3059","3061"):
        p.add_argument(f"--prior-{name}",type=Path,required=True)
    modes = p.add_mutually_exclusive_group()
    modes.add_argument("--count-only",action="store_true")
    modes.add_argument("--product-only",action="store_true")
    args = p.parse_args()
    mode = "count" if args.count_only else "product" if args.product_only else "scalar"
    result = run(args.inputs,{k[6:]:v for k,v in vars(args).items() if k.startswith("prior_")},
                 loads(args.chain.read_bytes()),mode)
    print(canonical(result).decode(),end="")
