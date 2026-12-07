"""Stream deterministic kernel shards into the resource-bounded aggregator."""
import argparse
import hashlib
import json
from pathlib import Path
import resource
import signal
import subprocess
import threading
import time

MIB = 1024 ** 2
GIB = 1024 ** 3
SHARD = 10_000_000
HEADER = b"p\th3\th5\ttop\ttop_pp\tH\n"


def rss_bytes(pid):
    try:
        for line in Path(f"/proc/{pid}/status").read_text().splitlines():
            if line.startswith("VmRSS:"):
                return int(line.split()[1]) * 1024
    except (FileNotFoundError, ProcessLookupError):
        pass
    return 0


def dump(path, value):
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def measure(peak, stop, active):
    while not stop.is_set():
        rss = rss_bytes("self") + sum(rss_bytes(pid) for pid in tuple(active) if pid)
        peak[0] = max(peak[0], rss)
        stop.wait(0.05)


def stop_process(proc):
    if proc.poll() is None:
        proc.kill()
    proc.wait()


def census(args, active):
    aggregate = subprocess.Popen(
        ["prlimit", f"--as={4 * GIB}", "--", args.aggregate, str(args.x), args.exact, args.output],
        stdin=subprocess.PIPE,
    )
    active[0] = aggregate.pid
    receipts = []
    source_wall = 0.0
    try:
        for lo in range(1, args.x + 1, SHARD):
            started = time.monotonic()
            hi = min(args.x, lo + SHARD - 1)
            h = hashlib.sha256()
            with subprocess.Popen(
                ["prlimit", f"--as={128 * MIB}", "--", args.kernel, str(hi), str(lo)],
                stdout=subprocess.PIPE,
            ) as kernel:
                active[1] = kernel.pid
                try:
                    header = kernel.stdout.readline()
                    if header != HEADER:
                        raise ValueError(f"bad kernel header for {lo}..{hi}")
                    h.update(header)
                    size, rows = len(header), 0
                    for chunk in iter(lambda: kernel.stdout.read(MIB), b""):
                        h.update(chunk)
                        size += len(chunk)
                        rows += chunk.count(b"\n")
                        aggregate.stdin.write(chunk)
                    if kernel.wait():
                        raise RuntimeError(f"kernel failed for {lo}..{hi}")
                finally:
                    stop_process(kernel)
                    active[1] = None
            receipts.append(dict(lo=lo, hi=hi, rows=rows, bytes=size, sha256=h.hexdigest()))
            source_wall += time.monotonic() - started
        aggregate.stdin.close()
        if aggregate.wait():
            raise RuntimeError("aggregation failed")
    finally:
        stop_process(aggregate)
        active[0] = None
    return receipts, source_wall


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("x", type=int, choices=(10**7, 10**8, 10**9))
    parser.add_argument("kernel", type=Path)
    parser.add_argument("aggregate", type=Path)
    parser.add_argument("exact", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("timing", type=Path)
    args = parser.parse_args()
    # Even at the enforced 35M-row ceiling, the wide bound on all emitted gzip
    # data is 4 GiB. Reserve it in addition to the existing workspace.
    roots = ["/workspace"]
    if not args.output.resolve().is_relative_to("/workspace"):
        roots.append(str(args.output.parent))
    existing = sum(int(line.split()[0])
                   for line in subprocess.check_output(["du", "-sb", *roots]).splitlines())
    if existing > 4 * GIB:
        raise SystemExit("workspace baseline exceeds 4 GiB; cannot reserve the output bound")
    _, hard = resource.getrlimit(resource.RLIMIT_AS)
    resource.setrlimit(resource.RLIMIT_AS, (512 * MIB, hard))
    args.output.mkdir()
    def deadline(_signum, _frame):
        raise TimeoutError("census wall deadline")
    signal.signal(signal.SIGALRM, deadline)
    signal.alarm(2400)
    start = time.monotonic()
    peak = [0]
    done = threading.Event()
    active = [None, None]
    monitor = threading.Thread(target=measure, args=(peak, done, active))
    monitor.start()
    try:
        receipts, source_wall = census(args, active)
        contents = {path.name: {"bytes": path.stat().st_size, "sha256": digest(path)}
                    for path in sorted(args.output.iterdir())}
        summary = json.loads((args.output / "masses.json").read_text())
        if sum(r["rows"] for r in receipts) != summary["inert_count"]:
            raise ValueError("kernel and aggregate row counts disagree")
        dump(args.output / "manifest.json", dict(x=args.x, exact_prefix_sha256=digest(args.exact),
             kernel_tsv_shards=receipts, products=contents))
    finally:
        signal.alarm(0)
        done.set()
        monitor.join()
    own = resource.getrusage(resource.RUSAGE_SELF)
    child = resource.getrusage(resource.RUSAGE_CHILDREN)
    dump(args.timing, dict(wall_s=round(time.monotonic() - start, 3),
         ingest_wall_s=round(source_wall, 3), cpu_s=round(own.ru_utime + own.ru_stime
             + child.ru_utime + child.ru_stime, 3), sampled_aggregate_rss_bytes=peak[0],
         largest_child_peak_rss_kib=child.ru_maxrss, baseline_workspace_bytes=existing,
         output_bytes=sum(p.stat().st_size for p in args.output.iterdir())))


if __name__ == "__main__":
    main()
