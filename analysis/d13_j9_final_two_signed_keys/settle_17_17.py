#!/usr/bin/env python3
"""Stock replay from the independently verified, sealed (17,17) census."""
from argparse import ArgumentParser
from copy import deepcopy
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
HEAD="b3031fab2bbddced4ebc673fb05d6ef6567f410f"
PIN="129c92df28a566ff5a7d388d11a58309224e88c08af1c10421cb866c957c7cd9"


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def encode(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def read(path,pin):
    raw=path.read_bytes()
    need(digest(raw)==pin,f"wrong authenticated source: {path}")
    return raw


def mod(path,pin):
    read(path,pin)
    return run_path(str(path))


def projections(raw):
    result=loads(raw)
    seal=digest(raw)
    sig={k:result[k] for k in ("source_commit","phase","original_height","original_N_sha256","stride")}
    sig.update(collective_receipt_sha256=seal,input_ledger_sha256=result["ledger_fold"]["new_keys_sha256"])
    return dict(collective_receipt_sha256=seal,projections=[
        dict(key=w["key"],sha256=digest(encode(dict(sig,window=w)))) for w in result["windows"]])


def published_fold(source,frontier):
    prior=source["ledger_fold"]
    allkeys=[[193,1],[17,1],[17,17],[1,1]]
    keys=allkeys[2:]
    old,new=digest(encode(allkeys)),digest(encode(keys))
    need(source["open_after"]==2 and source["initially_open"]==4 and source["stock_tests"]==8039 and
         prior["after"]==4 and prior["new_keys_sha256"]==old and
         [w["key"] for w in source["windows"]]==allkeys[:2] and
         all(w["status"]=="signed_key_excluded" and not w["unresolved"] and
             all(g["product_gcd"]==1 for g in w["groups"])
             for w in source["windows"]) and
         frontier==dict(ordered_keys=keys,ordered_keys_sha256=new,local_predecessor_sha256=PIN),
         "wrong #3144 two-key carry")
    retired=prior["retired"]+allkeys[:2]
    total=prior["cumulative_stock_tests"]+source["stock_tests"]
    need(len(retired)==len(set(map(tuple,retired)))==36,"conflicting prior allocation retirement")
    step=dict(id="3144",commit=HEAD,predecessor=source["source_commit"],receipt_sha256=PIN,
              transition=dict(before=4,after=2,retired=allkeys[:2],old_keys_sha256=old,
                              new_keys_sha256=new,prior_stock_tests=source["stock_tests"]),
              cumulative_retires=len(retired),cumulative_stock_tests=total)
    return dict(before=prior["before"],after=2,retired=retired,cumulative_retires=len(retired),
                cumulative_stock_tests=total,steps=prior["steps"]+[step],
                old_keys_sha256=prior["old_keys_sha256"],new_keys_sha256=new)


def main():
    p=ArgumentParser(description=__doc__)
    p.add_argument("--inputs",type=Path,required=True)
    p.add_argument("--prior-3144",type=Path,default=ROOT/"D13_j9_post4_frontier")
    p.add_argument("--product-only",action="store_true")
    p.add_argument("--verify-dir",type=Path)
    a=p.parse_args()
    old=loads(read(a.prior_3144/"receipt.json",PIN))
    checker=run_path(str(HERE/"verify_17_17.py"))
    proof,ix,stocks=checker["verified"](a.inputs)
    fold=published_fold(old,proof["conditional_scope"])
    scope=mod(a.inputs/"scope-replay.py","811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7")
    receiver=mod(ROOT/"D13_j9_951473_two_gates"/"replay.py",
                 "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b")
    *native,tags=receiver["receiver"](a.inputs,scope)
    need(tags==proof["receiver_tags"] and digest(format(native[2],"x").encode())==proof["original_N_sha256"],
         "native anchor mismatch")
    engine=mod(ROOT/"D13_j9_post3056_input_cover"/"replay.py",
               "1797ae464d57e382e6055640a80a964e43e917755bfcb80203eb671827b3adeb")
    row,=proof["windows"]
    row["key"]=tuple(row["key"])
    row["status"]="admitted"
    for g in row["groups"]:
        g["blocks"]=tuple(g["blocks"])
    for b in row["live_bands"]:
        b["cover"]["blocks"]=tuple(b["cover"]["blocks"])
    proof.update(source_commit=HEAD,ledger_fold=fold,ledger_3144=fold["steps"][-1],
                 census_sha256=checker["RECEIPT"],admitted=6327)
    proof["policy"].update(source_commit=HEAD)
    for k in ("stock_tests_performed","status","conditional_scope"):
        proof.pop(k,None)
    need(sum(len(v) for v in ix.values())==6327<=proof["policy"]["max_stock_tests"]<=30000,
         "wrong capped stock frontier")
    entries={(17,17):ix}
    independent=deepcopy(proof) if not a.product_only else None
    out=engine["stock_tests"](proof,entries,native,stocks,a.product_only)
    if independent is not None and all(not b["stock_nonunits"] for b in out["windows"][0]["live_bands"]):
        other=engine["stock_tests"](independent,entries,native,stocks,True)
        need(encode(out)==encode(other),"different independent stock products")
    raw=encode(out)
    if a.verify_dir:
        need(a.product_only and raw==(a.verify_dir/"receipt_17_17.json").read_bytes() and
             encode(projections(raw))==(a.verify_dir/"projection_17_17.json").read_bytes(),
             "different final signed product readback")
        print("independent (17,17) signed product and projection verified")
    else:
        print(raw.decode(),end="")


if __name__=="__main__":
    main()
