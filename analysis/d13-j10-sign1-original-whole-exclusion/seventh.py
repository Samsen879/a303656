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

CONT = "aa6e1e36006dd4f6077a83d7574f83a6bd09ee75802c33436965c2af4adea852"
CERT = "26bab8ca619e4d75d6efc3c361976aea6c2643c2743b1dcf05e4bc5b5237c225"
FOURTH_RAW = "5883a2c46dfbfa7135faca144b421cd748d2461e7d72ab71a0a7451a9a376c10"
WORKER = "82b4a1b578c7cb02db74aa20909802871de5565b3bc2b2ec1a3f0fff5cb3fd2b"
PLAN = "ef5ea1cff8f1b908919aeac1d19a2e3d8c77b6686f303b38f3d3c7664c1ba0b8"
FIRST, LAST, WHOLE = 10088, 11528, 16001
NS, HARD, TARGET = 10**9, 900, 840
PACKED_RESERVE_US = 8_000_000
CALIBRATION_CLIPS = 40
OPTIONS = ("probe-spool", "fourth", "continuation", "old-worker", "prior", "extract", "sample", "mount", "archive",
           "budget", "driver", "previous", "prior-sign1", "prior-sign17", "predecessor",
           "out", "antecedent", "native-source", "legacy", "legacy-source", "packed",
           "packed-source", "eight", "band-source", "six", "six-source", "six-scan", "six-scan-source")


def sha(data):
    return sha256(data).hexdigest()


def base_plan(old, span, stage):
    lo, hi = span
    assert (lo, hi) == (FIRST, LAST) if stage == "main" else (
        lo == LAST and 32 <= hi - lo <= 384 and (hi - lo) % 8 == 0)
    return dict(old, kind=f"seventh serial {stage}", parent_plan_sha256=PLAN,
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
        raw = z.read("range_certificate.json")
    assert sha(raw) == CERT and sha(a.fourth.read_bytes()) == FOURTH_RAW
    with ZipFile(a.fourth) as z:
        worker = z.read("fourth.py")
    assert sha(worker) == WORKER and worker == a.old_worker.read_bytes()
    w = runpy.run_path(str(a.old_worker))
    u, d, h, template, source, budget, saved = w["context"](a)
    prior = d["read_raw"](raw)
    assert (prior["key"], prior["sealed_ranges"], prior["verified_terminal"], prior["whole_gcd"],
            prior["whole_missing_ranges"]) == ([1, 1], [[0, FIRST]], 1764035627, None, [[FIRST, WHOLE]])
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
    skipped = CALIBRATION_CLIPS if a.stage == "main" else 0
    if skipped:
        probe = a.probe_spool
        assert (probe / "main_plan.json").read_bytes() == d["canonical"](plan)
        sample = probe / "main"
        assert d["read_raw"]((sample / "stocks.json").read_bytes()) == blocks
        kept = []
        for i in range(lo, lo + skipped):
            name = d["tag_name"]("whole", [1, 1], i)
            old_file = sample / name
            receipt = d["verify_record"](old_file, digest, row, i, "whole", stock)[0]
            direct = dict(stream_sha256=receipt["stream_hashes"][0],
                          atom_sha256=receipt["atom_hashes"][0], prime_words=receipt["visits"][3],
                          terminal=receipt["terminal"])
            assert receipt["packed_reference"] == (direct if i in packed else None)
            raw = old_file.read_bytes()
            d["immutable"](folder / name, raw)
            kept.append([i, sha(raw)])
        assert len(list(sample.glob("whole-*.json"))) == len(kept) == skipped
        seal(d, a.out / "main_seed.json", kept)
    phase_start = lo + skipped
    admit_through = hi
    batches = []
    cal = None
    totals = [0] * 4
    stopped = "finished"
    for i in range(phase_start, hi, 8):
        if i >= admit_through:
            stopped = "measured_budget_prefix"
            break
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
        if len(batches) == min(CALIBRATION_CLIPS, hi - phase_start) // 8:
            spent = ceil(elapsed(a) * 10**6)
            # Resumed main batches are ordinary. Extra still samples its initial packed batch.
            ordinary = batches if skipped else batches[1:]
            repeat_us = max(ordinary)
            estimate = spent + ((hi - i - 8) // 8) * repeat_us + PACKED_RESERVE_US
            affordable = max(0, (TARGET * 10**6 - 1 - spent - PACKED_RESERVE_US) // repeat_us)
            admit_through = min(hi, i + 8 + affordable * 8)
            cal = dict(stage=a.stage, range=[phase_start, i + 8], batch_us=batches[:],
                       packed_endpoint_reserve_us=PACKED_RESERVE_US, admit_through=admit_through,
                       elapsed_us=spent, projected_us=estimate, passes=estimate < TARGET * 10**6)
            seal(d, a.out / f"{a.stage}_calibration.json", cal)
            print("CALIBRATION", cal, flush=True)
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


def probe_elapsed_us(read, probe):
    p = read((probe / "main_wave.json").read_bytes())
    cal = read((probe / "main_calibration.json").read_bytes())
    m = read((probe / "main_metrics.json").read_bytes())
    assert p["return_code"] == 0 and 0 < m["elapsed_s"] <= p["elapsed_s"] < 120
    count = CALIBRATION_CLIPS
    assert (m["range"], m["new_clips"], m["skipped_clips"], m["stop"], m["calibration"]) == (
        [FIRST, LAST], count, 0, "forecast_840_at_calibration", cal)
    assert (cal["stage"], cal["range"], cal["passes"]) == ("main", [FIRST, FIRST + count], False)
    expect = cal["elapsed_us"] + ((LAST - FIRST - count) // 8) * max(cal["batch_us"][1:]) + PACKED_RESERVE_US
    assert expect == cal["projected_us"] and expect >= TARGET * 10**6
    return ceil(p["elapsed_s"] * 10**6)


def main():
    assert __debug__
    started = monotonic_ns()
    p = ArgumentParser(description=__doc__)
    p.add_argument("action", choices=("run", "worker"))
    for name in OPTIONS:
        p.add_argument("--" + name, required=True, type=Path)
    p.add_argument("--stage", choices=("main", "extra"))
    p.add_argument("--clock-ns", type=int)
    p.add_argument("--recovery-gap-us", type=int)
    a = p.parse_args()
    cap = (112 if a.action == "worker" else 48) * 1024**2
    _, ceiling = getrlimit(RLIMIT_AS)
    setrlimit(RLIMIT_AS, (cap, cap if a.action == "worker" else ceiling))
    u, d, h, old, source, budget, saved = context(a)
    if a.action == "worker":
        assert a.stage and a.clock_ns
        worker(a, u, d, h, old, source, budget, saved)
        return
    assert a.stage is None and a.recovery_gap_us is not None and a.recovery_gap_us >= 0
    probe = probe_elapsed_us(d["read_raw"], a.probe_spool)
    a.clock_ns = (a.clock_ns if a.clock_ns is not None else started) - 1000 * (probe + a.recovery_gap_us)
    assert a.clock_ns <= started and elapsed(a) < HARD - 30
    a.out.mkdir()
    seal(d, a.out / "run_start.json", dict(prior_sha256=CONT, prior_certificate_sha256=CERT,
                                         original_plan_sha256=PLAN, main=[FIRST, LAST],
                                         hard_seconds=HARD, forecast_seconds=TARGET, serial_workers=1,
                                         calibration_clips=CALIBRATION_CLIPS,
                                         probe_elapsed_us=probe, recovery_gap_us=a.recovery_gap_us))
    seal(d, a.out / "main_plan.json", base_plan(old, (FIRST, LAST), "main"))
    info = child(a, d, "main")
    f = a.out / "main_metrics.json"
    if info["return_code"] != 0 or not f.is_file():
        return
    m = d["read_raw"](f.read_bytes())
    if (m["new_clips"], m["skipped_clips"]) != (LAST - FIRST - CALIBRATION_CLIPS, CALIBRATION_CLIPS):
        return
    probe_max = d["read_raw"]((a.probe_spool / "main_metrics.json").read_bytes())["max_batch_us"]
    decision = optional_decision(ceil(elapsed(a) * 10**6), max(m["max_batch_us"], probe_max))
    seal(d, a.out / "extra_decision.json", decision)
    print("OPTIONAL_DECISION", decision, flush=True)
    if decision["admitted_batches"] >= 4:
        hi = min(WHOLE - (WHOLE - LAST) % 8, LAST + 8 * decision["admitted_batches"])
        seal(d, a.out / "extra_plan.json", base_plan(old, (LAST, hi), "extra"))
        child(a, d, "extra")


if __name__ == "__main__":
    main()
