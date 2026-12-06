"""Regenerate the closed physical cut for the original sign-1 index bridge."""
from argparse import ArgumentParser
import json
from pathlib import Path
import sys


def main(args):
    sys.path.insert(0, str(args.gates))
    from extract_gate19 import (decoded_ancestry, digest, gate_inputs, literal_direct,
                                raw_members, require, source_text)

    raw = raw_members(args.raw)
    ancestor = decoded_ancestry(args.ancestry)
    native = source_text(args.native_verifier, "native_verifier", raw["PUBLIC_INPUTS.txt"])
    require(b"e=F*s*u" in native and b"EL<=e<=EU" in native, "original cut not present")
    rank = json.loads(raw["rank.json"])
    plan = json.loads(raw["evidence/main_plan.json"])
    rows = [row for row in rank["windows"] if row["key"] == [1, 1]]
    require(rank["phase"] == plan["phase"] == 10 and len(rows) == 1
            and rows == plan["whole_windows"]
            and plan["rank_sha256"] == digest(raw["rank.json"]), "wrong original rank row")

    _, _, _, _, _, q, p3, low, high = gate_inputs(ancestor, rank["anchors"])
    scale = q*p3
    native_scale, = literal_direct(native, r"^assert \(F,B,lo_s,hi_s\)==\((\d+),\d+,\d+,\d+\)$")
    require(scale == native_scale and rows[0]["physical"] == [(low+scale-1)//scale, high//scale],
            "rank and exact physical cut disagree")
    first, step, size = rows[0]["native"]
    require(first >= step > 0 and size > 0 and
            scale*(first-step) < low <= scale*first <= scale*(first + step*(size-1)) <= high
            < scale*(first+step*size),
            "original progression has inconsistent boundary")

    print("-- Generated from the pinned weighted ancestor and the original (1,1) rank.")
    print("import FullProofs\n\nnamespace D13SourceBridge\n")
    print(f"def exponentLow : Nat := {low}")
    print(f"def exponentHigh : Nat := {high}")
    print("\nend D13SourceBridge")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    for name in ("gates", "raw", "ancestry", "native_verifier"):
        parser.add_argument(name, type=Path)
    main(parser.parse_args())
