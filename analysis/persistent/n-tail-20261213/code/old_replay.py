#!/usr/bin/env python3
"""Replay here with python3 -I -B code/old_replay.py .work/old (fresh directory)."""
import concurrent.futures as cf
import hashlib
import json
import os
from pathlib import Path
import resource
import subprocess
import sys
import time
from zipfile import ZipFile

HERE = Path(__file__).resolve().parents[1]
W4 = HERE.parents[1] / "wave4"
ARCHIVE = W4 / "rounds/R01/S1-A-D-CRIT/code/replay.zip"
PIN = "7dbbd952a6e4570be6f6a726dd9fe1d0018d8a50faecf5f91a573a1123d522ec"
MODULES = ("fibrekit panel coarse crosscheck budget exact_small exact_round_table "
           "orbit_upper orbit_round_table local_cap refined_cap reserve moment_reserve").split()


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def load(path):
    return json.loads(path.read_bytes())


def without_time(obj):
    return {k: v for k, v in obj.items() if k != "seconds"}


def main():
    assert __debug__ and sha(ARCHIVE) == PIN
    root = Path(sys.argv[1]).resolve()
    assert root.is_relative_to(HERE / ".work")
    root.mkdir(parents=True, exist_ok=False)
    # All subprocesses here are pure numerical, hitting only the fresh directory.
    resource.setrlimit(resource.RLIMIT_AS, (1900 * 2**20, 1900 * 2**20))
    os.environ.update(OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", MKL_NUM_THREADS="1",
                      TMPDIR=str(root))
    with ZipFile(ARCHIVE) as z:
        for m in MODULES:
            (root / (m + ".py")).write_bytes(z.read(m + ".py"))
    assert sha(root / "fibrekit.py") == sha(W4 / "tools/fibrekit.py")
    start = time.monotonic()

    def run(*cmds):
        for cmd in cmds:
            print("starting", cmd, flush=True)
            subprocess.run([sys.executable, "-B", *cmd.split()], check=True, cwd=root,
                           timeout=max(1, 6900 - (time.monotonic() - start)))
            print("done", cmd, round(time.monotonic() - start, 2), flush=True)

    run("panel.py")
    print("panel", (root / "panel.csv").stat().st_size, sha(root / "panel.csv"), flush=True)
    with cf.ThreadPoolExecutor(max_workers=3) as executor:
        jobs = [
            executor.submit(run, "exact_small.py", "exact_round_table.py --out exact_round_table.json"),
            executor.submit(run, "orbit_upper.py", "orbit_round_table.py"),
            executor.submit(run, "local_cap.py", "crosscheck.py")]
        for job in jobs:
            job.result()
    run("refined_cap.py", "reserve.py --data refined_cap.json --out reserve_refined.json",
        "moment_reserve.py", "refined_cap.py --orbit-root orbit-rounds --out coupled_cap.json",
        "reserve.py --data coupled_cap.json --out reserve_coupled.json")
    with ZipFile(ARCHIVE) as z:
        for m in ("crosscheck exact_small exact_round_table orbit_upper orbit_round_table local_cap "
                  "refined_cap coupled_cap moment_reserve reserve_refined reserve_coupled").split():
            f = m + ".json"
            got = without_time(load(root / f))
            expected = without_time(json.loads(z.read("receipts/" + f)))
            assert got == expected, f
            print("exact agreement", f, len(got))
            if "reserve" in m:
                print(m, got["results"]["split"]["grid"]["78"])


if __name__ == "__main__":
    main()
