#!/usr/bin/env python3
"""Replay the two original signed keys after the authenticated #3124 close."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from runpy import run_path
import sys

HERE = Path(__file__).resolve().parent
HEAD = "9cd9412d5d799cec6fc5c13763d3d837a3f1115e"
PINS = {
    "replay.py":"bda51e6363bc17065b25f25eb8255dd85e8c04092151f1b74f77bf9f96aeb394",
    "receipt.json":"d74a3e5ee9bb9f223443ed4cbd6378dfde85c309f85ddf341ead5618effb4cc0",
    "projection_digests.json":"141b4795decdaf8e2420d07b36a98ec439aebd3b7e8f63018677d5d6dcdf3635",
}
PAIR = ((289,1),(769,1))


def need(ok, message):
    if not ok:
        raise ValueError(message)


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def digest(x):
    return sha256(x).hexdigest()


def read(path,expected):
    raw=path.read_bytes()
    need(digest(raw)==expected,f"wrong published input: {path}")
    return raw


def replace(source,old,new):
    need(source.count(old)==1,"pinned source splice moved")
    return source.replace(old,new,1)


def projections(raw):
    result=loads(raw)
    seal=digest(raw)
    fields=("source_commit","phase","original_height","original_N_sha256","stride","engine_source_sha256")
    common={k:result[k] for k in fields}
    common.update(collective_receipt_sha256=seal,input_ledger_sha256=result["ledger_fold"]["new_keys_sha256"])
    return dict(collective_receipt_sha256=seal,projections=[
        dict(key=w["key"],sha256=digest(canonical(dict(common,window=w)))) for w in result["windows"]])


def main():
    bootstrap=ArgumentParser(add_help=False)
    bootstrap.add_argument("--prior-3124",type=Path,default=HERE.parent/"D13_j9_post3117_stock")
    args,delegate=bootstrap.parse_known_args()
    prior=args.prior_3124
    raw={name:read(prior/name,h) for name,h in PINS.items()}
    seal=loads(raw["receipt.json"])
    published=run_path(str(prior/"replay.py"))
    need(canonical(published["projections"](raw["receipt.json"]))==raw["projection_digests.json"] and
         seal["initially_open"]==10 and seal["open_after"]==8 and
         seal["policy"]["translated_unit_gates"]==[29,53,43,59,67,71,73,97,223],
         "wrong #3124 input or signed projections")
    audit=[]

    def extend(keep,record,reducer):
        need(not audit and canonical(record)==canonical(seal["ledger_fold"]),
             "detached #3124 ledger")
        final,delta=reducer(keep,seal,dict(before=10,after=8,retire=[[769,17],[289,17]]))
        retires=record["retired"]+delta["retired"]
        spent=record["cumulative_stock_tests"]+delta["prior_stock_tests"]
        need(tuple(tuple(w["key"]) for w in final[:2])==PAIR and
             len(retires)==len(set(retires))==30 and record["new_keys_sha256"]==delta["old_keys_sha256"],
             "wrong #3124 ordered keys or prior retirement")
        step=dict(id="3124",commit=HEAD,predecessor=published["HEAD"],
                  receipt_sha256=PINS["receipt.json"],transition=delta,
                  cumulative_retires=len(retires),cumulative_stock_tests=spent)
        fold=dict(before=record["before"],after=len(final),retired=retires,
                  cumulative_retires=len(retires),cumulative_stock_tests=spent,
                  steps=record["steps"]+[step],old_keys_sha256=record["old_keys_sha256"],
                  new_keys_sha256=delta["new_keys_sha256"])
        audit.append((step,fold))
        return final

    def bind(result):
        need(len(audit)==1 and result["source_commit"]==result["policy"]["source_commit"]==HEAD
             and result["initially_open"]==8 and tuple(tuple(w["key"]) for w in result["windows"])==PAIR,
             "receipt left the authenticated #3124 scope")
        if "stock_tests" in result:
            need(result["stock_tests"]==result["gate_budget"]["candidates"]<=30000,
                 "stock count exceeds the two-key cap")
        result["ledger_3124"],result["ledger_fold"]=audit[0]
        return result

    source=raw["replay.py"].decode()
    source=replace(source,'PAIR = ((769,17),(289,17))','PAIR = ((289,1),(769,1))')
    source=replace(source,'tuple(w["key"])==(289,17)','tuple(w["key"])==(289,1)')
    source=replace(source,'        need(tuple(tuple(w["key"]) for w in keep[:2])==PAIR,"unexpected next ordered pair")\n','')
    source=replace(source,'        return keep\n','        return extend3124(keep,pending[0][1],reducer)\n')
    source=replace(source,'result["initially_open"]==10 and','result["initially_open"]==8 and')
    source=replace(source,'    source=replace(source,\"initial_open=12,max_keys=2,\",\"initial_open=10,max_keys=2,\")',
                '    source=replace(source,\"initial_open=12,max_keys=2,\",\"initial_open=8,max_keys=2,\")')
    source=replace(source,'return final,dict(policy,source_commit=HEAD,initial_open=10,',
                'return final,dict(policy,source_commit=HEAD,initial_open=8,')
    source=replace(source,'return final,dict(policy,source_commit=PUBLISHED,initial_open=10,',
                'return final,dict(policy,source_commit=PUBLISHED,initial_open=8,')
    source=replace(source,'    first=source.index(\"    need(len(audits)==1 and result\")',
                '    source=replace(source,\"translated_unit_gates=gates+[p])\",\"translated_unit_gates=gates+[p,223])\")\n'
                '    first=source.index(\"    need(len(audits)==1 and result\")')
    source=replace(source,'        depth_control=depth_two_control(result,native)',
                '        extra_cover=old73["cover_control"](result,engine)\n'
                '        prev["stock_provenance"](a.inputs,result,native,stocks,extra_cover)\n'
                '        result["multiblock_negative"]=extra_cover\n'
                '        depth_control=depth_two_control(result,native)')
    source=replace(source,'result.update(source_commit=HEAD,gate_budget=gate,stock_provenance=owners,',
                'result.update(source_commit=HEAD3124,gate_budget=gate,stock_provenance=owners,')
    source=replace(source,'"summarize":summarize,"PUBLISHED":HEAD}',
                '"summarize":summarize,"PUBLISHED":HEAD3124}')
    source=replace(source,'    raw_result=canonical(result)','    raw_result=canonical(bind3124(result))')
    source=replace(source,'canonical(projections(raw_result))','canonical(project3124(raw_result))')
    ns={"__file__":str(prior/"replay.py"),"__name__":"pinned_3124_replay",
        "extend3124":extend,"bind3124":bind,"HEAD3124":HEAD,"project3124":projections}
    sys.argv[1:]=delegate
    exec(compile(source,str(prior/"replay.py"),"exec"),ns)
    ns["main"]()


if __name__=="__main__":
    main()
