#!/usr/bin/env python3
"""Fold the final native receipt spool and verify the nine pinned predecessors."""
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

runner = run_path(str(Path(__file__).with_name("tenth.py")))
CONT, CERT, FIRST, LAST, PLAN, WHOLE, HARD, TARGET = (
    runner[name] for name in ("CONT", "CERT", "FIRST", "LAST", "PLAN", "WHOLE", "HARD", "TARGET"))
base_plan = runner["base_plan"]
flat = run_path(str(Path(__file__).with_name("flat_tenth.py")))

NINTH_AUDITOR = "0823e7a49c3017e9a1befdc29418716fb1b6d9958e8abfe89cc89d9ebd86239a"
NINTH_RUNNER = "832bca2637a0be1eaf66a073cf5a77770004ee89dcbe27f2c4a7ef6ea61341ab"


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
    assert sha(a.ninth.read_bytes()) == CONT
    with ZipFile(a.ninth) as z:
        sums = [line.split("  ", 1) for line in z.read("SHA256SUMS").decode().splitlines()]
        names = [name for _, name in sums]
        assert len(names) == len(set(names))
        assert sorted(z.namelist()) == sorted([*names, "SHA256SUMS"])
        assert all(sha(z.read(name)) == digest for digest, name in sums)
        here = Path(__file__).resolve()
        prev_runner = z.read("ninth.py")
        prev_auditor = z.read("audit_ninth.py")
        assert sha(prev_auditor) == NINTH_AUDITOR and sha(prev_runner) == NINTH_RUNNER
        assert here.with_name("ninth.py").read_bytes() == prev_runner
        assert here.with_name("eighth.py").read_bytes() == z.read("eighth.py")
        assert here.with_name("seventh.py").read_bytes() == z.read("seventh.py")
        assert here.with_name("sixth.py").read_bytes() == z.read("sixth.py")
        assert here.with_name("fifth.py").read_bytes() == z.read("fifth.py")
        w = {"__name__": "pinned_auditor", "__file__": str(here.with_name("audit_ninth.py"))}
        exec(compile(prev_auditor, "pinned audit_ninth.py", "exec"), w)
        assert z.read("rank.json") == a.rank.read_bytes() and z.read("sampled_harness.zip") == a.sample.read_bytes()
        buf = StringIO()
        args = SimpleNamespace(rank=a.rank, sample=a.sample, first=a.first, second=a.second,
                               third=a.third, fourth=a.fourth, fifth=a.fifth, sixth=a.sixth, seventh=a.seventh, eighth=a.eighth, spools=ZipView(z) / "evidence", omit=None)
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
            c["whole_gcd"], c["whole_missing_ranges"]) == ([1, 1], 10, [[0, FIRST]], 2562818605,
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
    calibrate = min(runner["CALIBRATION_CLIPS"], hi - lo)
    reserve = runner["PACKED_RESERVE_US"]
    cal = read_optional(n, a.spools / f"{name}_calibration.json")
    if cal:
        batches = cal["batch_us"]
        assert len(batches) == calibrate // 8 and min(batches) > 0 and count >= calibrate
        exp = cal["elapsed_us"] + ((hi - lo - calibrate + 7) // 8) * max(batches[1:]) + reserve
        assert (cal["stage"], cal["range"], cal["projected_us"], cal["passes"],
                cal["packed_endpoint_reserve_us"]) == (
            name, [lo, lo + calibrate], exp, exp < TARGET * 10**6, reserve)
    if count > calibrate:
        assert cal and (name == "main" or cal["passes"])
    metrics = read_optional(n, a.spools / f"{name}_metrics.json")
    wave = read_optional(n, a.spools / f"{name}_wave.json")
    if metrics:
        assert (metrics["stage"], metrics["range"], metrics["new_clips"], metrics["skipped_clips"],
                metrics["calibration"]) == (name, [lo, hi], count, 0, cal)
        assert 0 < metrics["elapsed_s"] < HARD and 0 < sum(metrics["rss_kib"]) / 1024 + 48 <= 272
        if metrics["stop"] == "finished":
            assert count == hi - lo
        else:
            assert count < hi - lo and metrics["stop"] in ("deadline_admission", "forecast_840_at_calibration")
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
    start = n["read"](a.spools / "run_start.json")
    assert start == dict(prior_sha256=CONT, prior_certificate_sha256=CERT, original_plan_sha256=PLAN,
                         main=[FIRST, LAST], hard_seconds=HARD, forecast_seconds=TARGET, serial_workers=1,
                         calibration_clips=runner["CALIBRATION_CLIPS"])
    plan = n["read"](a.spools / "main_plan.json")
    assert plan == base_plan(template, (FIRST, LAST), "main")
    row = template["whole_windows"][0]
    assert row["clips"] == WHOLE and row["key"] == [1, 1] and row["cover"] == old["cover"]
    assert row["cover"]["blocks"] == [31] and stock[31].bit_length() == 3635
    endpoints = runner["endpoint_preflight"](row, n["bounds"])
    assert endpoints == n["read"](a.spools / "endpoint_preflight.json")
    if a.omit is not None:
        assert FIRST <= a.omit < LAST and (a.spools / "main" / f"whole-1-1-{a.omit:05d}.json").is_file()
    r = stage(a, n, row, stock, "main", plan)
    assert not list((a.spools / "extra").glob("whole-*.json"))
    included = list(range(FIRST)) + r[1]
    assert included == sorted(set(included)) and len(included) <= WHOLE
    missing = sorted(set(range(WHOLE)) - set(included))
    product = int(old["covered_product"], 16) * r[2] % stock[31]
    counts = Counter()
    per = defaultdict(lambda: 1)
    for tag, count, value in old["per_mask_products"]:
        counts[tag] = count
        per[tag] = int(value, 16)
    for tag, count, _ in r[0]["per_mask_products"]:
        counts[tag] += count
        per[tag] = per[tag] * r[3][tag] % stock[31]
    assert product == prod(per.values()) % stock[31]
    terminal = sum(counts.values())
    assert terminal == old["verified_terminal"] + r[0]["terminal"]
    common = format(gcd(product, stock[31]), "x")
    per_mask = [[tag, counts[tag], format(per[tag], "x")] for tag in sorted(per)]
    missing_ranges = n["intervals"](missing)
    independent = flat["flat_fold"](a, n, row, stock[31], r[4])
    assert (independent["verified_clips"], independent["verified_terminal"], independent["product"],
            independent["gcd"], independent["per_mask"], independent["missing_ranges"]) == (
        len(included), terminal, format(product, "x"), common, per_mask, missing_ranges)
    if r[4] == LAST - FIRST:
        q = independent["final_receipt"]
        assert q["e"] == endpoints["last"]["e"] and q["index"] == endpoints["last"]["index"]
        assert q["positions"] == endpoints["last"]["positions"]
    complete = not missing
    if complete:
        assert len(included) == WHOLE == row["clips"] and included == list(range(WHOLE))
        assert terminal == row["terminal"] == 2797904848
        assert independent["checked_physical_positions"] == row["native"][2]
        assert r[0]["packed_reference_clips"] == [FIRST, WHOLE - 1]
    excluded = complete and common == "1"
    ledger = flat["ledger"](a.rank.read_bytes(), n["decode"], stock, excluded)
    out = dict(key=[1, 1], phase=10, prior_sha256=CONT, prior_certificate_sha256=CERT,
               original_plan_sha256=PLAN, cover=row["cover"], whole_clips=WHOLE,
               whole_status="complete" if complete else "open", whole_gcd=common if complete else None,
               whole_excluded=excluded, sealed_ranges=n["intervals"](included), whole_missing_ranges=missing_ranges,
               verified_clips=len(included), verified_terminal=terminal,
               covered_product=format(product, "x"), covered_product_gcd=common, per_mask_products=per_mask,
               main_range=r[0], endpoint_preflight=endpoints, flat_fold=independent, ledger=ledger,
               omitted_control_clip=a.omit)
    print(n["canonical"](out).decode(), end="")


if __name__ == "__main__":
    assert __debug__
    p = ArgumentParser(description=__doc__)
    for name in ("rank", "sample", "first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "spools"):
        p.add_argument("--" + name, required=True, type=Path)
    p.add_argument("--omit", type=int)
    p.add_argument("--predecessor-only", action="store_true")
    a = p.parse_args()
    if a.predecessor_only:
        n, old, _, _ = predecessor(a)
        print(n["canonical"](old).decode(), end="")
    else:
        audit(a)
