#!/usr/bin/env python3
"""Continue the native D13 j=9 ledger after #3073 without duplicating signed receipts."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HEAD = "e024d5db3869e381b0309e8ac069797853306a06"
PINS = {
    "replay.py":"72bfe97dcfa3de1be631e4d79c5ed2c8a7a8ea5f3746712017a5ebc0006803f4",
    "continuation.json":"e4704bb14e3a6205305f0f91d1ad3aa834e7ceed430a6c8d431258dd086bb866",
    "receipt.json":"b0ac77adf776c047a1a23fdce1871edb452cbd731a3c383ee7a343edf2de5b27",
    "key_443713_1.json":"1d109c78cce4d389df9a7bda4226fc3936c070d0a3ad9fe3770b513669db87c3",
    "key_110993_1.json":"d2ae95c45bf4e731f1278096a117957f6144141a37032a78e5ea527e4f72a49b",
}
PRIORS = ("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063","3068","3073")


def need(ok, reason):
    if not ok:
        raise ValueError(reason)


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(raw):
    return sha256(raw).hexdigest()


def append_seal(ledger,prior,seal,step,cfg,reducer):
    need(step["id"]=="3073" and step["commit"]==HEAD and
         step["receipt_sha256"]==PINS["receipt.json"] and seal["phase"]==9 and
         seal["policy"]["source_commit"]==seal["source_commit"]==cfg["source_commit"] and
         seal["policy"]["initial_open"]==step["before"] and
         canonical(prior)==canonical(seal["ledger_fold"]),"detached #3073 closure")
    final,rec = reducer(ledger,seal,step)
    retired = prior["retired"]+rec["retired"]
    tests = prior["cumulative_stock_tests"]+rec["prior_stock_tests"]
    need(prior["new_keys_sha256"]==rec["old_keys_sha256"] and
         prior["after"]==rec["before"] and len(retired)==len({tuple(k) for k in retired}) and
         len(retired)==prior["before"]-len(final),"conflicting or incomplete retirement")
    steps = prior["steps"]+[dict(id="3073",commit=HEAD,predecessor=cfg["source_commit"],
         receipt_sha256=PINS["receipt.json"],transition=rec,cumulative_retires=len(retired),
         cumulative_stock_tests=tests)]
    return final,dict(before=prior["before"],after=len(final),retired=retired,
        cumulative_retires=len(retired),cumulative_stock_tests=tests,steps=steps,
        old_keys_sha256=prior["old_keys_sha256"],new_keys_sha256=rec["new_keys_sha256"])


def wrong_translation_control(result,entries,native,p):
    """A real retained u would be lost if the other denominator's table were reused."""
    first,second = result["windows"]
    g,H,N,A,sigma = native
    qr = {x*x%p for x in range(p)}
    for row,other in ((first,second),(second,first)):
        E,wrong = row["E"],other["E"]
        wrong_u = set(other["unit_gates"][p])
        for r,values in entries.get(row["key"],{}).items():
            for i,u in values:
                if u%p in wrong_u:
                    continue
                e = E*u
                true_e,bad_e = e%p,wrong*u%p
                def radicands(x):
                    T = (g*N*pow(x,-1,p)-13*H*x)%p
                    return (sigma-T*T)%p,(sigma+52*A-T*T)%p
                true_values,bad_values = radicands(true_e),radicands(bad_e)
                el,eu = result["original_height"]
                need(el<=e<=eu and e%32==row["e_phase"][0] and e%3**19==row["e_phase"][1]
                     and all(x in qr for x in true_values) and any(x not in qr for x in bad_values),
                     "wrong isolated translation control")
                return dict(key=row["key"],wrong_key=other["key"],r=r,i=i,u=u,e=e,
                            modulus=p,true_e_mod=true_e,wrong_e_mod=bad_e,
                            true_radicands=true_values,wrong_radicands=bad_values,N_mod_e=N%e)
    raise ValueError("expected an adverse control on the actual retained stream")


def run(root,paths,config,mode):
    head = paths["3073"]
    raw = {}
    for name,pin in PINS.items():
        value = (head/name).read_bytes()
        need(digest(value)==pin,f"wrong immutable #3073 file: {name}")
        raw[name] = value
    old = run_path(str(head/"replay.py"))
    cfg,seal = (loads(raw[n]) for n in ("continuation.json","receipt.json"))
    need(cfg["source_commit"]==seal["source_commit"]==old["HEAD"] and seal["open_after"]==28
         and config["source_commit"]==HEAD and config["translated_unit_gates"]==seal["policy"]["translated_unit_gates"]
         and 1<=config["max_keys"]<=2 and 1<=config["max_stock_tests"]<=30000,
         "wrong prior scope or admissible cap")
    for w in seal["windows"]:
        name = "key_%d_%d.json"%tuple(w["key"])
        need(canonical(old["signed_receipt"](seal,w["key"]))==raw[name],"prior signed projection does not match")
    loader,seal68,cfg68,fold,plan,helper,pol,trust,raws = old["load_head"](paths)
    seal63 = loads(old["read"](paths["3063"]/"receipt.json",loader["SEAL_SHA"]))
    audit = []

    def transition(ledger,policy):
        need(not audit and policy==pol,"wrong native entry ledger")
        a,one = fold["fold"](ledger,plan["steps"],raws,trust,pol,helper["apply_delta"])
        b,two = loader["append_receipt"](a,one,cfg68["tail"],seal63,fold["HEAD"],helper["apply_delta"])
        c,three = old["extend"](b,two,seal68,cfg["tail"],cfg68,helper["apply_delta"])
        d,four = append_seal(c,three,seal,config["tail"],cfg,helper["apply_delta"])
        need(len(d)==four["after"]==28 and four["cumulative_retires"]==10,"wrong signed ledger")
        audit.append(four)
        return d,dict(policy,source_commit=HEAD,initial_open=28,max_keys=config["max_keys"],
              max_stock_tests=config["max_stock_tests"],translated_unit_gates=config["translated_unit_gates"])

    engine,patched = helper["load_engine"](paths["3059"]/"replay.py",transition)
    result,entries,native,stocks = engine["prepare"](root,paths,pol)
    need(len(audit)==1 and result["initially_open"]==28 and
         result["admitted"]<=config["max_stock_tests"],"bad signed admission")
    residue59 = old["histogram_audit"](result,seal,native)
    negative = wrong_translation_control(result,entries,native,59)
    if mode!="count":
        result = engine["stock_tests"](result,entries,native,stocks,mode=="product")
    result.update(source_commit=HEAD,engine_source_sha256=helper["ENGINE_SHA"],
                  engine_with_ledger_hook_sha256=patched,ledger_fold=audit[0],
                  mod59_audit=residue59,wrong_translation=negative)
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
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--count-only",action="store_true")
    mode.add_argument("--product-only",action="store_true")
    output = p.add_mutually_exclusive_group()
    output.add_argument("--key",nargs=2,type=int,metavar=("S","SIGN"))
    output.add_argument("--projection-digests",action="store_true")
    args = p.parse_args()
    how = "count" if args.count_only else "product" if args.product_only else "scalar"
    result = run(args.inputs,{n:getattr(args,f"prior_{n}") for n in PRIORS},
                 loads(args.plan.read_bytes()),how)
    if args.key:
        result = signed_receipt(result,args.key)
    if args.projection_digests:
        result = projection_digests(result)
    print(canonical(result).decode(),end="")
