#!/usr/bin/env python3
"""Build and replay the X01 trace census. Run from any working directory."""
import argparse
import concurrent.futures
import gzip
from pathlib import Path
import resource
import shutil
import subprocess
import tempfile
import threading
import time

HERE = Path(__file__).resolve().parent


def join_csv(paths, destination):
    with destination.open("wb") as output:
        for index, path in enumerate(paths):
            with path.open("rb") as source:
                if index:
                    source.readline()
                shutil.copyfileobj(source, output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--workers", type=int, choices=range(1, 5), default=4)
    parser.add_argument("--budget-seconds", type=float, default=5400)
    args = parser.parse_args()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    (output / "violations.txt").unlink(missing_ok=True)
    start = time.monotonic()
    deadline = start + args.budget_seconds
    stop = threading.Event()

    with tempfile.TemporaryDirectory(prefix="a303656-x01-") as scratch:
        work = Path(scratch)
        binary = work / "census"
        subprocess.run(
            ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
             str(HERE / "census.cpp"), "-o", str(binary)], check=True,
        )

        def run(mode, low, high, prefix):
            if stop.is_set():
                raise RuntimeError("X01 stopped")
            began = time.monotonic()
            with subprocess.Popen([str(binary), mode, str(low), str(high), str(prefix)]) as job:
                violation = prefix.with_name(prefix.name + "_violations.csv")
                try:
                    while True:
                        try:
                            status = job.wait(timeout=1)
                        except subprocess.TimeoutExpired:
                            status = None
                        if violation.exists():
                            with violation.open() as report:
                                next(report, None)
                                witness = next(report, None)
                            if witness:
                                audit = output / (prefix.name + "_violations.csv")
                                shutil.copyfile(violation, audit)
                                raise RuntimeError(f"ESCALATION {mode} {low}..{high}: {witness.strip()}")
                        if status is not None:
                            if status:
                                raise RuntimeError(f"{mode} {low}..{high} exited {status}")
                            break
                        if stop.is_set() or time.monotonic() >= deadline:
                            raise TimeoutError(f"{mode} {low}..{high} stopped")
                except BaseException:
                    stop.set()
                    if job.poll() is None:
                        job.kill()
                    raise
            print(f"checkpoint {mode} {low}..{high}: {time.monotonic()-began:.2f} s",
                  flush=True)

        full = work / "census_full"
        run("full", 7, 10000, full)
        run("equidist", 7, 20000, work / "equidist")
        shutil.copyfile(full.with_suffix(".csv"), output / "census_full.csv")
        shutil.copyfile(work / "equidist.csv", output / "equidist.csv")
        with (output / "equalities.csv.gz").open("wb") as raw:
            with gzip.GzipFile(fileobj=raw, filename="", mode="wb", mtime=0) as compressed:
                with (work / "census_full_equalities.csv").open("rb") as source:
                    shutil.copyfileobj(source, compressed)
        blocks = [(lo, min(lo + 9999, 1000000), work / f"sample_{lo}")
                  for lo in range(10001, 1000001, 10000)]
        # Start the most expensive prime ranges first. Assemble in prime order.
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures = [pool.submit(run, "sample", lo, hi, path)
                       for lo, hi, path in reversed(blocks)]
            try:
                for job in concurrent.futures.as_completed(futures):
                    job.result()
            except BaseException:
                stop.set()
                raise
        join_csv([path.with_suffix(".csv") for _, _, path in blocks],
                 output / "census_sampled.csv")
        (output / "violations.txt").write_text("NONE\n")
    print(f"wall {time.monotonic()-start:.2f} s, "
          f"largest child peak RSS {resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss} KiB")


if __name__ == "__main__":
    main()
