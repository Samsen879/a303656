#!/usr/bin/env python3
"""Fold the seventh native receipt spool and verify the six pinned predecessors."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
from math import ceil, gcd, prod
from pathlib import Path, PurePosixPath
from runpy import run_path
from types import SimpleNamespace
from zipfile import ZipFile

runner = run_path(str(Path(__file__).with_name("seventh.py")))
CONT, CERT, FIRST, LAST, PLAN, WHOLE, HARD, TARGET = (
    runner[name] for name in ("CONT", "CERT", "FIRST", "LAST", "PLAN", "WHOLE", "HARD", "TARGET"))
base_plan, optional_decision = runner["base_plan"], runner["optional_decision"]

SIXTH_AUDITOR = "a5f8f8fa818fa70061d3f82b980e4f13e61b3acb6395c9c5e8f3dfd497d547ab"
SIXTH_RUNNER = "fbce784b090767c9d84d926b850c7915997ab12d8947d6f4c572daa3a6ceb428"


def sha(raw):
    return sha256(raw).hexdigest()


class ZipView:
    """Read-only paths for replaying an exact archived predecessor."""
    def __init__(self, z, path=PurePosixPath(".")):
        self.z, self.path = z, PurePosixPath(path)

    def __truediv__(self, name):
        return ZipView(self.z, self.path / name)

    @property
    def parent(self):
        return ZipView(self.z, self.path.parent)

    @property
    def name(self):
        return self.path.name

    def read_bytes(self):
        return self.z.read(self.path.as_posix())

    def is_file(self):
        return self.path.as_posix() in self.z.namelist()

    def glob(self, pattern):
        for name in self.z.namelist():
            path = PurePosixPath(name)
            if not path.is_relative_to(self.path):
                continue
            rel = path.relative_to(self.path)
            if "**/" in pattern:
                match = rel.match(pattern) or (len(rel.parts) == 1 and rel.match(pattern.removeprefix("**/")))
            else:
                match = len(rel.parts) == 1 and rel.match(pattern)
            if match:
                yield ZipView(self.z, path)


def predecessor(a):
    assert sha(a.sixth.read_bytes()) == CONT
    with ZipFile(a.sixth) as z:
        sums = [line.split("  ", 1) for line in z.read("SHA256SUMS").decode().splitlines()]
        names = [name for _, name in sums]
        assert len(names) == len(set(names))
        assert sorted(z.namelist()) == sorted([*names, "SHA256SUMS"])
        assert all(sha(z.read(name)) == digest for digest, name in sums)
        here = Path(__file__).resolve()
        prev_runner = z.read("sixth.py")
        prev_auditor = z.read("audit_sixth.py")
        assert sha(prev_auditor) == SIXTH_AUDITOR and sha(prev_runner) == SIXTH_RUNNER
        assert here.with_name("sixth.py").read_bytes() == prev_runner
        assert here.with_name("fifth.py").read_bytes() == z.read("fifth.py")
        w = {"__name__": "pinned_auditor", "__file__": str(here.with_name("audit_sixth.py"))}
        exec(compile(prev_auditor, "pinned audit_sixth.py", "exec"), w)
        assert z.read("rank.json") == a.rank.read_bytes() and z.read("sampled_harness.zip") == a.sample.read_bytes()
        buf = StringIO()
        args = SimpleNamespace(rank=a.rank, sample=a.sample, first=a.first, second=a.second,
                               third=a.third, fourth=a.fourth, fifth=a.fifth, spools=ZipView(z) / "evidence", omit=None)
        proof_inputs = []
        prove = w["predecessor"]

        def capture(passed):
            assert passed is args and not proof_inputs
            result = prove(passed)
            proof_inputs.append(result)
            return result

        w["predecessor"] = capture
        with redirect_stdout(buf):
            w["audit"](args)
        cert = z.read("range_certificate.json")
        assert (sha(cert), buf.getvalue().encode()) == (CERT, cert)
        ((n, _, plan, stock),) = proof_inputs
    c = n["decode"](cert, CERT)
    assert (c["key"], c["phase"], c["sealed_ranges"], c["verified_terminal"], c["whole_status"],
            c["whole_gcd"], c["whole_missing_ranges"]) == ([1, 1], 10, [[0, FIRST]], 1764035627,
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
    skipped = runner["CALIBRATION_CLIPS"] if name == "main" else 0
    start = lo + skipped
    calibrate = min(runner["CALIBRATION_CLIPS"], hi - start)
    reserve = runner["PACKED_RESERVE_US"]
    cal = read_optional(n, a.spools / f"{name}_calibration.json")
    if cal:
        batches = cal["batch_us"]
        assert len(batches) == calibrate // 8 and min(batches) > 0 and count >= skipped + calibrate
        repeat = max(batches if skipped else batches[1:])
        exp = cal["elapsed_us"] + ((hi - start - calibrate) // 8) * repeat + reserve
        affordable = max(0, (TARGET * 10**6 - 1 - cal["elapsed_us"] - reserve) // repeat)
        end = min(hi, start + calibrate + 8 * affordable)
        assert (cal["stage"], cal["range"], cal["projected_us"], cal["passes"],
                cal["packed_endpoint_reserve_us"], cal["admit_through"]) == (
            name, [start, start + calibrate], exp, exp < TARGET * 10**6, reserve, end)
        assert lo + count <= end
    if count > skipped + calibrate:
        assert cal
    metrics = read_optional(n, a.spools / f"{name}_metrics.json")
    wave = read_optional(n, a.spools / f"{name}_wave.json")
    if metrics:
        assert (metrics["stage"], metrics["range"], metrics["new_clips"], metrics["skipped_clips"],
                metrics["calibration"]) == (name, [lo, hi], count - skipped, skipped, cal)
        assert 0 < metrics["elapsed_s"] < HARD and 0 < sum(metrics["rss_kib"]) / 1024 + 48 <= 272
        if metrics["stop"] == "finished":
            assert count == hi - lo
        else:
            assert count < hi - lo and metrics["stop"] in ("deadline_admission", "measured_budget_prefix")
            if metrics["stop"] == "measured_budget_prefix":
                assert cal and lo + count == cal["admit_through"]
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
    probe = a.spools.parent / "evidence_probe"
    probe_count = runner["CALIBRATION_CLIPS"]
    probe_spent = runner["probe_elapsed_us"](n["decode"], probe)
    start = n["read"](a.spools / "run_start.json")
    gap = start["recovery_gap_us"]
    assert type(gap) is int and 0 <= gap < HARD * 10**6 - probe_spent
    assert start == dict(prior_sha256=CONT, prior_certificate_sha256=CERT, original_plan_sha256=PLAN,
                         main=[FIRST, LAST], hard_seconds=HARD, forecast_seconds=TARGET, serial_workers=1,
                         calibration_clips=probe_count, probe_elapsed_us=probe_spent, recovery_gap_us=gap)
    plan = n["read"](a.spools / "main_plan.json")
    assert plan == base_plan(template, (FIRST, LAST), "main")
    row = template["whole_windows"][0]
    assert row["clips"] == WHOLE and row["key"] == [1, 1] and row["cover"] == old["cover"]
    assert row["cover"]["blocks"] == [31] and stock[31].bit_length() == 3635
    for seam in (FIRST, LAST):
        assert n["bounds"](row, seam - 1)[-1][1] + n["F"] * row["native"][1] == n["bounds"](row, seam)[-1][0]
    if a.omit is not None:
        assert FIRST <= a.omit < LAST and (a.spools / "main" / f"whole-1-1-{a.omit:05d}.json").is_file()
    sample = probe / "main"
    psha = sha(n["canonical"](plan))
    assert (probe / "main_plan.json").read_bytes() == n["canonical"](plan)
    assert n["stock"](plan, n["read"](sample / "stocks.json")) == stock
    names = {f.name for f in sample.glob("whole-*.json")}
    sr = n["collect"](row, plan, psha, (FIRST, FIRST + probe_count), stock,
                      lambda f: (sample / f).read_bytes(), names, None)
    assert sr[1] == list(range(FIRST, FIRST + probe_count)) and sr[0]["packed_reference_clips"] == [FIRST]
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
        probe_max = n["read"](probe / "main_metrics.json")["max_batch_us"]
        assert decision == optional_decision(spent, max(probe_max, main["metrics"]["max_batch_us"]))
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
               sampled_range=sr[0], probe_elapsed_us=probe_spent, recovery_gap_us=gap,
               probe_calibration=n["read"](probe / "main_calibration.json"),
               main_range=r[0], extra_decision=decision, extra_range=stages[1][0] if len(stages) == 2 else None,
               omitted_control_clip=a.omit)
    print(n["canonical"](out).decode(), end="")


if __name__ == "__main__":
    assert __debug__
    p = ArgumentParser(description=__doc__)
    for name in ("rank", "sample", "first", "second", "third", "fourth", "fifth", "sixth", "spools"):
        p.add_argument("--" + name, required=True, type=Path)
    p.add_argument("--omit", type=int)
    p.add_argument("--predecessor-only", action="store_true")
    a = p.parse_args()
    if a.predecessor_only:
        n, old, _, _ = predecessor(a)
        print(n["canonical"](old).decode(), end="")
    else:
        audit(a)
