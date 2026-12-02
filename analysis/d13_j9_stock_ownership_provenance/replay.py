#!/usr/bin/env python3
"""Continue the compact, byte-pinned D13 j=9 ledger after #3085."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from runpy import run_path

HEAD = "711f13a79171ee9bf5a507d66b64e9732e3c1fbd"
PINS = {
    "replay.py":"fab79be538aabbb76e18dabd3a0168c418c73df92d1b9644ab1deb23250eb83e",
    "continuation.json":"5e623a62602ad818bd2e6b8d6e176d1eb40c157eb728a806ef0881a2028693b2",
    "receipt.json":"38eafa3d3dff0ad13c2c9b474c155c69e033a0df524f93823c4c555cff2fa06a",
    "projection_digests.json":"9091fabdb081bb0ca1bfd2b2654eb41a965cbac770fe31e59cae451de81a25fc",
}
PRIORS = ("3035","3038","3041","3044","3048","3052","3056","3059","3061","3063","3068","3073","3078","3079","3085")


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


def package(path,pins):
    data = {n:read(path/n,pin) for n,pin in pins.items()}
    module = run_path(str(path/"replay.py"))
    cfg,seal = (loads(data[n]) for n in ("continuation.json","receipt.json"))
    need(canonical(module["projection_digests"](seal))==data["projection_digests.json"],
         "compact projection digests disagree")
    return module,cfg,seal


def append_current(ledger,prior,seal,step,cfg,reducer):
    need(step["id"]=="3085" and step["commit"]==HEAD and
         step["receipt_sha256"]==PINS["receipt.json"] and seal["phase"]==9 and
         seal["source_commit"]==seal["policy"]["source_commit"]==cfg["source_commit"] and
         seal["policy"]["initial_open"]==step["before"] and
         canonical(prior)==canonical(seal["ledger_fold"]),"detached #3085 receipt")
    final,rec = reducer(ledger,seal,step)
    retired = prior["retired"]+rec["retired"]
    tests = prior["cumulative_stock_tests"]+rec["prior_stock_tests"]
    need(prior["new_keys_sha256"]==rec["old_keys_sha256"] and prior["after"]==rec["before"]
         and len(retired)==len({tuple(k) for k in retired})==prior["before"]-len(final),
         "conflicting or incomplete #3085 retirement")
    steps = prior["steps"]+[dict(id="3085",commit=HEAD,predecessor=cfg["source_commit"],
         receipt_sha256=PINS["receipt.json"],transition=rec,cumulative_retires=len(retired),
         cumulative_stock_tests=tests)]
    return final,dict(before=prior["before"],after=len(final),retired=retired,
        cumulative_retires=len(retired),cumulative_stock_tests=tests,steps=steps,
        old_keys_sha256=prior["old_keys_sha256"],new_keys_sha256=rec["new_keys_sha256"])


def stock_provenance(root,result,native,stocks,negative):
    path = root/"scope-replay.py"
    read(path,"811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7")
    source = run_path(str(path))
    stock_sha = source["PINS"]["stocks.json"]
    hex_stocks = dict(loads(read(root/"stocks.json",stock_sha)))
    orders = source["ORDERS"]
    floor = result["residual_floor"]
    N = native[2]
    manifest = {}
    keys = []
    for row in result["windows"]:
        E = row["E"]
        live = row["live_bands"]
        inherited = row["inherited_bands"]
        orientations = [(x,is_live) for b in live+inherited for x in b["orientations"]
                        for is_live in (not x["prior_cover"],)]
        live_blocks = {i for x,active in orientations if active for i in x["edge"]}
        covered_blocks = {i for x,active in orientations if not active for i in x["edge"]}
        prior_covers = {i for x,_ in orientations for i in x["prior_cover"]}
        covers = {i for group in row["groups"] for i in group["blocks"]}
        used = live_blocks|covered_blocks|prior_covers|covers
        total = prod(stocks[i] for i in used)
        need(N%E==0 and gcd(E,total)==1 and (N//E)%total==0 and
             all(gcd(stocks[i],total//stocks[i])==1 for i in used),"stock provenance does not divide original N/E")
        keys.append(dict(key=row["key"],live_allocation_blocks=sorted(live_blocks),
                    prior_covered_allocation_blocks=sorted(covered_blocks),
                    prior_cover_blocks=sorted(prior_covers),current_cover_blocks=sorted(covers),
                    union_sha256=digest(format(total,"x").encode())))
        for i in sorted(used):
            h,m,q = hex_stocks[i],stocks[i],orders[i]
            need(int(h,16)==m and pow(3,q,m)==1 and
                 all(gcd(pow(3,q//p,m)-1,m)==1 for p in source["prime_divisors"](q)),
                 "wrong pinned block order")
            manifest[i] = dict(order=q,bits=m.bit_length(),modulus_sha256=digest(h.encode()),
                               first_floor_in_order_class=floor+(1-floor)%q)
    negative["omitted_stock_sha256"] = {t["deleted"]:manifest[t["deleted"]]["modulus_sha256"]
                                       for t in negative["tests"]}
    return dict(stock_file_sha256=stock_sha,blocks=manifest,windows=keys)


def run(root,paths,config,mode):
    latest,cfg,seal = package(paths["3085"],PINS)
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
    need(config["source_commit"]==HEAD and seal["open_after"]==22 and
         seal["source_commit"]==cfg["source_commit"]==latest["HEAD"] and
         gates==config["translated_unit_gates"] and gates[-1]==67 and
         1<=config["max_keys"]<=2 and 1<=config["max_stock_tests"]<=30000,
         "wrong source, cap or gate order")
    audit = []

    def transition(ledger,policy):
        need(not audit and policy==pol,"wrong authenticated entry ledger")
        a,one = fold["fold"](ledger,plan["steps"],raws,trust,pol,helper["apply_delta"])
        b,two = loader["append_receipt"](a,one,cfg68["tail"],seal63,fold["HEAD"],helper["apply_delta"])
        c,three = old73["extend"](b,two,seal68,cfg73["tail"],cfg68,helper["apply_delta"])
        d,four = old78["append_seal"](c,three,seal73,cfg78["tail"],cfg73,helper["apply_delta"])
        e,five = old79["append_receipt"](d,four,seal78,cfg79["tail"],cfg78["source_commit"],helper["apply_delta"])
        f,six = latest["append_head"](e,five,seal79,cfg["tail"],cfg79,helper["apply_delta"])
        final,rec = append_current(f,six,seal,config["tail"],cfg,helper["apply_delta"])
        need(len(final)==rec["after"]==22 and rec["cumulative_retires"]==16,"wrong #3085 ledger")
        audit.append(rec)
        return final,dict(policy,source_commit=HEAD,initial_open=22,max_keys=config["max_keys"],
                  max_stock_tests=config["max_stock_tests"],translated_unit_gates=gates)

    engine,wrapped = helper["load_engine"](paths["3059"]/"replay.py",transition)
    result,entries,native,stocks = engine["prepare"](root,paths,pol)
    need(len(audit)==1 and result["initially_open"]==22 and
         result["admitted"]<=config["max_stock_tests"],"wrong count or ledger")
    hist = latest["unit_histogram"](result,seal79,native,67)
    negative = old73["cover_control"](result,engine)
    provenance = stock_provenance(root,result,native,stocks,negative)
    if mode!="count":
        result = engine["stock_tests"](result,entries,native,stocks,mode=="product")
    result.update(source_commit=HEAD,engine_source_sha256=helper["ENGINE_SHA"],
        engine_with_ledger_hook_sha256=wrapped,ledger_fold=audit[0],mod67_audit=hist,
        multiblock_negative=negative,stock_provenance=provenance)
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
