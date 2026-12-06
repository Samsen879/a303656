#!/usr/bin/env python3
"""Fresh bounded native run of the original D-13 j=10 (1,17) row."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import ceil
from pathlib import Path
from resource import RLIMIT_AS, RUSAGE_CHILDREN, RUSAGE_SELF, getrlimit, getrusage, setrlimit
from subprocess import Popen, TimeoutExpired
from time import monotonic_ns, sleep
from zipfile import ZipFile
import os
import runpy
import signal
import sys

KEY = [1, 17]
FIRST, LAST, WHOLE = 0, 960, 16001
BATCH, SAMPLE_CLIPS = 8, 40
HARD, TARGET, STOP_ADMISSION = 900, 840, 870
PACKED_US = 8_000_000
PARENT_MIB, WORKER_MIB = 48, 112
MAX_COMBINED_KIB = (PARENT_MIB + 2 * WORKER_MIB) * 1024
RANK = "0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52"
SAMPLE = "08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850"
SAMPLE_PLAN = "422ab6514462b3f5ad99f6e1dbd9fb2095c7d4684e8e82c342c9462b9e169d1a"
COMPARE = "255161d743bddfb9baa115e064bc64484306c882e378cb35233a1b716024fea9"
LEDGER = "36f4146c53f4dedbcd918c39e622d2ae871ceaef0921ab06810180905f4970e1"
F = 44207255603145529268429377537
LOW = 6052340913597920775225260228174851431103096879347420921089
HIGH = 6182504721181719864649965336131991909024182184542026695705
WORD = 323323
OPTIONS = ("sample", "mount", "archive", "budget", "driver", "previous", "out", "ledger",
           "antecedent", "native-source", "legacy", "legacy-source", "packed",
           "packed-source", "eight", "band-source", "six", "six-source", "six-scan", "six-scan-source")


def sha(data):
    return sha256(data).hexdigest()


def canonical(value):
    return (dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def decode(raw):
    obj = loads(raw)
    assert canonical(obj) == raw
    return obj


def bounds(row, i):
    a, b, n = row["native"]
    w = row["clip_width"]
    assert row["key"] == KEY and 0 <= i < row["clips"]
    index = [i*w, min((i+1)*w, n)-1]
    u = [a+b*x for x in index]
    e = [F*x for x in u]
    assert LOW <= e[0] <= e[1] <= HIGH and all(x % 96 == 17 for x in e)
    return index, u, e


def named_bounds(row, i):
    index, u, e = bounds(row, i)
    return dict(clip=i, index=index, u=u, e=e, positions=index[1]-index[0]+1)


def build_plan(rank_raw, sample_raw, ledger_raw):
    assert (sha(rank_raw), sha(sample_raw), sha(ledger_raw)) == (RANK, SAMPLE_PLAN, LEDGER)
    rank, sample, ledger = map(decode, (rank_raw, sample_raw, ledger_raw))
    assert ledger["after"] == dict(nonempty_excluded=68, empty=5, open=1)
    assert ledger["open_keys"] == [KEY] and not ledger["phase_closed"]
    (row,) = (w for w in rank["windows"] if w["key"] == KEY)
    a, b, n = row["native"]
    assert rank["phase"] == sample["phase"] == 10 and sample["rank_sha256"] == RANK
    assert (a,b,n,row["clip_width"],row["clips"],row["terminal"]) == (
        136908315864042726590460840497, 334731302496, 8796306673154234, 1 << 39, WHOLE, 2797906084)
    assert b == 32 * 3**21 and a % 9 == 5 and b % 9 == 0
    lo, hi = row["physical"]
    assert (lo,hi) == ((LOW+F-1)//F,HIGH//F)
    assert a-b < lo <= a <= a+b*(n-1) <= hi < a+b*n
    assert row["order"] == [61,79,89,47,31,37,23,41]
    assert row["shape"] == [20157877,50688,1147,1081621]
    assert row["cover"] == dict(blocks=[31],edges=[[30,31],[31,33]],modulus_bits=3635,native_mod9=5)
    endpoints = [named_bounds(row,i) for i in (0,39,959,960,16000)]
    first, _, last, seam, final = endpoints
    assert last["index"][1]+1 == seam["index"][0] and last["e"][1]+F*b == seam["e"][0]
    assert final["positions"] == 213650946234 and final["index"][1] == n-1
    assert first["e"][0] == 6052340913597920778347139358395047149397369649583551715889
    assert last["e"][1] == 6060150552362286327756104742800827896842841302597597676497
    assert final["e"][1] == 6182504721181719859612508715470539247832421346645552661905
    (control,) = (r for r in rank["controls"] if r["key"] == KEY and r["index"][0] == 0)
    assert control["index"] == first["index"] and control["e"] == first["e"] and control["terminal"] == 174378
    plan = {k:sample[k] for k in ("phase","rank_sha256","stock_blocks","engine_source_sha256","anchors","literal_control")}
    plan.update(kind="original j10 (1,17) fresh first block", whole_windows=[row], reference_only=[],
                clip_ranges=[[FIRST,LAST]], packed_reference_clips=[FIRST,LAST-1],
                endpoints=endpoints, opening_rank_control=control,
                route=dict(key=KEY,phase=10,exponent_mod96=17,native_mod9=5,
                           native_orientation="increasing",inclusive_clip_indices=True,
                           prefix_modulus=WORD,mask_alignment_modulus=323,
                           quotient_stride=b*WORD,exponent_stride=F*b,
                           base_gate_order=row["order"][:4],six_gate_order=row["order"][:6],
                           eight_gate_order=row["order"],cover=row["cover"]),
                engines=["scan_only_six","standard_eight","packed"],
                sampled_harness_sha256=SAMPLE,sampled_plan_sha256=SAMPLE_PLAN,
                compare_source_sha256=COMPARE,baseline_ledger_sha256=LEDGER,
                calibration_clips=SAMPLE_CLIPS,batch_clips=BATCH,
                hard_seconds=HARD,forecast_seconds=TARGET,stop_admission_seconds=STOP_ADMISSION,
                coordinator_address_space_mib=PARENT_MIB,worker_address_space_mib=WORKER_MIB)
    return plan


def context(a):
    source_path = Path(__file__).with_name("native_compare.py")
    assert sha(source_path.read_bytes()) == COMPARE and sha(a.sample.read_bytes()) == SAMPLE
    with ZipFile(a.sample) as z:
        sums = [line.split("  ", 1) for line in z.read("SHA256SUMS").decode().splitlines()]
        assert len({name for _,name in sums}) == len(sums)
        assert all(sha(z.read(name)) == pin for pin,name in sums)
        for name in ("harness.py","derive_six_scan.py","six_scan.cpp"):
            assert z.read(name) == (a.mount/name).read_bytes()
        sample_raw = z.read("evidence/plan.json")
    u = runpy.run_path(str(source_path))
    h = runpy.run_path(str(a.mount/"harness.py"))
    a.bands = a.eight
    d, sample_plan, source, budget = h["inputs"](a)
    assert canonical(sample_plan) == sample_raw
    if a.archive.is_dir():
        rank_raw = (a.archive/"exact.json").read_bytes()
    else:
        with ZipFile(a.archive) as z:
            rank_raw = z.read("exact.json")
    plan = build_plan(rank_raw, sample_raw, a.ledger.read_bytes())
    return u, d, h, plan, source, budget


def clock_us(a):
    return (monotonic_ns() - a.clock_ns + 999) // 1000


def rss():
    return [getrusage(k).ru_maxrss for k in (RUSAGE_SELF,RUSAGE_CHILDREN)]


def fits_rss(peaks):
    return (len(peaks) == 2 and all(0 < p <= WORKER_MIB*1024 for p in peaks)
            and sum(peaks)+PARENT_MIB*1024 <= MAX_COMBINED_KIB)


def project(elapsed_us, slow_us, remaining, packed_checks):
    assert 0 <= remaining <= LAST and slow_us > 0
    return elapsed_us + ceil(remaining/BATCH)*slow_us + packed_checks*PACKED_US


def seal(d, path, value):
    d["immutable"](path, canonical(value))


def seal_receipt(d, folder, r):
    seal(d, folder/f"whole-1-17-{r['clip']:05d}.json",
         dict(receipt=r,sha256=sha(canonical(r))))


def opening_pack(a, h, helper, k, g, model, M, plan, receipt, captured):
    lo, hi = receipt["index"]
    job = k["job"](model,lo,hi,g)
    (payload,atoms,info,text), took = h["packed_call"](a,helper,g,model,job,M)
    control = plan["opening_rank_control"]
    assert len(captured) == 1 and payload == captured[0] and not text
    assert sha(payload) == receipt["stream_hashes"][0] == control["stream_sha256"]
    assert h["normalize_atoms"](atoms,M) == receipt["atoms"]
    assert (receipt["index"],receipt["e"],receipt["terminal"],receipt["product"],receipt["gcd"]) == (
        control["index"],control["e"],control["terminal"],control["product"],control["gcd"])
    v = receipt["visits"]
    assert list(info[:3]) == [v[0],v[3],receipt["terminal"]]
    receipt["packed_reference"] = dict(stream_sha256=sha(payload),atom_sha256=receipt["atom_hashes"][0],
                                       prime_words=v[3],terminal=receipt["terminal"])
    assert receipt["packed_reference"]["atom_sha256"] == control["atom_sha256"]
    return took


def worker(a,u,d,h,plan,source,budget):
    assert (a.out/"plan.json").read_bytes() == canonical(plan)
    ph = sha(canonical(plan))
    spool = a.out/"clips"
    spool.mkdir()
    row = plan["whole_windows"][0]
    d["native"].__globals__["AS_CAP"] = WORKER_MIB*1024**2
    helper,k,g,products,blocks = d["native"](a,plan,source,budget)
    stock = d["validate_stocks"](blocks,plan)
    M = products[(31,)]
    assert M == stock[31] and M.bit_length() == 3635 and g["ALIGNED"] == WORD
    actual = next(w for w in g["windows"] if [w["s"],w["phase"]] == KEY)
    model = d["row_model"](g,k,actual,row,products)
    assert model["key"] == KEY and model["stage"].keys() == {32} and set(model["tags"].values()) == {32}
    for p in plan["endpoints"]:
        assert d["endpoints"](row,p["clip"]) == bounds(row,p["clip"])
    seal(d,a.out/"stocks.json",blocks)
    gate_data = [[p,sorted(model["gates"][p])] for p in sorted(model["gates"])]
    seal(d,a.out/"signed_route.json",dict(route=plan["route"],native=model["native"],physical=model["physical"],
              starts=len(model["starts"]),starts_sha256=sha(canonical(model["starts"])),
              gate_data=gate_data,tags=sorted(model["tags"].items()),
              stock31_sha256=sha(format(M,"x").encode()),prefix_visits=model["after_prefix"]))
    captured = []
    scalar = h["independent_scalar"]

    def capture_opening(raw,model,job,expected):
        if job[1] == 0:
            captured.append(raw)
        return scalar(raw,model,job,expected)

    h["independent_scalar"] = capture_opening
    timings, pending = [], []
    work = [0]*4
    for i in range(FIRST,SAMPLE_CLIPS,BATCH):
        assert clock_us(a) < (STOP_ADMISSION-16)*10**6
        t = monotonic_ns()
        inds = list(range(i,i+BATCH))
        rows, costs = u["compare"](a,d,h,helper,k,g,row,model,M,inds,ph,[31],set())
        assert [q["clip"] for q in rows] == inds and all(q["key"] == KEY for q in rows)
        pending.extend(rows)
        timings.append((monotonic_ns()-t+999)//1000)
        work = [x+y for x,y in zip(work,costs,strict=True)]
    h["independent_scalar"] = scalar
    spent, peaks = clock_us(a), rss()
    slow = max(timings)
    projected = project(spent,slow,LAST-SAMPLE_CLIPS,2)
    cal = dict(range=[FIRST,SAMPLE_CLIPS],batch_us=timings[:],elapsed_us=spent,projected_us=projected,
               packed_reserve_us=2*PACKED_US,rss_kib=peaks,fits_rss=fits_rss(peaks))
    seal(d,a.out/"calibration.json",cal)
    print("CALIBRATION",cal,flush=True)
    assert cal["fits_rss"] and clock_us(a)+PACKED_US < STOP_ADMISSION*10**6
    work[3] += opening_pack(a,h,helper,k,g,model,M,plan,pending[0],captured)
    captured.clear()
    for receipt in pending:
        seal_receipt(d,spool,receipt)
    pending.clear()
    spent, peaks = clock_us(a), rss()
    projected_after = project(spent,slow,LAST-SAMPLE_CLIPS,1)
    admitted = max(projected,projected_after) < TARGET*10**6 and fits_rss(peaks)
    decision = dict(elapsed_us=spent,projected_us=projected_after,packed_reserve_us=PACKED_US,
                    rss_kib=peaks,admitted=admitted)
    seal(d,a.out/"admission.json",decision)
    print("ADMISSION",decision,flush=True)
    count, stop = SAMPLE_CLIPS, "finished" if admitted else "forecast_or_rss"
    if admitted:
        for i in range(SAMPLE_CLIPS,LAST,BATCH):
            if clock_us(a)+max(PACKED_US,max(timings)) >= STOP_ADMISSION*10**6 or not fits_rss(rss()):
                stop = "deadline_or_rss"
                break
            t = monotonic_ns()
            inds = list(range(i,i+BATCH))
            rows, costs = u["compare"](a,d,h,helper,k,g,row,model,M,inds,ph,[31],{LAST-1})
            assert [q["clip"] for q in rows] == inds and all(q["key"] == KEY for q in rows)
            for receipt in rows:
                seal_receipt(d,spool,receipt)
            count += len(rows)
            timings.append((monotonic_ns()-t+999)//1000)
            work = [x+y for x,y in zip(work,costs,strict=True)]
            if count % 128 == 0 or count == LAST:
                print("SEALED",count,clock_us(a),flush=True)
    seal(d,a.out/"metrics.json",dict(verified=count,elapsed_us=clock_us(a),rss_kib=rss(),
                                    max_batch_us=max(timings),phase_us=work,stop=stop))


def main():
    started = monotonic_ns()
    p = ArgumentParser(description=__doc__)
    p.add_argument("action", choices=("run","worker"))
    for name in OPTIONS:
        p.add_argument("--"+name,required=True,type=Path)
    p.add_argument("--clock-ns",type=int)
    a = p.parse_args()
    assert __debug__
    _, ceiling = getrlimit(RLIMIT_AS)
    size = (WORKER_MIB if a.action == "worker" else PARENT_MIB)*1024**2
    setrlimit(RLIMIT_AS,(size,size if a.action == "worker" else ceiling))
    u,d,h,plan,source,budget = context(a)
    if a.action == "worker":
        assert a.clock_ns and a.clock_ns <= started
        worker(a,u,d,h,plan,source,budget)
        return
    a.clock_ns = a.clock_ns or started
    assert a.clock_ns <= started
    a.out.mkdir()
    seal(d,a.out/"plan.json",plan)
    seal(d,a.out/"run_identity.json",dict(key=KEY,plan_sha256=sha(canonical(plan)),
             executables_sha256={k:sha(getattr(a,k).read_bytes()) for k in ("legacy","packed","eight","six","six_scan")}))
    args = [item for k in OPTIONS for item in ("--"+k,str(getattr(a,k.replace("-","_"))))]
    with (a.out/"worker.log").open("x") as log:
        proc = Popen([sys.executable,"-IB",__file__,"worker",*args,"--clock-ns",str(a.clock_ns)],
                     stdout=log,stderr=log,start_new_session=True)
        try:
            while proc.poll() is None and clock_us(a) < (HARD-2)*10**6:
                sleep(.2)
        finally:
            if proc.poll() is None:
                os.killpg(proc.pid,signal.SIGTERM)
            try:
                proc.wait(timeout=.5)
            except TimeoutExpired:
                os.killpg(proc.pid,signal.SIGKILL)
                proc.wait()
    result = dict(elapsed_us=clock_us(a),return_code=proc.returncode)
    seal(d,a.out/"wave.json",result)
    print("WAVE",result,flush=True)


if __name__ == "__main__":
    main()
