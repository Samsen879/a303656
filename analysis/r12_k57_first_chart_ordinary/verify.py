#!/usr/bin/env python3
"""Offline verifier for the K5(7) first-chart ordinary physical coverage."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
FROZEN = ROOT / "frozen"
parser = ArgumentParser(description=__doc__)
parser.add_argument("--representatives-only", action="store_true",
                    help="check 21 direct roots plus the complete parameter proof; skip the per-key raw replay")
args = parser.parse_args()
if not __debug__:
    raise SystemExit("Assertions must be enabled; do not use -O.")

for line in (ROOT / "SHA256SUMS").read_text().splitlines():
    digest, relative = line.split("  ", 1)
    actual = sha256((ROOT / relative).read_bytes()).hexdigest()
    if actual != digest:
        raise SystemExit(f"SHA256 mismatch: {relative}: {actual}")

command = [sys.executable, "-B", "-u", str(ROOT / "source16.py"),
           str(FROZEN / "family16_child.py"), str(FROZEN / "raw_k51.py"),
           str(FROZEN / "replay9_p16.py"), str(FROZEN / "replay9_p15.py"),
           str(FROZEN / "771")]
if args.representatives_only:
    command.append("--representatives-only")
lines = []
with subprocess.Popen(command, stdout=subprocess.PIPE, text=True) as child:
    for line in child.stdout:
        lines.append(line)
        if line.startswith(("PACK ", "SHEET ", "ALLROOTS ", "ACTUAL_KEY_SHA ", "COVER16 ")):
            print(line, end="", flush=True)
    if child.wait():
        raise SystemExit(f"source16 failed: {child.returncode}")

log = "".join(lines)
if not args.representatives_only:
    assert sum(s.startswith("ALLROOTS ") for s in lines) == 10
    assert sum(s.startswith("ACTUAL_KEY_SHA ") for s in lines) == 1
subprocess.run([sys.executable, "-B", "-u", str(ROOT / "source17.py")],
               input=log, text=True, check=True)
print("VERIFIED", "coefficient proof and representatives" if args.representatives_only
      else "13,310 actual roots modulo 11^16, 13,310 exclusions modulo 11^17", flush=True)
