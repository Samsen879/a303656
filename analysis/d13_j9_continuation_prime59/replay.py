#!/usr/bin/env python3
"""Extend the audited #3063 ledger and apply a bounded translated gate if needed."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HEAD = "2a6e4fda819be2cf2cf98cc2cdd0b5e975cd1cb6"
FOLD_SHA = "bec28684c8e2dae3eb9e1c3eafac3c9efa2cf27d6b5b1247cba3eafd2b540ddf"
CHAIN_SHA = "699deb2c803835f5b8ede116c6b2ea0965194b709dd21ad0e0b68d84356641c7"
SEAL_SHA = "80bb4e86944a75166b9bdafeb890ab66a1ba606590ca424674336b2d6353c75b"
PRIORS = ("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063")


def need(ok,message):
    if not ok:
        raise ValueError(message)


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def read(path,pin):
    raw = path.read_bytes()
    need(digest(raw)==pin,f"wrong immutable input {path}")
    return raw


def load_pins(paths):
    p = paths["3063"]/"fold.py"
    read(p,FOLD_SHA)
    fold = run_path(str(p))
    cfg = loads(read(paths["3063"]/"ledger_chain.json",CHAIN_SHA))
    head = loads(read(paths["3063"]/"receipt.json",SEAL_SHA))
    p = paths["3061"]/"advance.py"
    read(p,fold["ADAPTER_SHA"])
    engine = run_path(str(p))
    base = loads(read(paths["3059"]/"plan.json",engine["BASE_PLAN_SHA"]))
    trust = {"3059":(engine["ENGINE_COMMIT"],engine["CLOSURE_SHA"]),
             "3061":(fold["HEAD"],fold["RECEIPT_SHA"])}
    raws = {name:read(paths[name]/"receipt.json",pair[1]) for name,pair in trust.items()}
    need(cfg["source_commit"]==fold["HEAD"]==head["source_commit"] and
         head["engine_source_sha256"]==engine["ENGINE_SHA"],"wrong prior source or arithmetic engine")
    return fold,cfg,head,engine,base,trust,raws


def append_receipt(ledger,prefix,tail,seal,old_commit,reducer):
    need(tail["id"]=="3063" and tail["commit"]==HEAD and tail["receipt_sha256"]==SEAL_SHA
         and seal["source_commit"]==old_commit and seal["phase"]==9
         and seal["policy"]["source_commit"]==old_commit and
         seal["policy"]["initial_open"]==tail["before"],"wrong tail receipt or input scope")
    need(canonical(prefix)==canonical(seal["ledger_fold"]),"tail receipt does not attach to the prefix")
    advanced,step = reducer(ledger,seal,tail)
    need(step["old_keys_sha256"]==prefix["new_keys_sha256"] and
         prefix["after"]==step["before"] and
         not {tuple(k) for k in prefix["retired"]}.intersection(tuple(k) for k in step["retired"]),
         "overlapping or detached closure")
    retired = prefix["retired"]+step["retired"]
    tests = prefix["cumulative_stock_tests"]+step["prior_stock_tests"]
    need(len(retired)==prefix["before"]-len(advanced),"retirement conservation failed")
    records = prefix["steps"]+[dict(id="3063",commit=HEAD,predecessor=old_commit,receipt_sha256=SEAL_SHA,
                                  transition=step,cumulative_retires=len(retired),cumulative_stock_tests=tests)]
    return advanced,dict(before=prefix["before"],after=len(advanced),retired=retired,
        cumulative_retires=len(retired),cumulative_stock_tests=tests,steps=records,
        old_keys_sha256=prefix["old_keys_sha256"],new_keys_sha256=step["new_keys_sha256"])


def same_projection(base,new,prime):
    need(len(base["windows"])==len(new["windows"]),"shortlist changed")
    for a,b in zip(base["windows"],new["windows"]):
        fields = ("key","E","e_phase","u_inclusive","depth17","allowed17","inherited_bands",
                  "original_allocation_signature")
        need(all(a[f]==b[f] for f in fields) and a["counts"]==b["counts"][:-1]
             and len(a["live_bands"])==len(b["live_bands"]),"trial changed original counts or geometry")
        accepted = set(b["unit_gates"][prime])
        for x,y in zip(a["live_bands"],b["live_bands"]):
            fields = ("r","original","orientations","prior_covered_prefix","live","cover")
            hist = dict(y["residue_histograms"][prime])
            need(all(x[f]==y[f] for f in fields) and x["counts"]==y["counts"][:-1]
                 and sum(hist.values())==x["counts"][-1]
                 and sum(n for r,n in hist.items() if r in accepted)==y["counts"][-1],
                 "trial histogram or exact band changed")


def rejected_control(base,entries,new,native,p):
    g,H,N,A,sigma = native
    qr = {x*x%p for x in range(p)}
    for old,new_row in zip(base["windows"],new["windows"]):
        key,E = old["key"],old["E"]
        allowed = set(new_row["unit_gates"][p])
        need(E%p!=0 and N%E==0,"optional prime lacks unit or divisor premise")
        for r,values in entries.get(key,{}).items():
            for i,u in values:
                if not u%p or u%p in allowed:
                    continue
                e = E*u
                T = (g*N*pow(e,-1,p)-13*H*e)%p
                pair = ((sigma-T*T)%p,(sigma+52*A-T*T)%p)
                el,eu = base["original_height"]
                need(el<=e<=eu and e%32==old["e_phase"][0] and e%3**19==old["e_phase"][1]
                     and any(x not in qr for x in pair),"invalid actual negative control")
                return dict(key=key,r=r,i=i,u=u,e=e,prime=p,radicands=pair,
                            square_reads=[x in qr for x in pair],N_mod_e=N%e)
    raise ValueError("no actual adverse control on the admitted baseline stream")


def run(root,paths,config,mode):
    prefix,cfg,seal,helper,base_plan,trust,raws = load_pins(paths)
    need(config["source_commit"]==HEAD and 1<=config["max_keys"]<=2
         and 1<=config["max_stock_tests"]<=30000 and
         config["baseline_primes"]==cfg["translated_unit_gates"] and
         config["trial_prime"] not in config["baseline_primes"],"wrong bounded policy")
    primes = list(config["baseline_primes"])
    cap = config["max_stock_tests"]
    audits = []

    def transition(ledger,policy):
        need(policy==base_plan,"wrong authenticated baseline policy")
        advanced,previous = prefix["fold"](ledger,cfg["steps"],raws,trust,base_plan,helper["apply_delta"])
        final,audit = append_receipt(advanced,previous,config["tail"],seal,prefix["HEAD"],helper["apply_delta"])
        need(audit["after"]==32 and audit["cumulative_retires"]==6,"wrong exact #3063 scope")
        audits.append(audit)
        return final,dict(policy,initial_open=32,source_commit=HEAD,max_keys=config["max_keys"],
                          max_stock_tests=cap,translated_unit_gates=list(primes))

    engine,patched = helper["load_engine"](paths["3059"]/"replay.py",transition)
    old,base_entries,native,stocks = engine["prepare"](root,paths,base_plan)
    need(len(audits)==1 and old["initially_open"]==32,"baseline fold was not applied")
    before = sum(w["counts"][-1] for w in old["windows"])
    result,entries = old,base_entries
    attempt = dict(baseline_candidates=before,baseline_counts=[
        dict(key=w["key"],counts=w["counts"],status=w["status"]) for w in old["windows"]],
        tested_prime=None,used_prime=None)
    if before>cap and mode!="baseline":
        p = config["trial_prime"]
        primes.append(p)
        trial,trial_entries,_,_ = engine["prepare"](root,paths,base_plan)
        need(len(audits)==2 and canonical(audits[0])==canonical(audits[1]),"ledger changed on trial")
        same_projection(old,trial,p)
        after = sum(w["counts"][-1] for w in trial["windows"])
        attempt.update(tested_prime=p,after_trial=after,
                       rejected_control=rejected_control(old,base_entries,trial,native,p))
        if after<=cap:
            result,entries = trial,trial_entries
            attempt["used_prime"] = p
    need(result["admitted"]<=cap and result["initially_open"]==32,"wrong final scope or cap")
    if mode in ("scalar","product"):
        result = engine["stock_tests"](result,entries,native,stocks,mode=="product")
    result.update(source_commit=HEAD,engine_source_sha256=helper["ENGINE_SHA"],
                  engine_with_ledger_hook_sha256=patched,ledger_fold=audits[0],gate_selection=attempt)
    return result


def signed_receipt(result,key):
    row = next(w for w in result["windows"] if tuple(w["key"])==tuple(key))
    return dict(source_commit=result["source_commit"], phase=result["phase"],
                original_height=result["original_height"],original_N_sha256=result["original_N_sha256"],
                stride=result["stride"],engine_source_sha256=result["engine_source_sha256"],
                input_ledger_sha256=result["ledger_fold"]["new_keys_sha256"],
                collective_receipt_sha256=digest(canonical(result)),window=row)


if __name__=="__main__":
    p = ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--plan",type=Path,default=Path(__file__).with_name("continuation.json"))
    for name in PRIORS:
        p.add_argument(f"--prior-{name}",type=Path,required=True)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--baseline-only",action="store_true")
    mode.add_argument("--count-only",action="store_true")
    mode.add_argument("--product-only",action="store_true")
    p.add_argument("--key",nargs=2,type=int,metavar=("S","SIGN"))
    args = p.parse_args()
    how = "baseline" if args.baseline_only else "count" if args.count_only else "product" if args.product_only else "scalar"
    result = run(args.inputs,{n:getattr(args,f"prior_{n}") for n in PRIORS},loads(args.plan.read_bytes()),how)
    print(canonical(signed_receipt(result,args.key) if args.key else result).decode(),end="")
