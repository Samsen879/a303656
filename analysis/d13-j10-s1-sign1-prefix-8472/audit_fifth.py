#!/usr/bin/env python3
"""Fold the fifth native receipt spool and verify the four pinned predecessors."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from math import ceil, gcd, prod
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace
from zipfile import ZipFile

runner = run_path(str(Path(__file__).with_name("fifth.py")))
CONT, CERT, FIRST, LAST, PLAN, WHOLE, HARD, TARGET = (
    runner[name] for name in ("CONT", "CERT", "FIRST", "LAST", "PLAN", "WHOLE", "HARD", "TARGET"))
base_plan, optional_decision = runner["base_plan"], runner["optional_decision"]

FOURTH_AUDITOR = "f115b21cd21c7361f6cf68d0a589cf75fa5a0cf83dd3c7b2addb4dcacf0b5a97"


def sha(raw):
    return sha256(raw).hexdigest()


def loaded(z, name, pin):
    raw = z.read(name)
    assert sha(raw) == pin
    exports = {"__name__": "pinned_auditor"}
    exec(compile(raw, name, "exec"), exports)
    return exports


def predecessor(a):
    assert sha(a.fourth.read_bytes()) == CONT
    with ZipFile(a.fourth) as z:
        sums = [line.split("  ", 1) for line in z.read("SHA256SUMS").decode().splitlines()]
        names = [name for _, name in sums]
        assert len(names) == len(set(names))
        assert sorted(z.namelist()) == sorted([*names, "SHA256SUMS"])
        assert all(sha(z.read(name)) == digest for digest, name in sums)
        w = loaded(z, "audit_fourth.py", FOURTH_AUDITOR)
        assert z.read("rank.json") == a.rank.read_bytes() and z.read("sampled_harness.zip") == a.sample.read_bytes()
        buf = StringIO()
        args = SimpleNamespace(rank=a.rank, sample=a.sample, first=a.first, second=a.second,
                               prior=a.third, spools=w["ZipView"](z, "evidence"), omit=None)
        with redirect_stdout(buf):
            w["audit"](args)
        cert = z.read("range_certificate.json")
        assert (sha(cert), buf.getvalue().encode()) == (CERT, cert)
    with ZipFile(a.third) as z:
        n, _, plan, stock = w["prove_prior"](args, z)
    c = n["decode"](cert, CERT)
    assert (c["key"], c["phase"], c["sealed_ranges"], c["verified_terminal"], c["whole_status"],
            c["whole_gcd"], c["whole_missing_ranges"]) == ([1, 1], 10, [[0, FIRST]], 1204471260,
                                                          "open", None, [[FIRST, WHOLE]])
    return n, c, plan, stock


def read_optional(n, path):
    return n["read"](path) if path.is_file() else None


def stage(a, n, row, stock, name, plan):
    lo, hi = plan["admitted_range"]
    root = a.spools / name
    files = {f.name for f in root.glob("whole-*.json")}
    count = len(files)
    if files:
        assert n["stock"](plan, n["read"](root / "stocks.json")) == stock
    psha = sha(n["canonical"](plan))
    rec, seen, product, per = n["collect"](row, plan, psha, (lo, hi), stock,
                                           lambda f: (root / f).read_bytes(), files, a.omit)
    assert seen == [i for i in range(lo, lo + count) if i != a.omit]
    skipped = 32 if name == "main" else 0
    start_clip = lo + skipped
    reserve = runner["PACKED_RESERVE_US"] if skipped else 0
    cal = read_optional(n, a.spools / f"{name}_calibration.json")
    if cal:
        exp = cal["elapsed_us"] + ((hi - start_clip - 32) // 8) * max(cal["batch_us"]) + reserve
        assert len(cal["batch_us"]) == 4 and min(cal["batch_us"]) > 0 and count >= skipped + 32
        assert (cal["stage"], cal["range"], cal["projected_us"], cal["passes"],
                cal["packed_endpoint_reserve_us"]) == (
            name, [start_clip, start_clip + 32], exp, exp < TARGET * 10**6, reserve)
    if count > skipped + 32:
        assert cal and cal["passes"]
    metrics = read_optional(n, a.spools / f"{name}_metrics.json")
    wave = read_optional(n, a.spools / f"{name}_wave.json")
    if metrics:
        assert (metrics["stage"], metrics["range"], metrics["new_clips"], metrics["skipped_clips"],
                metrics["calibration"]) == (name, [lo, hi], count - skipped, skipped, cal)
        assert 0 < metrics["elapsed_s"] < HARD and 0 < sum(metrics["rss_kib"]) / 1024 + 48 <= 272
        if metrics["stop"] == "finished":
            assert count == hi - lo
        else:
            assert count < hi - lo and metrics["stop"] in ("deadline_admission", "forecast_840_at_first_32")
        if cal:
            assert metrics["max_batch_us"] >= max(cal["batch_us"])
    if wave:
        assert wave["stage"] == name and 0 < wave["elapsed_s"] <= HARD
        if metrics:
            assert metrics["elapsed_s"] <= wave["elapsed_s"]
    rec.update(plan_sha256=psha, wave=wave, calibration=cal, metrics=metrics)
    return rec, seen, product, per, count


def audit(a):
    n, old, template, stock = predecessor(a)
    seed = a.spools.parent / "evidence_sample"
    startup = a.spools.parent / "evidence_startup_probe"
    cost = runner["calibration_cost"](dict(read_raw=n["decode"]), seed, startup)
    start = n["read"](a.spools / "run_start.json")
    assert start == dict(prior_sha256=CONT, prior_certificate_sha256=CERT, original_plan_sha256=PLAN,
                         main=[FIRST, LAST], hard_seconds=HARD, forecast_seconds=TARGET, serial_workers=1,
                         elapsed_seed_us=cost)
    plan = n["read"](a.spools / "main_plan.json")
    assert plan == base_plan(template, (FIRST, LAST), "main")
    row = template["whole_windows"][0]
    assert row["clips"] == WHOLE and row["key"] == [1, 1] and row["cover"] == old["cover"]
    assert row["cover"]["blocks"] == [31] and stock[31].bit_length() == 3635
    for seam in (FIRST, LAST):
        assert n["bounds"](row, seam - 1)[-1][1] + n["F"] * row["native"][1] == n["bounds"](row, seam)[-1][0]
    if a.omit is not None:
        assert FIRST <= a.omit < LAST and (a.spools / "main" / f"whole-1-1-{a.omit:05d}.json").is_file()
    sample = seed / "main"
    psha = sha(n["canonical"](plan))
    assert (seed / "main_plan.json").read_bytes() == n["canonical"](plan)
    assert n["stock"](plan, n["read"](sample / "stocks.json")) == stock
    names = {f.name for f in sample.glob("whole-*.json")}
    sr = n["collect"](row, plan, psha, (FIRST, FIRST + 32), stock,
                      lambda f: (sample / f).read_bytes(), names, None)
    assert sr[1] == list(range(FIRST, FIRST + 32)) and sr[0]["packed_reference_clips"] == [FIRST]
    expected = []
    for i in sr[1]:
        name = f"whole-1-1-{i:05d}.json"
        raw = (sample / name).read_bytes()
        assert raw == (a.spools / "main" / name).read_bytes()
        expected.append([i, sha(raw)])
    assert n["read"](a.spools / "main_seed.json") == expected
    r = stage(a, n, row, stock, "main", plan)
    stages = [r]
    decision = read_optional(n, a.spools / "extra_decision.json")
    path = a.spools / "extra_plan.json"
    if decision is not None:
        main = r[0]
        assert r[4] == LAST - FIRST and main["wave"]["return_code"] == 0 and main["metrics"]["stop"] == "finished"
        spent = decision["elapsed_us"]
        assert ceil(main["wave"]["elapsed_s"] * 10**6) <= spent < HARD * 10**6
        assert decision == optional_decision(spent, main["metrics"]["max_batch_us"])
        assert path.is_file() == (decision["admitted_batches"] >= 4)
    else:
        assert not path.is_file()
    if path.is_file():
        hi = min(WHOLE - (WHOLE - LAST) % 8, LAST + 8 * decision["admitted_batches"])
        extra = n["read"](path)
        assert extra == base_plan(template, (LAST, hi), "extra")
        e = stage(a, n, row, stock, "extra", extra)
        if e[0]["wave"]:
            assert e[0]["wave"]["elapsed_s"] > r[0]["wave"]["elapsed_s"]
        stages.append(e)
    else:
        assert not list((a.spools / "extra").glob("whole-*.json"))
    included = list(range(FIRST)) + [i for x in stages for i in x[1]]
    assert included == sorted(set(included)) and len(included) <= WHOLE
    missing = sorted(set(range(WHOLE)) - set(included))
    product = int(old["covered_product"], 16) * prod(x[2] for x in stages) % stock[31]
    counts = Counter()
    per = defaultdict(lambda: 1)
    for tag, count, value in old["per_mask_products"]:
        counts[tag] = count
        per[tag] = int(value, 16)
    for x in stages:
        for tag, count, _ in x[0]["per_mask_products"]:
            counts[tag] += count
            per[tag] = per[tag] * x[3][tag] % stock[31]
    assert product == prod(per.values()) % stock[31]
    terminal = sum(counts.values())
    assert terminal == old["verified_terminal"] + sum(x[0]["terminal"] for x in stages)
    common = format(gcd(product, stock[31]), "x")
    out = dict(key=[1, 1], phase=10, prior_sha256=CONT, prior_certificate_sha256=CERT,
               original_plan_sha256=PLAN, cover=row["cover"], whole_clips=WHOLE,
               whole_status="open" if missing else "complete", whole_gcd=None if missing else common,
               sealed_ranges=n["intervals"](included), whole_missing_ranges=n["intervals"](missing),
               verified_clips=len(included), verified_terminal=terminal,
               covered_product=format(product, "x"), covered_product_gcd=common,
               per_mask_products=[[tag, counts[tag], format(per[tag], "x")] for tag in sorted(per)],
               sampled_range=sr[0], elapsed_seed_us=cost,
               main_range=r[0], extra_decision=decision, extra_range=stages[1][0] if len(stages) == 2 else None,
               omitted_control_clip=a.omit)
    print(n["canonical"](out).decode(), end="")


if __name__ == "__main__":
    assert __debug__
    p = ArgumentParser(description=__doc__)
    for name in ("rank", "sample", "first", "second", "third", "fourth", "spools"):
        p.add_argument("--" + name, required=True, type=Path)
    p.add_argument("--omit", type=int)
    audit(p.parse_args())
