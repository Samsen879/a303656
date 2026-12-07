#!/usr/bin/env python3
"""Measure three fixed 10-million-integer shards without a production run."""
import argparse
import resource
import subprocess
import tempfile
from time import monotonic_ns


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("binary")
    args = parser.parse_args()
    print("lo\thi\trows\tbytes\twall_ns\tmax_child_rss_kib", flush=True)
    for low, high in ((1, 10_000_000), (495_000_001, 505_000_000), (990_000_001, 1_000_000_000)):
        with tempfile.TemporaryFile() as sample:
            start = monotonic_ns()
            subprocess.run([args.binary, str(high), str(low)], stdout=sample, check=True)
            elapsed = monotonic_ns() - start
            size = sample.tell()
            sample.seek(0)
            rows = sum(1 for _ in sample) - 1
            rss = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
            print(low, high, rows, size, elapsed, rss, sep="\t", flush=True)


if __name__ == "__main__":
    main()
