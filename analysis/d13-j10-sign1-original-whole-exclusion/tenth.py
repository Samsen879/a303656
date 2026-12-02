#!/usr/bin/env python3
"""One-worker continuation of the original (1,1) window."""
from argparse import ArgumentParser
from hashlib import sha256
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

CONT = "17ec8afc1fab3d952b7325f941827ec452e644d47c91333fb4216e0a8e78f66b"
CERT = "295449cda85a81114e692c0cf2e39a9a82e74fcfb66dfce4e1e9ffa25bb502da"
FOURTH_RAW = "5883a2c46dfbfa7135faca144b421cd748d2461e7d72ab71a0a7451a9a376c10"
WORKER = "82b4a1b578c7cb02db74aa20909802871de5565b3bc2b2ec1a3f0fff5cb3fd2b"
PLAN = "ef5ea1cff8f1b908919aeac1d19a2e3d8c77b6686f303b38f3d3c7664c1ba0b8"
FIRST, LAST, WHOLE = 14656, 16001, 16001
NS, HARD, TARGET = 10**9, 900, 840
PACKED_RESERVE_US = 8_000_000
CALIBRATION_CLIPS = 40
OPTIONS = ("fourth", "continuation", "old-worker", "prior", "extract", "sample", "mount", "archive",
           "budget", "driver", "previous", "prior-sign1", "prior-sign17", "predecessor",
           "out", "antecedent", "native-source", "legacy", "legacy-source", "packed",
           "packed-source", "eight", "band-source", "six", "six-source", "six-scan", "six-scan-source")


def sha(data):
    return sha256(data).hexdigest()


def base_plan(old, span, stage):
    lo, hi = span
    assert (lo, hi, stage) == (FIRST, WHOLE, "main")
    return dict(old, kind="tenth serial main", parent_plan_sha256=PLAN,
                prior_sha256=CONT, prior_certificate_sha256=CERT,
                admitted_range=[lo, hi], clip_ranges=[[lo, hi]],
                packed_reference_clips=[lo, hi - 1])


def endpoint_preflight(row, native_bounds):
    a, b, n = row["native"]
    width = row["clip_width"]
    factor = 44207255603145529268429377537
    assert (a, b, n, width, row["clips"]) == (
        136908315864042726839619247105, 334731302496, 8796306673154233, 549755813888, WHOLE)
    assert row["cover"]["blocks"] == [31] and row["cover"]["modulus_bits"] == 3635

    def at(i):
        coords = [i * width, min(n, (i + 1) * width) - 1]
        u = [a + b * j for j in coords]
        e = [factor * j for j in u]
        assert (coords, u, e) == native_bounds(row, i)
        return dict(clip=i, index=coords, u=u, e=e, positions=coords[1] - coords[0] + 1)

    first, left, right, last = (at(i) for i in (0, FIRST - 1, FIRST, WHOLE - 1))
    assert left["e"][1] + factor * b == right["e"][0]
    assert last["index"] == [8796093022208000, 8796306673154232]
    assert 0 < last["positions"] == 213650946233 < width
    assert first["e"][0] == 6052340913597920789361748724987367214658061275479739280385
    assert right["e"][0] == 6171568065400568402914584576883608815344936653458999946241
    assert last["e"] == [
        6182501559670680192803709261991997783093514744889412496385,
        6182504721181719855829565834248362226432457417391205794049,
    ]
    return dict(first=first, predecessor_last=left, continuation_first=right, last=last,
                position_count=n, clip_width=width, exponent_stride=factor * b)


def elapsed(a):
    return (monotonic_ns() - a.clock_ns) / NS


def seal(d, path, value):
    d["immutable"](path, d["canonical"](value))


def context(a):
    assert sha(a.continuation.read_bytes()) == CONT
    with ZipFile(a.continuation) as z:
        raw = z.read("range_certificate.json")
    assert sha(raw) == CERT and sha(a.fourth.read_bytes()) == FOURTH_RAW
    with ZipFile(a.fourth) as z:
        worker = z.read("fourth.py")
    assert sha(worker) == WORKER and worker == a.old_worker.read_bytes()
    w = runpy.run_path(str(a.old_worker))
    u, d, h, template, source, budget, saved = w["context"](a)
    prior = d["read_raw"](raw)
    assert (prior["key"], prior["sealed_ranges"], prior["verified_terminal"], prior["whole_gcd"],
            prior["whole_missing_ranges"]) == ([1, 1], [[0, FIRST]], 2562818605, None, [[FIRST, WHOLE]])
    return u, d, h, template, source, budget, saved


def worker(a, u, d, h, old, source, budget, saved):
    folder = a.out / a.stage
    plan = d["read_raw"]((a.out / f"{a.stage}_plan.json").read_bytes())
    lo, hi = plan["admitted_range"]
    assert plan == base_plan(old, (lo, hi), a.stage)
    digest = sha(d["canonical"](plan))
    row = plan["whole_windows"][0]
    assert row["key"] == [1, 1] and row["clips"] == WHOLE
    seal(d, a.out / "endpoint_preflight.json", endpoint_preflight(row, d["endpoints"]))
    folder.mkdir()
    d["native"].__globals__["AS_CAP"] = 112 * 1024**2
    helper, k, g, products, blocks = d["native"](a, plan, source, budget)
    assert blocks == saved["stock"]
    d["validate_stocks"](blocks, plan)
    seal(d, folder / "stocks.json", blocks)
    actual = next(x for x in g["windows"] if (x["s"], x["phase"]) == (1, 1))
    model = d["row_model"](g, k, actual, row, products)
    modulus = products[(31,)]
    assert modulus.bit_length() == 3635
    packed = set(plan["packed_reference_clips"])
    batches = []
    cal = None
    totals = [0] * 4
    stopped = "finished"
    scanned = 0
    for i in range(lo, hi, 8):
        # The reserved primary range uses one guarded process. An early
        # worst-batch projection is diagnostic and cannot restart its clock.
        next_budget_us = max(PACKED_RESERVE_US, max(batches, default=0))
        if ceil(elapsed(a) * 10**6) + next_budget_us >= (HARD - 30) * 10**6:
            stopped = "deadline_admission"
            break
        start = monotonic_ns()
        inds = list(range(i, min(i + 8, hi)))
        recs, phase = u["compare"](a, d, h, helper, k, g, row, model, modulus,
                                   inds, digest, [31], packed)
        assert [r["clip"] for r in recs] == inds
        for receipt in recs:
            path = folder / d["tag_name"]("whole", [1, 1], receipt["clip"])
            seal(d, path, dict(receipt=receipt, sha256=sha(d["canonical"](receipt))))
        scanned += len(inds)
        batches.append((monotonic_ns() - start + 999) // 1000)
        totals = [left + right for left, right in zip(totals, phase, strict=True)]
        if len(batches) == min(CALIBRATION_CLIPS, hi - lo) // 8:
            spent = ceil(elapsed(a) * 10**6)
            # The opening packed check is already included in spent.
            # Fit repeat cost to ordinary batches and reserve the closing check once.
            estimate = spent + ((hi - lo + 7) // 8 - len(batches)) * max(batches[1:]) + PACKED_RESERVE_US
            cal = dict(stage=a.stage, range=[lo, i + len(inds)], batch_us=batches[:],
                       packed_endpoint_reserve_us=PACKED_RESERVE_US,
                       elapsed_us=spent, projected_us=estimate, passes=estimate < TARGET * 10**6)
            seal(d, a.out / f"{a.stage}_calibration.json", cal)
            print("CALIBRATION", cal, flush=True)
        if len(batches) % 16 == 0 or i + len(inds) == hi:
            print("SEALED", a.stage, i + len(inds), scanned, round(elapsed(a), 3), flush=True)
    stat = dict(stage=a.stage, range=[lo, hi], new_clips=scanned, skipped_clips=0,
                elapsed_s=elapsed(a), max_batch_us=max(batches, default=0), phase_us=totals,
                rss_kib=[getrusage(j).ru_maxrss for j in (RUSAGE_SELF, RUSAGE_CHILDREN)],
                stop=stopped, calibration=cal)
    seal(d, a.out / f"{a.stage}_metrics.json", stat)
    print("WORKER", stat, flush=True)


def child(a, d, stage):
    args = [item for name in OPTIONS for item in ("--" + name, str(getattr(a, name.replace("-", "_"))))]
    with (a.out / f"{stage}.log").open("x") as log:
        proc = Popen([sys.executable, "-IB", __file__, "worker", *args, "--stage", stage,
                      "--clock-ns", str(a.clock_ns)], stdout=log, stderr=log, start_new_session=True)
        try:
            while proc.poll() is None and elapsed(a) < HARD - 2:
                sleep(.2)
        finally:
            if proc.poll() is None:
                os.killpg(proc.pid, signal.SIGTERM)
            try:
                proc.wait(timeout=.5)
            except TimeoutExpired:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
    info = dict(stage=stage, return_code=proc.returncode, elapsed_s=elapsed(a))
    seal(d, a.out / f"{stage}_wave.json", info)
    print("WAVE", info, flush=True)
    return info


def main():
    assert __debug__
    started = monotonic_ns()
    p = ArgumentParser(description=__doc__)
    p.add_argument("action", choices=("run", "worker"))
    for name in OPTIONS:
        p.add_argument("--" + name, required=True, type=Path)
    p.add_argument("--stage", choices=("main",))
    p.add_argument("--clock-ns", type=int)
    a = p.parse_args()
    cap = (112 if a.action == "worker" else 48) * 1024**2
    _, ceiling = getrlimit(RLIMIT_AS)
    setrlimit(RLIMIT_AS, (cap, cap if a.action == "worker" else ceiling))
    u, d, h, old, source, budget, saved = context(a)
    if a.action == "worker":
        assert a.stage and a.clock_ns
        worker(a, u, d, h, old, source, budget, saved)
        return
    assert a.stage is None
    if a.clock_ns is None:
        a.clock_ns = started
    assert a.clock_ns <= started and elapsed(a) < HARD - 30
    a.out.mkdir()
    seal(d, a.out / "run_start.json", dict(prior_sha256=CONT, prior_certificate_sha256=CERT,
                                         original_plan_sha256=PLAN, main=[FIRST, LAST],
                                         hard_seconds=HARD, forecast_seconds=TARGET, serial_workers=1,
                                         calibration_clips=CALIBRATION_CLIPS))
    seal(d, a.out / "main_plan.json", base_plan(old, (FIRST, LAST), "main"))
    child(a, d, "main")


if __name__ == "__main__":
    main()
