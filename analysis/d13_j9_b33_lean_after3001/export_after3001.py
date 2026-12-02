#!/usr/bin/env python3
"""Verify the increment's public byte pins and emit just its new Lean literals."""
from json import loads
from math import gcd
from pathlib import Path
import sys

from export_batch import STOCK_PIN, WIDTH, digest, need, read, read_hex
from export_next32 import MANIFEST_PIN as PRIOR_MANIFEST, open_pinned, read_next
from export_round24 import PROJECTION, ROUTE, SLOT_FIELDS, scope

HEAD = "a3d5e0cc6a34b57a5bf729436f15d5bc92153316"
MANIFEST = "d9095552ec28ea04550fb60fe85133b9e4548fc46fc74cd8de90fe723dd1d8e4"
PRIOR_FOLD = "0b8d7c53ffbc025756c1ecde0c1657e328bf4f19662b4c934b1cafac6b732443"
TILE00 = (3, [469762048, 536870912])


def emit(prior_source, source):
    _, _, ((prior, prior_product), _) = read_next(prior_source)
    prior_pins, _ = open_pinned(prior_source)
    need(prior_pins["fold.json"] == PRIOR_FOLD, "wrong #3001 fold pin")
    modulus = read_hex(read("arithmetic")["stock33_hex"], STOCK_PIN)
    lanes = {r["x_mod17"]: r for r in read("scope")["lanes"]}
    raw_manifest = (source / "SHA256SUMS").read_bytes()
    need(digest(raw_manifest) == MANIFEST, f"manifest does not match {HEAD}")
    pins = {n: h for h, n in (line.split() for line in raw_manifest.decode("ascii").splitlines())}

    def load(name):
        raw = (source / name).read_bytes()
        need(digest(raw) == pins[name], f"{name} fails #3007 byte pin")
        return loads(raw)

    plan = load("plan.json")
    need(scope(plan) == ROUTE and plan["previous_fold_sha256"] == PRIOR_FOLD
         and plan["previous_manifest_sha256"] == PRIOR_MANIFEST
         and plan["pinned_lane_order"] == list(lanes)
         and plan["carry_covered"] == prior["covered_count"]
         and plan["carry_remaining"] == prior["remaining_addresses"]
         and len(plan["slots"]) == 32, "wrong #3001 handoff")
    cursor, slot0 = prior["next_cursor"], plan["slots"][0]
    need((slot0["x_mod17"], slot0["indices"][0]) == (cursor["x_mod17"], cursor["index"]),
         "wrong resume point")

    tiles = []
    for i, slot in enumerate(plan["slots"]):
        name = f"tile-{i:02d}.json"
        tile = load(name)
        need(scope(tile) == ROUTE and tile["tile"] == i
             and tile["plan_sha256"] == pins["plan.json"]
             and tile["prior_fold_sha256"] == PRIOR_FOLD
             and tile["projection_sha256"] == PROJECTION and tile["modulus_sha256"] == STOCK_PIN
             and all(tile[k] == slot[k] for k in SLOT_FIELDS), f"wrong slot: {name}")
        tag, (lo, hi) = tile["x_mod17"], tile["indices"]
        lane = lanes[tag]
        step, first = lane["step"], lane["first"]
        need(0 <= lo < hi <= lane["count"] and hi-lo == WIDTH**2 == tile["addresses"]
             and (tile["step"], tile["first"], tile["last"]) ==
                 (step, first + step*lo, first + step*(hi-1)), f"wrong endpoints: {name}")
        primary = tile["primary"]
        residue = read_hex(primary["product_hex"], primary["product_sha256"])
        need(residue < modulus and primary["gcd"] == gcd(residue, modulus) == 1, f"bad unit: {name}")
        tiles.append((i, tag, lo, hi, tile["first"], tile["last"], residue, pins[name]))

    ctrl = load("controls.json")
    need((ctrl["x_mod17"], ctrl["indices"]) == (slot0["x_mod17"], slot0["indices"]) == TILE00
         and ctrl["omitted_file"] == "tile-00.json"
         and ctrl["omitted_receipt_sha256"] == tiles[0][-1]
         and ctrl["omitted_fold_sha256"] == pins["omit.json"], "wrong actual omission")

    print("-- Generated from the pinned #3007 compact receipts.\n"
          "import Next32Data\n\nnamespace D13Block33After3001\nopen D13Block33 D13Block33Batch\n")
    for i, tag, lo, hi, first, last, residue, _ in tiles:
        print(f"def tile{i:02d} : SealedTile := ⟨.r{tag}, ⟨⟨4, {i}, {lo}, {hi}⟩, 0x{residue:x}⟩, {first}, {last}⟩")
    print("def delta : List SealedTile :=\n  tile00 :: [" +
          ", ".join(f"tile{i:02d}" for i in range(1, 32)) + "]")
    print("def priorStop : Lane → Nat")
    for tag, row in prior["lanes"].items():
        [[start, stop]] = row["coverage"]
        need(start == 0, "prior lane is not a prefix")
        print(f"  | .r{tag} => {stop}")

    cases = (("Full", "fold.json", tiles, plan["next_cursor"]),
             ("Omitted", "omit.json", tiles[1:], slot0))
    for kind, name, delta, cursor in cases:
        fold = load(name)
        need(scope(fold) == ROUTE and fold["next_cursor"] == cursor
             and fold["whole_branch_gcd"] is None and fold["signed_window_status"] == "unresolved"
             and fold["tile_sha256"] == {str(t[0]): t[-1] for t in delta}
             and set(fold["lanes"]) == set(map(str, lanes)), f"wrong fold scope: {name}")
        value = prior_product
        for t in delta:
            value = (value * t[-2]) % modulus
        need(digest(format(value, "x").encode("ascii")) == fold["covered_product_sha256"]
             and fold["covered_gcd"] == gcd(value, modulus) == 1, f"wrong committed numeric fold: {name}")
        print(f"def expected{kind}Fold : Nat := 0x{value:x}")
        print(f"def expected{kind}Covered : Nat := {fold['covered_count']}")
        print(f"def expected{kind}Remaining : Nat := {fold['remaining_addresses']}")
        print(f"def expected{kind}Gaps : Lane → List (Nat × Nat)")
        for tag, row in lanes.items():
            key = str(tag)
            result = fold["lanes"][key]
            expected = prior["lanes"][key]["receipts"] + [
                dict(indices=list(t[2:4]), receipt_sha256=t[-1]) for t in delta if t[1] == tag
            ]
            need(result["lane_count"] == row["count"] and result["receipts"] == expected,
                 f"wrong composed lane {tag}: {name}")
            gaps = ", ".join(f"({lo}, {hi})" for lo, hi in result["gaps"])
            print(f"  | .r{tag} => [{gaps}]")
    print("end D13Block33After3001")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: export_after3001.py NEXT32_INPUTS AFTER3001_INPUTS")
    emit(Path(sys.argv[1]), Path(sys.argv[2]))
