#!/usr/bin/env python3
"""Run a command and report elapsed wall time and Linux max child RSS."""
import argparse
import resource
import subprocess
import sys
from time import monotonic_ns


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    start = monotonic_ns()
    result = subprocess.run(args.command)
    print(f"wall_ns={monotonic_ns() - start} "
          f"max_child_rss_kib={resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss}",
          file=sys.stderr)
    raise SystemExit(result.returncode)


if __name__ == "__main__":
    main()
