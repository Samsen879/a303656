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

CONT = "5883a2c46dfbfa7135faca144b421cd748d2461e7d72ab71a0a7451a9a376c10"
CERT = "9f0c84867679896556a609172c7cb78f07998d6cc47e7b9b2948cf0d4a60fa4d"
WORKER = "82b4a1b578c7cb02db74aa20909802871de5565b3bc2b2ec1a3f0fff5cb3fd2b"
PLAN = "ef5ea1cff8f1b908919aeac1d19a2e3d8c77b6686f303b38f3d3c7664c1ba0b8"
FIRST, LAST, WHOLE = 6888, 8328, 16001
NS, HARD, TARGET = 10**9, 900, 840
PACKED_RESERVE_US = 8_000_000
OPTIONS = ("sample-spool", "startup-spool", "continuation", "old-worker", "prior", "extract", "sample", "mount", "archive",
           "budget", "driver", "previous", "prior-sign1", "prior-sign17", "predecessor",
           "out", "antecedent", "native-source", "legacy", "legacy-source", "packed",
           "packed-source", "eight", "band-source", "six", "six-source", "six-scan", "six-scan-source")


def sha(data):
    return sha256(data).hexdigest()


def base_plan(old, span, stage):
    lo, hi = span
    assert (lo, hi) == (FIRST, LAST) if stage == "main" else (
        lo == LAST and 32 <= hi - lo <= 384 and (hi - lo) % 8 == 0)
    return dict(old, kind=f"fifth serial {stage}", parent_plan_sha256=PLAN,
                prior_sha256=CONT, prior_certificate_sha256=CERT,
                admitted_range=[lo, hi], clip_ranges=[[lo, hi]],
                packed_reference_clips=[lo, hi - 1])


def optional_decision(elapsed_us, max_batch_us):
    assert max_batch_us > 0
    reserve_us = 60_000_000
    batches = min(48, max(0, (TARGET * 10**6 - elapsed_us - reserve_us) // max_batch_us))
    return dict(elapsed_us=elapsed_us, max_batch_us=max_batch_us, reserve_us=reserve_us,
                admitted_batches=batches)


def elapsed(a):
    return (monotonic_ns() - a.clock_ns) / NS


def seal(d, path, value):
    d["immutable"](path, d["canonical"](value))


def context(a):
    assert sha(a.continuation.read_bytes()) == CONT
    with ZipFile(a.continuation) as z:
        raw, worker = z.read("range_certificate.json"), z.read("fourth.py")
    assert sha(raw) == CERT and sha(worker) == WORKER
    assert worker == a.old_worker.read_bytes()
    w = runpy.run_path(str(a.old_worker))
    u, d, h, template, source, budget, saved = w["context"](a)
    prior = d["read_raw"](raw)
    assert (prior["key"], prior["sealed_ranges"], prior["verified_terminal"], prior["whole_gcd"],
            prior["whole_missing_ranges"]) == ([1, 1], [[0, FIRST]], 1204471260, None, [[FIRST, WHOLE]])
    return u, d, h, template, source, budget, saved


def worker(a, u, d, h, old, source, budget, saved):
    folder = a.out / a.stage
    plan = d["read_raw"]((a.out / f"{a.stage}_plan.json").read_bytes())
    lo, hi = plan["admitted_range"]
    assert plan == base_plan(old, (lo, hi), a.stage)
    digest = sha(d["canonical"](plan))
    row = plan["whole_windows"][0]
    assert row["key"] == [1, 1] and row["clips"] == WHOLE
    folder.mkdir()
    d["native"].__globals__["AS_CAP"] = 112 * 1024**2
    helper, k, g, products, blocks = d["native"](a, plan, source, budget)
    assert blocks == saved["stock"]
    stock = d["validate_stocks"](blocks, plan)
    seal(d, folder / "stocks.json", blocks)
    actual = next(x for x in g["windows"] if (x["s"], x["phase"]) == (1, 1))
    model = d["row_model"](g, k, actual, row, products)
    modulus = products[(31,)]
    assert modulus.bit_length() == 3635
    packed = set(plan["packed_reference_clips"])
    skipped = 0
    if a.stage == "main":
        assert (a.sample_spool / "main_plan.json").read_bytes() == d["canonical"](plan)
        sample = a.sample_spool / "main"
        assert d["read_raw"]((sample / "stocks.json").read_bytes()) == blocks
        indices = range(lo, lo + 32)
        hashes = []
        for i in indices:
            name = d["tag_name"]("whole", [1, 1], i)
            old_file = sample / name
            receipt = d["verify_record"](old_file, digest, row, i, "whole", stock)[0]
            direct = dict(stream_sha256=receipt["stream_hashes"][0],
                          atom_sha256=receipt["atom_hashes"][0], prime_words=receipt["visits"][3],
                          terminal=receipt["terminal"])
            assert receipt["packed_reference"] == (direct if i in packed else None)
            raw = old_file.read_bytes()
            d["immutable"](folder / name, raw)
            hashes.append([i, sha(raw)])
        assert len(list(sample.glob("whole-*.json"))) == len(hashes) == 32
        seal(d, a.out / "main_seed.json", hashes)
        skipped = len(hashes)
    batches = []
    cal = None
    totals = [0] * 4
    stopped = "finished"
    start_clip = lo + skipped
    for i in range(start_clip, hi, 8):
        if elapsed(a) >= HARD - 30:
            stopped = "deadline_admission"
            break
        start = monotonic_ns()
        inds = list(range(i, i + 8))
        recs, phase = u["compare"](a, d, h, helper, k, g, row, model, modulus,
                                   inds, digest, [31], packed)
        assert [r["clip"] for r in recs] == inds
        for receipt in recs:
            path = folder / d["tag_name"]("whole", [1, 1], receipt["clip"])
            seal(d, path, dict(receipt=receipt, sha256=sha(d["canonical"](receipt))))
        batches.append((monotonic_ns() - start + 999) // 1000)
        totals = [left + right for left, right in zip(totals, phase, strict=True)]
        if len(batches) == 4:
            spent = ceil(elapsed(a) * 10**6)
            reserve = PACKED_RESERVE_US if skipped else 0
            estimate = spent + ((hi - start_clip - 32) // 8) * max(batches) + reserve
            cal = dict(stage=a.stage, range=[start_clip, start_clip + 32], batch_us=batches[:],
                       packed_endpoint_reserve_us=reserve,
                       elapsed_us=spent, projected_us=estimate, passes=estimate < TARGET * 10**6)
            seal(d, a.out / f"{a.stage}_calibration.json", cal)
            print("CALIBRATION", cal, flush=True)
            if not cal["passes"]:
                stopped = "forecast_840_at_first_32"
                break
        if len(batches) % 16 == 0 or i + 8 == hi:
            print("SEALED", a.stage, i + 8, len(batches) * 8, round(elapsed(a), 3), flush=True)
    stat = dict(stage=a.stage, range=[lo, hi], new_clips=8 * len(batches), skipped_clips=skipped,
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


def calibration_cost(d, sample, startup):
    probe = d["read_raw"]((startup / "main_wave.json").read_bytes())
    assert probe["return_code"] == 1 and 0 < probe["elapsed_s"] < 1
    assert not list(startup.glob("**/whole-*.json"))
    cal = d["read_raw"]((sample / "main_calibration.json").read_bytes())
    m = d["read_raw"]((sample / "main_metrics.json").read_bytes())
    w = d["read_raw"]((sample / "main_wave.json").read_bytes())
    assert (cal["stage"], cal["range"], cal["passes"]) == ("main", [FIRST, FIRST + 32], False)
    assert cal["projected_us"] == cal["elapsed_us"] + ((LAST - FIRST - 32) // 8) * max(cal["batch_us"])
    assert cal["projected_us"] >= TARGET * 10**6
    assert (m["new_clips"], m["skipped_clips"], m["stop"], m["calibration"]) == (
        32, 0, "forecast_840_at_first_32", cal)
    assert w["return_code"] == 0 and m["elapsed_s"] <= w["elapsed_s"] < 60
    return ceil((probe["elapsed_s"] + w["elapsed_s"]) * 10**6)


def main():
    assert __debug__
    started = monotonic_ns()
    p = ArgumentParser(description=__doc__)
    p.add_argument("action", choices=("run", "worker"))
    for name in OPTIONS:
        p.add_argument("--" + name, required=True, type=Path)
    p.add_argument("--stage", choices=("main", "extra"))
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
    assert a.stage is None and a.clock_ns is None
    spent = calibration_cost(d, a.sample_spool, a.startup_spool)
    a.clock_ns = started - spent * 1000
    a.out.mkdir()
    seal(d, a.out / "run_start.json", dict(prior_sha256=CONT, prior_certificate_sha256=CERT,
                                         original_plan_sha256=PLAN, main=[FIRST, LAST],
                                         hard_seconds=HARD, forecast_seconds=TARGET, serial_workers=1,
                                         elapsed_seed_us=spent))
    seal(d, a.out / "main_plan.json", base_plan(old, (FIRST, LAST), "main"))
    info = child(a, d, "main")
    f = a.out / "main_metrics.json"
    if info["return_code"] != 0 or not f.is_file():
        return
    m = d["read_raw"](f.read_bytes())
    if (m["new_clips"], m["skipped_clips"]) != (LAST - FIRST - 32, 32):
        return
    decision = optional_decision(ceil(elapsed(a) * 10**6), m["max_batch_us"])
    seal(d, a.out / "extra_decision.json", decision)
    print("OPTIONAL_DECISION", decision, flush=True)
    if decision["admitted_batches"] >= 4:
        hi = min(WHOLE - (WHOLE - LAST) % 8, LAST + 8 * decision["admitted_batches"])
        seal(d, a.out / "extra_plan.json", base_plan(old, (LAST, hi), "extra"))
        child(a, d, "extra")


if __name__ == "__main__":
    main()
