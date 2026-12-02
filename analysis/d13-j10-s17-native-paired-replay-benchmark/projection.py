#!/usr/bin/env python3
"""Exact integer arithmetic on empirical runtimes for signed split projections."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from pathlib import Path

KEYS=((17,1),(17,17))
SLICE=((0,1232),(1232,2469))
LAST=2468
ENGINES=("packed","six","eight","six_scan")
MODES={
    "packed_eight":("packed","eight"),
    "six_eight":("six","eight"),
    "scan_only_eight":("six_scan","eight"),
}

def median(v):
    a=sorted(v)
    return (a[(len(a)-1)//2]+a[len(a)//2]+1)//2

def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()

def sha(x):
    return sha256(x).hexdigest()

def sketch(plan,metrics):
    out=[]
    for row,timing in zip(plan["rows"],metrics["signs"],strict=True):
        assert row["key"]==timing["key"]
        assert row["clips"]==2469
        points={int(i):c for i,c in timing["clips"].items()}
        assert sorted(points)==plan["samples"]
        cfull=[v for i,v in points.items() if i<LAST]
        assert len(cfull)==10
        tail=points[LAST]
        def tc(c):
            return c["prepare_us"]+c["scalar_and_physical_hash_us"]
        engage={e:dict(full_median_us=median([c["engine_us"][e] for c in cfull]),
                       full_max_us=max(c["engine_us"][e] for c in cfull),
                       tail_us=tail["engine_us"][e],
                       empty_median_us=median(timing["empty_request_us"][e]))
                for e in ENGINES}
        setup=metrics["native_setup_us"]+timing["prepare_row_us"]
        scalar=median([tc(c) for c in cfull])
        scalartail=tc(tail)
        def single(c,mode):
            return tc(c)+sum(c["engine_us"][e] for e in MODES[mode])
        modes={}
        for mode in MODES:
            data=[single(c,mode) for c in cfull]
            typical=median(data)
            worst=max(data)
            last=single(tail,mode)
            def cost(a,b,rate):
                n=min(b,LAST)-a
                return setup+n*rate+(last if b>LAST else 0)
            modes[mode]=dict(full_clip_median_us=typical,full_clip_max_us=worst,tail_us=last,
                full_sign_us=cost(0,2469,typical),splits_us=[cost(a,b,typical) for a,b in SLICE],
                split_max_rate_us=[cost(a,b,worst) for a,b in SLICE])
        batch8,mixed=timing["batches"]
        assert len(batch8["clips"])==8 and len(mixed["clips"])==3 and mixed["clips"][-1]==LAST
        def batch_us(x):
            num=x["engine_us"]
            return num["request_us"]+sum(num[e]["native_us"]+num[e]["parse_us"] for e in ("eight","six_scan"))
        b8=batch_us(batch8)+8*scalar
        b3=batch_us(mixed)+2*scalar+scalartail
        once=modes["scan_only_eight"]["full_clip_median_us"]
        tail_once=modes["scan_only_eight"]["tail_us"]
        def schedule(a,b):
            assert 0<=a<b<=2469
            has_tail=b>LAST
            full=min(b,LAST)-a
            mixed=int(has_tail and full>=2)
            solo_tail=int(has_tail and not mixed)
            batches,singletons=divmod(full-2*mixed,8)
            estimate=setup+batches*b8+singletons*once+mixed*b3+solo_tail*tail_once
            return dict(clip_range=[a,b],full_batches_of_8=batches,mixed_batches_of_3=mixed,
                        full_singletons=singletons,tail_singletons=solo_tail,projected_us=estimate)
        out.append(dict(key=row["key"],replay_setup_us=setup,engines=engage,scalar_prepare_median_us=scalar,
                       scalar_prepare_tail_us=scalartail,rank=dict(prefix=row["visits"][0],four=row["visits"][1],
                           six=row["visits"][2],eight=row["terminal"],packed_words=row["visits"][3]),
                       modes=modes,fast_batched=dict(full_batch_us=b8,mixed_batch_us=b3,
                           full_sign=schedule(0,2469),splits=[schedule(a,b) for a,b in SLICE])))
    return out

if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument("evidence",type=Path)
    a=p.parse_args()
    plan_raw=(a.evidence/"plan.json").read_bytes()
    metrics_raw=(a.evidence/"metrics.json").read_bytes()
    exact_raw=(a.evidence/"exact.json").read_bytes()
    plan,metrics,exact=map(loads,(plan_raw,metrics_raw,exact_raw))
    assert exact["plan_sha256"]==sha(plan_raw) and exact["whole_gcd"] is None
    assert [tuple(w["key"]) for w in plan["rows"]]==list(KEYS)
    result=dict(plan_sha256=sha(plan_raw),exact_sha256=sha(exact_raw),metrics_sha256=sha(metrics_raw),
                kind="empirical integer-microsecond model, one worker",
                reference_split=list(map(list,SLICE)),signs=sketch(plan,metrics))
    print(canonical(result).decode(),end="")
