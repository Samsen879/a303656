#!/usr/bin/env python3
"""Read only the published #3010 geometry and emit its original receipt endpoints."""
from hashlib import sha256
from json import loads
from pathlib import Path
import sys

HEAD = "74c86da46574743ff48cd1477424fcec8ce6be8f"
MANIFEST = "778c5b213ef15e1c7bf2de8ef47fedac98047bf3861c6777d6b171598c90c602"
FOLD = "6b6df01b17252c0296811923c71f47d381481e26a07e9759f6461efd1042f941"
LANES = (2, 13, 12, 5, 4, 15, 3, 14)


def read_pinned(path, digest):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError(f"{path.name} fails its #3010 pin at {HEAD}")
    return raw


def emit(source):
    manifest = read_pinned(source / "SHA256SUMS", MANIFEST)
    pins = {name: pin for pin, name in (line.split() for line in manifest.decode("ascii").splitlines())}
    if pins["fold.json"] != FOLD:
        raise ValueError("wrong committed fold")
    data = loads(read_pinned(source / "fold.json", FOLD))
    scope = (data["phase"], data["key"], data["block"], data["degree"])
    if (scope != (9, [1, 17], 33, 8192) or data["whole_branch_gcd"] is not None
            or data["signed_window_status"] != "unresolved" or data["covered_gcd"] != 1
            or set(data["lanes"]) != set(map(str, LANES))):
        raise ValueError("wrong route or scope")

    print("-- Generated from the hash-pinned #3010 fold geometry.\n"
          "import Lanes\n\nnamespace Block33Prefix3010\nopen D13Block33 ClipLedger\n")
    fields = {tag: data["lanes"][str(tag)] for tag in LANES}
    print("def clips : Lane → List Clip")
    for tag, lane in fields.items():
        # Local ordinals identify endpoint rows. Original identities stay in the pinned JSON.
        intervals = [receipt["indices"] for receipt in lane["receipts"]]
        rows = ", ".join(f"⟨0, {i}, {lo}, {hi}⟩" for i, (lo, hi) in enumerate(intervals))
        print(f"  | .r{tag} => [{rows}]")
    print("def expectedCount : Lane → Nat")
    for tag, lane in fields.items():
        print(f"  | .r{tag} => {lane['lane_count']}")
    print("def expectedGaps : Lane → List (Nat × Nat)")
    for tag, lane in fields.items():
        gaps = ", ".join(f"({lo}, {hi})" for lo, hi in lane["gaps"])
        print(f"  | .r{tag} => [{gaps}]")
    print(f"def expectedCovered : Nat := {data['covered_count']}")
    print(f"def expectedRemaining : Nat := {data['remaining_addresses']}")
    print("end Block33Prefix3010")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: export_prefix3010.py DIRECTORY_WITH_PINNED_MANIFEST_AND_FOLD")
    emit(Path(sys.argv[1]))
