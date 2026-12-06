#!/usr/bin/env python3
"""Advance the compact #3078 ledger with an exact one-pass mod-67 trial census."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HEAD = "896956bbf1075da08bfb6fada2eab87cee6bb840"
PINS = {
    "replay.py":"ec7adf27fe298891dd43637cb5b028c406e4edfa5d3c2f5676ec2159ea0f1e6c",
    "continuation.json":"073794e18ac386528e69e9910f44f477c12d1015f7fcc5366474c5c455aca03e",
    "receipt.json":"a268311ed07af70fe1263221aa5b8984bc0c05c6fa0956c4ad147d347242d307",
    "projection_digests.json":"f369a1351f0ea016b6f4c7fa34f2416b2f8c18f27f66a50db2dfe6c566f21270",
}
PRIORS = ("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063","3068","3073","3078")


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


def append_receipt(ledger,prior,seal,step,previous,reducer):
    need(step["id"]=="3078" and step["commit"]==HEAD and
         step["receipt_sha256"]==PINS["receipt.json"] and seal["phase"]==9 and
         seal["policy"]["source_commit"]==seal["source_commit"]==previous and
         seal["policy"]["initial_open"]==step["before"] and
         canonical(prior)==canonical(seal["ledger_fold"]),"detached #3078 closure")
    final,rec = reducer(ledger,seal,step)
    retired = prior["retired"]+rec["retired"]
    tests = prior["cumulative_stock_tests"]+rec["prior_stock_tests"]
    need(prior["new_keys_sha256"]==rec["old_keys_sha256"] and prior["after"]==rec["before"]
         and len(retired)==len({tuple(k) for k in retired})==prior["before"]-len(final),
         "conflicting or incomplete #3078 retirement")
    steps = prior["steps"]+[dict(id="3078",commit=HEAD,predecessor=previous,
         receipt_sha256=PINS["receipt.json"],transition=rec,cumulative_retires=len(retired),
         cumulative_stock_tests=tests)]
    return final,dict(before=prior["before"],after=len(final),retired=retired,
        cumulative_retires=len(retired),cumulative_stock_tests=tests,steps=steps,
        old_keys_sha256=prior["old_keys_sha256"],new_keys_sha256=rec["new_keys_sha256"])


def trial_audit(result,native,p,cap):
    g,H,N,A,sigma = native
    qr = {x*x%p for x in range(p)}
    allowed_e = {e for e in range(1,p)
                 if all((C*e*e-(g*N-13*H*e*e)**2)%p in qr for C in (sigma,sigma+52*A))}
    rows = []
    for row in result["windows"]:
        E = row["E"]
        allow = set(row["unit_gates"][p])
        need(p<result["residual_floor"] and E%p and N%E==0 and
             {E*u%p for u in allow}==allowed_e,"unverified unit translation")
        hist = Counter()
        for band in row["live_bands"]:
            h = dict(band["residue_histograms"][p])
            need(sum(h.values())==band["counts"][-2] and
                 sum(h.get(r,0) for r in allow)==band["counts"][-1],"incorrect exact trial histogram")
            hist.update(h)
        need(sum(hist.values())==row["counts"][-2] and
             sum(hist[r] for r in allow)==row["counts"][-1],"incorrect whole-window histogram")
        rows.append(dict(key=row["key"],before=row["counts"][-2],after=row["counts"][-1],
                         histogram=sorted(hist.items())))
    before,after = (sum(w[k] for w in rows) for k in ("before","after"))
    need(before>cap and after==result["admitted"]<=cap,
         "trial must be necessary to fit the pair and leave full admission")
    return dict(prime=p,allowed_e=sorted(allowed_e),baseline_candidates=before,
                candidates=after,saved=before-after,rows=rows)


def negative_control(root,result,native,p,pins):
    """Find one true old-gate pass with a nonsquare under the appended gate."""
    name = "signed-route.json"
    gates = dict(loads(read(root/name,pins[name]))["gate_data"])
    for name in ("singleton-replay.py","shortlist-replay.py"):
        read(root/name,pins[name])
    ar,mixed = (run_path(str(root/n)) for n in ("singleton-replay.py","shortlist-replay.py"))
    g,H,N,A,sigma = native
    qr = {x*x%p for x in range(p)}
    row = result["windows"][0]
    s,sign = row["key"]
    E = row["E"]
    need(E%s==0,"invalid current denominator")
    phase = row["e_phase"][1]
    plan = mixed["wheel_plan"](ar,gates,s,E)
    a17 = set(row["allowed17"])
    old = {q:set(v) for q,v in row["unit_gates"].items() if q!=p}
    extra = set(row["unit_gates"][p])
    band = row["live_bands"][0]
    first,n = (band["live"][k] for k in ("first","count"))
    m,X,q,Y = mixed["shift_wheels"](plan,first)
    for j,i in enumerate(ar["join"](m,X,q,Y,n),1):
        need(j<=2048,"negative control exceeds its bounded sparse prefix")
        u = first+result["stride"]*i
        if (u%17 not in a17 or any(s*u%q not in gates[q] for q in (7,13,19)) or
            any(u%q not in v for q,v in old.items()) or u%p==0 or u%p in extra):
            continue
        e = E*u
        T = (g*N*pow(e,-1,p)-13*H*e)%p
        pair = (sigma-T*T)%p,(sigma+52*A-T*T)%p
        el,eu = result["original_height"]
        need(el<=e<=eu and e%32==sign and e%3**19==phase and any(x not in qr for x in pair),
             "wrong native nonsquare control")
        return dict(key=row["key"],r=band["r"],i=i,u=u,e=e,prime=p,radicands=pair,
                    square_reads=[v in qr for v in pair],literal_N_mod_e=N%e,sparse_prefix_reads=j)
    raise ValueError("no nonsquare control in the bounded original prefix")


def run(root,paths,config,mode):
    root78 = paths["3078"]
    raw = {n:read(root78/n,p) for n,p in PINS.items()}
    prev = run_path(str(root78/"replay.py"))
    seal = loads(raw["receipt.json"])
    prev_cfg = loads(raw["continuation.json"])
    need(seal["source_commit"]==prev["HEAD"]==prev_cfg["source_commit"] and
         seal["open_after"]==26 and canonical(prev["projection_digests"](seal))==raw["projection_digests.json"],
         "bad compact carry")
    root73 = paths["3073"]
    path73 = root73/"replay.py"
    read(path73,prev["PINS"]["replay.py"])
    old = run_path(str(path73))
    cfg73 = loads(read(root73/"continuation.json",prev["PINS"]["continuation.json"]))
    seal73 = loads(read(root73/"receipt.json",prev["PINS"]["receipt.json"]))
    loader,seal68,cfg68,fold,plan,helper,pol,trust,raws = old["load_head"](paths)
    seal63 = loads(read(paths["3063"]/"receipt.json",loader["SEAL_SHA"]))
    # The exact #3041 pin catalog covers all helpers used for the native control.
    vpath = paths["3041"]/"replay.py"
    read(vpath,"02f045e99c25f717b5c61b71bf47d68f0dc62e108f293feb3857d0aa57fd2f41")
    vp = run_path(str(vpath))["PINS"]
    p = config["trial_prime"]
    old_primes = seal["policy"]["translated_unit_gates"]
    need(config["source_commit"]==HEAD and config["max_keys"]==2
         and 1<=config["max_stock_tests"]<=30000 and config["baseline_primes"]==old_primes
         and p not in old_primes,"invalid signed selection policy")
    cap = config["max_stock_tests"]
    audit = []

    def transition(ledger,policy):
        need(not audit and policy==pol,"bad authenticated ledger entry")
        a,one = fold["fold"](ledger,plan["steps"],raws,trust,pol,helper["apply_delta"])
        b,two = loader["append_receipt"](a,one,cfg68["tail"],seal63,fold["HEAD"],helper["apply_delta"])
        c,three = old["extend"](b,two,seal68,cfg73["tail"],cfg68,helper["apply_delta"])
        d,four = prev["append_seal"](c,three,seal73,prev_cfg["tail"],cfg73,helper["apply_delta"])
        final,last = append_receipt(d,four,seal,config["tail"],prev_cfg["source_commit"],helper["apply_delta"])
        need(len(final)==last["after"]==26 and last["cumulative_retires"]==12,"wrong final open ledger")
        audit.append(last)
        return final,dict(policy,source_commit=HEAD,initial_open=26,max_keys=2,
              max_stock_tests=cap,translated_unit_gates=old_primes+[p])

    engine,wrapped = helper["load_engine"](paths["3059"]/"replay.py",transition)
    result,entries,native,stocks = engine["prepare"](root,paths,pol)
    need(len(audit)==1 and result["initially_open"]==26 and len(entries)==2,"incomplete new admission")
    trial = trial_audit(result,native,p,cap)
    neg = negative_control(root,result,native,p,vp)
    if mode!="count":
        result = engine["stock_tests"](result,entries,native,stocks,mode=="product")
    result.update(source_commit=HEAD,engine_source_sha256=helper["ENGINE_SHA"],
        engine_with_ledger_hook_sha256=wrapped,ledger_fold=audit[0],
        trial_gate=trial,trial_negative=neg)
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
    for name in PRIORS:
        p.add_argument(f"--prior-{name}",type=Path,required=True)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--count-only",action="store_true")
    mode.add_argument("--product-only",action="store_true")
    output = p.add_mutually_exclusive_group()
    output.add_argument("--key",nargs=2,type=int,metavar=("S","SIGN"))
    output.add_argument("--projection-digests",action="store_true")
    args = p.parse_args()
    how = "count" if args.count_only else "product" if args.product_only else "scalar"
    result = run(args.inputs,{n:getattr(args,f"prior_{n}") for n in PRIORS},loads(args.plan.read_bytes()),how)
    if args.key:
        result = signed_receipt(result,args.key)
    if args.projection_digests:
        result = projection_digests(result)
    print(canonical(result).decode(),end="")
