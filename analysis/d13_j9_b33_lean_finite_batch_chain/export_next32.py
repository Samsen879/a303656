#!/usr/bin/env python3
"""Materialize Lean literals from public compact receipts, checking every byte pin."""
from json import loads
from math import gcd
from pathlib import Path
import sys

from export_batch import STOCK_PIN, WIDTH, digest, need, read, read_hex
from export_round24 import MANIFEST_PIN as PRIOR_MANIFEST
from export_round24 import PROJECTION, ROUTE, SLOT_FIELDS, read_round, scope

HEAD = "08bcccce3c09e63e5299ad3080d3f88ed10ae879"
MANIFEST_PIN = "cb8f222ca3f91a30fd78fa4beaab5212c4d8c05645f01470ce5226bf746c2fb1"
PRIOR_FOLD = "cfb82443ccc8a6cff36ded2214c84b13a4ef014d678ee4606a51ce7423cba571"


def open_pinned(source):
    manifest = (source / "SHA256SUMS").read_bytes()
    need(digest(manifest) == MANIFEST_PIN, f"manifest does not match {HEAD}")
    pins = {n: h for h, n in (line.split() for line in manifest.decode("ascii").splitlines())}

    def load(name):
        raw = (source / name).read_bytes()
        need(digest(raw) == pins[name], f"{name} fails #3001 byte pin")
        return loads(raw)

    return pins, load


def read_next(source):
    pins, load = open_pinned(source)
    modulus = read_hex(read("arithmetic")["stock33_hex"], STOCK_PIN)
    _, ((prior, carry_product), _) = read_round()
    lanes = {r["x_mod17"]: r for r in read("scope")["lanes"]}
    plan = load("plan.json")
    need(scope(plan) == ROUTE and plan["previous_fold_sha256"] == PRIOR_FOLD
         and plan["previous_manifest_sha256"] == PRIOR_MANIFEST
         and plan["pinned_lane_order"] == list(lanes)
         and plan["carry_covered"] == prior["covered_count"]
         and plan["carry_remaining"] == prior["remaining_addresses"]
         and len(plan["slots"]) == 32, "wrong #2996 handoff")
    cursor = prior["next_cursor"]
    first_slot = plan["slots"][0]
    need(first_slot["indices"][0] == cursor["index"]
         and first_slot["x_mod17"] == cursor["x_mod17"], "wrong resume point")

    tiles = []
    for job, slot in enumerate(plan["slots"]):
        name = f"tile-{job:02d}.json"
        obj = load(name)
        need(scope(obj) == ROUTE and obj["tile"] == job
             and obj["plan_sha256"] == pins["plan.json"]
             and obj["prior_fold_sha256"] == PRIOR_FOLD
             and obj["projection_sha256"] == PROJECTION
             and obj["modulus_sha256"] == STOCK_PIN
             and all(obj[k] == slot[k] for k in SLOT_FIELDS), f"wrong slot binding: {name}")
        tag = obj["x_mod17"]
        lo, hi = obj["indices"]
        row = lanes[tag]
        step = row["step"]
        need(0 <= lo < hi <= row["count"] and hi-lo == obj["addresses"] == WIDTH**2
             and obj["step"] == step
             and (obj["first"], obj["last"]) == (row["first"] + step*lo,
                                                 row["first"] + step*(hi-1)),
             f"wrong interval/endpoints: {name}")
        primary = obj["primary"]
        value = read_hex(primary["product_hex"], primary["product_sha256"])
        need(value < modulus and primary["gcd"] == gcd(value, modulus) == 1,
             f"bad residue: {name}")
        tiles.append((name, tag, lo, hi, obj["first"], obj["last"], value))

    control = load("controls.json")
    need(control["omitted_file"] == tiles[0][0] == "tile-00.json"
         and control["x_mod17"] == tiles[0][1] == 3
         and control["indices"] == list(tiles[0][2:4]) == [201326592, 268435456]
         and control["omitted_receipt_sha256"] == pins["tile-00.json"]
         and control["omitted_fold_sha256"] == pins["omit.json"], "wrong omission")
    results = []
    cases = (("fold.json", tiles, plan["next_cursor"]), ("omit.json", tiles[1:], first_slot))
    for name, delta, cursor in cases:
        record = load(name)
        need(scope(record) == ROUTE and record["signed_window_status"] == "unresolved"
             and record["whole_branch_gcd"] is None and record["next_cursor"] == cursor
             and record["tile_sha256"] == {str(int(t[0][5:7])): pins[t[0]] for t in delta}
             and set(record["lanes"]) == set(map(str, lanes)), f"wrong checkpoint: {name}")
        for tag, row in lanes.items():
            tag_text = str(tag)
            expected = prior["lanes"][tag_text]["receipts"] + [
                dict(indices=list(t[2:4]), receipt_sha256=pins[t[0]]) for t in delta if t[1] == tag
            ]
            lane = record["lanes"][tag_text]
            need(lane["lane_count"] == row["count"] and lane["receipts"] == expected,
                 f"wrong {name} receipts for lane {tag}")
        folded = carry_product
        for *_, residue in delta:
            folded = (folded * residue) % modulus
        need(digest(format(folded, "x").encode("ascii")) == record["covered_product_sha256"]
             and record["covered_gcd"] == gcd(folded, modulus) == 1, f"wrong bounded fold: {name}")
        results.append((record, folded))
    return tiles, prior, results


def emit(source):
    tiles, prior, results = read_next(source)
    print("-- Generated from the exact #3001 compact receipts.\n"
          "import BatchData\n\nnamespace D13Block33Next32\n"
          "open D13Block33 D13Block33Batch\n")
    labels = []
    for job, (_, tag, lo, hi, first, last, value) in enumerate(tiles):
        label = f"tile{job:02d}"
        labels.append(label)
        print(f"def {label} : SealedTile := ⟨.r{tag}, ⟨⟨3, {job}, {lo}, {hi}⟩, 0x{value:x}⟩, {first}, {last}⟩")
    print("def delta : List SealedTile :=\n  tile00 :: [" + ", ".join(labels[1:]) + "]")
    print("def priorStop : Lane → Nat")
    for tag, lane in prior["lanes"].items():
        [[first, stop]] = lane["coverage"]
        need(first == 0, f"non-prefix prior lane {tag}")
        print(f"  | .r{tag} => {stop}")
    for suffix, (record, folded) in zip(("Full", "Omitted"), results):
        print(f"def expected{suffix}Fold : Nat := 0x{folded:x}")
        print(f"def expected{suffix}Covered : Nat := {record['covered_count']}")
        print(f"def expected{suffix}Remaining : Nat := {record['remaining_addresses']}")
        for field in ("coverage", "gaps"):
            print(f"def expected{suffix}{field.capitalize()} : Lane → List (Nat × Nat)")
            for tag, lane in record["lanes"].items():
                ranges = ", ".join(f"({lo}, {hi})" for lo, hi in lane[field])
                print(f"  | .r{tag} => [{ranges}]")
    print("\nend D13Block33Next32")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: export_next32.py PATH_TO_PINNED_PUBLIC_INPUTS")
    emit(Path(sys.argv[1]))
