#!/usr/bin/env python3
"""Serial continuation of the frozen original (1,17) phase-10 row."""
from argparse import ArgumentParser
from math import ceil
from pathlib import Path
from resource import RLIMIT_AS, getrlimit, setrlimit
from runpy import run_path
from subprocess import Popen, TimeoutExpired
from time import monotonic_ns, sleep
from zipfile import ZipFile
import os
import signal
import sys

PREDECESSOR = "54fe66eb9048515bbac772400c9e99f2a5c01e3a8063b360484214b2690beb76"
CERTIFICATE = "5b85406a983edb7b9f10d803687e193524f2019e91d297daf872ca5aeef24f95"
PREDECESSOR_PLAN = "d8e8b9eebc1c459e21bba34708e6315337ebfa93ef8db8631e5c4916ce3ffadc"
FIRST_RUNNER = "918d85ad53cc2ac5fb9c0b77933c95bffa73366aaae10522b91f0ea0843fb056"
PRIMARY = [960, 2400]
EXTRA_CAP, EXTRA_RESERVE_US = 192, 60_000_000

FIRST_SRC = Path(__file__).with_name("sign17.py")
from hashlib import sha256
assert sha256(FIRST_SRC.read_bytes()).hexdigest() == FIRST_RUNNER
P = run_path(str(FIRST_SRC))
(KEY, WHOLE, BATCH, SAMPLE, HARD, TARGET, STOP_ADMISSION, PACKED_US, PARENT_MIB, WORKER_MIB) = (
    P[k] for k in ("KEY","WHOLE","BATCH","SAMPLE_CLIPS","HARD","TARGET","STOP_ADMISSION",
                   "PACKED_US","PARENT_MIB","WORKER_MIB"))
canonical, decode, sha = (P[k] for k in ("canonical","decode","sha"))
OPTIONS = (*P["OPTIONS"], "prior", "seed_spool")


def prior_fields(raw, raw_plan):
    assert sha(raw) == CERTIFICATE and sha(raw_plan) == PREDECESSOR_PLAN
    old = decode(raw)
    assert (old["key"],old["phase"],old["sealed_ranges"],old["verified_terminal"],old["verified_clips"],
            old["whole_gcd"],old["whole_status"],old["whole_missing_ranges"]) == (
        KEY,10,[[0,960]],167872016,960,None,"open",[[960,WHOLE]])
    assert old["plan_sha256"] == PREDECESSOR_PLAN and old["packed_reference_clips"] == [0,959]
    return old


def budget_extra(elapsed_us, slow_batch_us):
    assert slow_batch_us > 0
    slots = (TARGET*10**6-elapsed_us-EXTRA_RESERVE_US)//slow_batch_us
    return dict(elapsed_us=elapsed_us,slow_batch_us=slow_batch_us,reserve_us=EXTRA_RESERVE_US,
                admitted_batches=min(EXTRA_CAP//BATCH,max(0,slots)))


def stage_plan(base, span, stage, left):
    lo,hi = span
    if stage == "main":
        assert span == PRIMARY
    else:
        assert stage == "extra" and lo == PRIMARY[1] and SAMPLE <= hi-lo <= EXTRA_CAP and (hi-lo)%BATCH == 0
    row = base["whole_windows"][0]
    endpoints = [P["named_bounds"](row,i) for i in (lo,lo+SAMPLE-1,hi-1,hi,WHOLE-1)]
    assert left == P["named_bounds"](row,lo-1)
    assert left["index"][1]+1 == endpoints[0]["index"][0]
    assert left["e"][1]+base["route"]["exponent_stride"] == endpoints[0]["e"][0]
    assert endpoints[2]["index"][1]+1 == endpoints[3]["index"][0]
    plan = dict(base)
    plan.pop("opening_rank_control")
    plan.update(kind=f"original j10 (1,17) serial continuation {stage}",
                clip_ranges=[span],packed_reference_clips=[lo,hi-1],endpoints=endpoints,
                left_seam=left,admission_stage=stage,predecessor_sha256=PREDECESSOR,
                predecessor_certificate_sha256=CERTIFICATE,predecessor_plan_sha256=PREDECESSOR_PLAN)
    return plan


def context(a):
    assert sha(a.prior.read_bytes()) == PREDECESSOR
    with ZipFile(a.prior) as z:
        raw = z.read("range_certificate.json")
        raw_plan = z.read("evidence/plan.json")
        assert z.read("sign17.py") == FIRST_SRC.read_bytes()
    old = prior_fields(raw,raw_plan)
    u,d,h,base,source,budget = P["context"](a)
    assert canonical(base) == raw_plan
    return u,d,h,base,source,budget,old


def project(spent,slow,remaining,closing):
    assert 0 <= remaining <= PRIMARY[1]-PRIMARY[0] and slow>0
    return spent+ceil(remaining/BATCH)*slow+closing*PACKED_US


def clock(a):
    return P["clock_us"](a)


def seal(d,path,value):
    P["seal"](d,path,value)


def worker(a,u,d,h,base,source,budget,old):
    root = a.out/a.stage
    plan_raw = (root/"plan.json").read_bytes()
    plan = decode(plan_raw)
    ph = sha(plan_raw)
    (span,) = plan["clip_ranges"]
    lo,hi = span
    row = base["whole_windows"][0]
    left = old["last_included"] if a.stage == "main" else P["named_bounds"](row,lo-1)
    assert plan == stage_plan(base,span,a.stage,left)
    spool = root/"clips"
    spool.mkdir()
    d["native"].__globals__["AS_CAP"] = WORKER_MIB*1024**2
    helper,k,g,products,blocks = d["native"](a,plan,source,budget)
    stock = d["validate_stocks"](blocks,plan)
    M = products[(31,)]
    assert M == stock[31] and M.bit_length() == 3635 and g["ALIGNED"] == P["WORD"]
    actual = next(w for w in g["windows"] if [w["s"],w["phase"]] == KEY)
    model = d["row_model"](g,k,actual,row,products)
    assert model["key"] == KEY and model["stage"].keys() == {32} and set(model["tags"].values()) == {32}
    for p in (*plan["endpoints"],plan["left_seam"]):
        assert d["endpoints"](row,p["clip"]) == P["bounds"](row,p["clip"])
    seal(d,root/"stocks.json",blocks)
    seal(d,root/"signed_route.json",dict(route=plan["route"],native=model["native"],physical=model["physical"],
          starts=len(model["starts"]),starts_sha256=sha(canonical(model["starts"])),
          gate_data=[[p,sorted(model["gates"][p])] for p in sorted(model["gates"])],
          tags=sorted(model["tags"].items()),stock31_sha256=sha(format(M,"x").encode()),
          prefix_visits=model["after_prefix"]))
    timings, work, new, stop = [], [0]*4, 0, "finished"
    packed = set(plan["packed_reference_clips"])
    seed_count = SAMPLE if a.stage == "main" else 0
    if seed_count:
        seed = a.seed_spool/"main"
        assert (seed/"plan.json").read_bytes()==plan_raw
        for n in ("stocks.json","signed_route.json"):
            assert (seed/n).read_bytes()==(root/n).read_bytes()
        names = sorted(p.name for p in (seed/"clips").glob("whole-*.json"))
        assert names==[f"whole-1-17-{i:05d}.json" for i in range(lo,lo+seed_count)]
        retained = []
        for i,name in enumerate(names,lo):
            raw = (seed/"clips"/name).read_bytes()
            box = decode(raw)
            q = box["receipt"]
            assert box["sha256"]==sha(canonical(q))
            assert (q["key"],q["clip"],q["plan_sha256"],q["cover"],q["modulus_bits"])==(KEY,i,ph,[31],3635)
            assert (q["index"],q["u"],q["e"])==P["bounds"](row,i)
            assert (q["packed_reference"] is not None)==(i in packed)
            assert q["stream_hashes"][0]==q["stream_hashes"][1]
            assert q["atom_hashes"]==[sha(canonical(q["atoms"]))]*2
            assert q["terminal"]==sum(v for _,v,_ in q["atoms"])
            d["immutable"](spool/name,raw)
            retained.append([i,sha(raw)])
        seal(d,root/"seed_receipts.json",retained)
    for i in range(lo+seed_count,hi,BATCH):
        next_budget = max(PACKED_US,max(timings,default=0))
        if clock(a)+next_budget >= STOP_ADMISSION*10**6 or not P["fits_rss"](P["rss"]()):
            stop = "deadline_or_rss"
            break
        start = monotonic_ns()
        inds = list(range(i,i+BATCH))
        rows,costs = u["compare"](a,d,h,helper,k,g,row,model,M,inds,ph,[31],packed)
        assert [r["clip"] for r in rows] == inds and all(r["key"] == KEY for r in rows)
        for r in rows:
            P["seal_receipt"](d,spool,r)
        new += len(rows)
        timings.append((monotonic_ns()-start+999)//1000)
        work = [v+w for v,w in zip(work,costs,strict=True)]
        if new == SAMPLE:
            spent, rss = clock(a), P["rss"]()
            # The opening packed check was paid once in spent.
            steady = max(timings if seed_count else timings[1:])
            pred = project(spent,steady,hi-lo-seed_count-SAMPLE,int(new < hi-lo-seed_count))
            cal = dict(range=[lo+seed_count,lo+seed_count+SAMPLE],batch_us=timings[:],elapsed_us=spent,projected_us=pred,
                       fits_rss=P["fits_rss"](rss),rss_kib=rss,under_forecast=pred<TARGET*10**6)
            seal(d,root/"calibration.json",cal)
            print("CALIBRATION",a.stage,cal,flush=True)
            if not cal["fits_rss"] or (a.stage == "extra" and not cal["under_forecast"] and new+seed_count < hi-lo):
                stop = "forecast_or_rss"
                break
        if new%128 == 0 or new+seed_count == hi-lo:
            print("SEALED",a.stage,i+BATCH,new+seed_count,clock(a),flush=True)
    seal(d,root/"metrics.json",dict(verified=new+seed_count,newly_scanned=new,seeded=seed_count,elapsed_us=clock(a),rss_kib=P["rss"](),
                                    max_batch_us=max(timings,default=0),phase_us=work,stop=stop))


def child(a,d,stage):
    args = [item for k in OPTIONS for item in ("--"+k.replace("_","-"),str(getattr(a,k.replace("-","_"))))]
    with (a.out/stage/"worker.log").open("x") as log:
        proc = Popen([sys.executable,"-IB",__file__,"worker",*args,"--stage",stage,
                      "--clock-ns",str(a.clock_ns)],stdout=log,stderr=log,start_new_session=True)
        try:
            while proc.poll() is None and clock(a) < (HARD-2)*10**6:
                sleep(.2)
        finally:
            if proc.poll() is None:
                os.killpg(proc.pid,signal.SIGTERM)
            try:
                proc.wait(timeout=.5)
            except TimeoutExpired:
                os.killpg(proc.pid,signal.SIGKILL)
                proc.wait()
    result = dict(elapsed_us=clock(a),return_code=proc.returncode)
    seal(d,a.out/stage/"wave.json",result)
    print("WAVE",stage,result,flush=True)
    return result


def prepare_stage(a,d,base,span,stage,left):
    root = a.out/stage
    root.mkdir()
    seal(d,root/"plan.json",stage_plan(base,span,stage,left))


def main():
    started = monotonic_ns()
    p = ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("run","worker"))
    for name in OPTIONS:
        p.add_argument("--"+name.replace("_","-"),required=True,type=Path)
    p.add_argument("--clock-ns",type=int)
    p.add_argument("--startup-charge-us",type=int,default=0)
    p.add_argument("--stage",choices=("main","extra"))
    a = p.parse_args()
    assert __debug__
    _,ceiling = getrlimit(RLIMIT_AS)
    cap = (WORKER_MIB if a.action == "worker" else PARENT_MIB)*1024**2
    setrlimit(RLIMIT_AS,(cap,cap if a.action == "worker" else ceiling))
    u,d,h,base,source,budget,old = context(a)
    if a.action == "worker":
        assert a.clock_ns and a.clock_ns <= started and a.stage
        worker(a,u,d,h,base,source,budget,old)
        return
    assert a.stage is None
    assert 0 <= a.startup_charge_us < HARD*10**6
    a.clock_ns = (a.clock_ns or started) - 1000*a.startup_charge_us
    assert a.clock_ns <= started and clock(a) < STOP_ADMISSION*10**6
    a.out.mkdir()
    seal(d,a.out/"run_identity.json",dict(key=KEY,primary=PRIMARY,predecessor=PREDECESSOR,
               baseline_plan=PREDECESSOR_PLAN,baseline_certificate=CERTIFICATE,
               hard_seconds=HARD,forecast_seconds=TARGET,serial_workers=1,startup_charge_us=a.startup_charge_us,
               executables_sha256={k:sha(getattr(a,k).read_bytes())
                                  for k in ("legacy","packed","eight","six","six_scan")}))
    prepare_stage(a,d,base,PRIMARY,"main",old["last_included"])
    result = child(a,d,"main")
    pmain = a.out/"main"/"metrics.json"
    if result["return_code"] or not pmain.is_file():
        return
    main = decode(pmain.read_bytes())
    if main["verified"] != PRIMARY[1]-PRIMARY[0] or main["stop"] != "finished":
        return
    probe = decode((a.seed_spool/"main"/"wave.json").read_bytes())
    pident = decode((a.seed_spool/"run_identity.json").read_bytes())
    assert probe["return_code"]==1
    worst = max(main["max_batch_us"],probe["elapsed_us"]-pident["startup_charge_us"])
    decision = budget_extra(clock(a),worst)
    seal(d,a.out/"extra_decision.json",decision)
    print("EXTRA_DECISION",decision,flush=True)
    extra = BATCH*decision["admitted_batches"]
    if extra >= SAMPLE:
        lo = PRIMARY[1]
        left = P["named_bounds"](base["whole_windows"][0],lo-1)
        prepare_stage(a,d,base,[lo,lo+extra],"extra",left)
        child(a,d,"extra")


if __name__ == "__main__":
    main()
