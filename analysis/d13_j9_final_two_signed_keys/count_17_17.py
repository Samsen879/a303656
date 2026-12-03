#!/usr/bin/env python3
"""Sealed count-only budget and candidate indices for the original (17,17) signed key."""
from hashlib import sha256
from json import loads
from pathlib import Path
from runpy import run_path

HERE=Path(__file__).resolve().parent
LOCAL=HERE.parent/"D13_j9_post4_frontier"
PINS={
    "replay.py":"955887e5c68d14819e6d75d619f038126061cb1d26880b363cd4a4cc4ab0049d",
    "receipt.json":"129c92df28a566ff5a7d388d11a58309224e88c08af1c10421cb866c957c7cd9",
    "projection_digests.json":"ed12cbfca98994e89da5206bcecca5adae1fe26f604494f958a37a4c87cce7cd",
}
KEY=(17,17)


def need(ok,message):
    if not ok:
        raise ValueError(message)


def read(name,h):
    raw=(LOCAL/name).read_bytes()
    need(sha256(raw).hexdigest()==h,f"wrong local source: {name}")
    return raw


def replace(source,needle,patch):
    need(source.count(needle)==1,"pinned source splice moved: "+needle[:70])
    return source.replace(needle,patch,1)


def main():
    raw={n:read(n,h) for n,h in PINS.items()}
    seal=loads(raw["receipt.json"])
    prior=run_path(str(LOCAL/"replay.py"))
    canonical=prior["canonical"]
    need(canonical(prior["projections"](raw["receipt.json"]))==raw["projection_digests.json"] and
         seal["open_after"]==2 and [w["key"] for w in seal["windows"]]==[[193,1],[17,1]],
         "wrong local two-key premise")
    planned=[]

    def plan(ledger,fold,reducer):
        need(not planned and canonical(fold)==canonical(seal["ledger_fold"]),
             "detached original local predecessor")
        remaining,delta=reducer(ledger,seal,dict(before=4,after=2,retire=[[193,1],[17,1]]))
        need([w["key"] for w in remaining]==[[17,17],[1,1]] and
             delta["old_keys_sha256"]==fold["new_keys_sha256"],"wrong true signed frontier")
        planned.append(dict(ordered_keys=[w["key"] for w in remaining],
                            ordered_keys_sha256=delta["new_keys_sha256"],
                            local_predecessor_sha256=PINS["receipt.json"]))
        return remaining

    def record(result,entries):
        need(len(planned)==1 and result["initially_open"]==2 and len(result["windows"])==1 and
             tuple(result["windows"][0]["key"])==KEY and
             "stock_tests" not in result and "open_after" not in result,
             "count-only route exceeded the literal key")
        result.pop("source_commit")
        result.pop("ledger_3134")
        result.pop("ledger_fold")
        result["policy"].pop("source_commit")
        gate=result["gate_budget"]
        if gate["candidates"]<=30000:
            bands=entries[KEY]
            data=canonical([[r,[i for i,_ in found]] for r,found in sorted(bands.items())])
            need(sum(len(v) for v in bands.values())==gate["candidates"],"lost native candidate rows")
            (HERE/"indices_17_17.json").write_bytes(data)
            result["indices_sha256"]=sha256(data).hexdigest()
        result.update(status="counted_only",stock_tests_performed=0,conditional_scope=planned[0])
        return result

    source=raw["replay.py"].decode()
    source=replace(source,"\nPAIR=((193,1),(17,1))\n","\nPAIR=((17,17),)\n")
    source=replace(source,'tuple(row["key"])==PAIR[depth]',
                    'depth==1 and tuple(row["key"])==PAIR[0]')
    source=replace(source,'need(tuple(tuple(w["key"]) for w in keep[:2])==PAIR and',
                    'need(tuple(tuple(w["key"]) for w in keep[:2])==((193,1),(17,1)) and')
    source=replace(source,'        return keep\n\n    def capture',
                    '        return plan_next(keep,fold,reducer)\n\n    def capture')
    source=replace(source,'initial_open=4,max_keys=2,','initial_open=2,max_keys=1,')
    source=replace(source,'result["initially_open"]==4 and len(controls)==2',
                    'result["initially_open"]==2 and len(controls)==1')
    source=replace(source,'GATES=[29,53,43,59,67,71,73,97,223,173]',
                    'GATES=[29,53,43,59,67,71,73,97,223,173,227]')
    source=replace(source,'carry["3134"]["policy"]["translated_unit_gates"]==GATES',
                    'carry["3134"]["policy"]["translated_unit_gates"]==GATES[:-1]')
    source=replace(source,'translated_unit_gates=gates+[p,223,173])',
                    'translated_unit_gates=gates+[p,223,173,227])')
    start=source.index("        if args.count_only or gate")
    end=source.index("\n    source=replace(",start)
    source=source[:start]+"        return record_count(result,entries)\n"+source[end:]
    ns={"__file__":str(LOCAL/"replay.py"),"__name__":"count_only",
        "plan_next":plan,"record_count":record}
    exec(compile(source,str(LOCAL/"replay.py"),"exec"),ns)
    ns["main"]()


if __name__=="__main__":
    main()
