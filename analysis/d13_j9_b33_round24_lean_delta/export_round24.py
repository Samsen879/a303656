#!/usr/bin/env python3
"""Check pinned public bytes and compose only the supplied residues."""
from json import loads
from math import gcd, prod
from pathlib import Path

from export_batch import PINS, STOCK_PIN, WIDTH, digest, need, read, read_hex, read_inputs

SOURCE = Path(__file__).resolve().parent / "round24"
MANIFEST_PIN = "a601743bb3346e429c41d40175a5673140b30c30765b54ddbe4de05d8ca3d4cb"
PRIOR_SOURCE = "813bfca40c46d803647f19145d292d00cf4d46edc9d8e5b594a7673d04d681b1"
PROJECTION = "7e3454f18fd33f81c5f9fa5fcd6783d5b5019cdc278280d20ceaba22185d8349"
ROUTE = (9, [1, 17], 33, WIDTH)
SLOT_FIELDS = ("addresses", "degree", "first", "indices", "kind", "last", "step", "tile", "x_mod17")


def scope(obj):
    return tuple(obj[k] for k in ("phase", "key", "block", "degree"))


def read_round():
    raw_manifest = (SOURCE / "SHA256SUMS").read_bytes()
    need(digest(raw_manifest) == MANIFEST_PIN, "#2996 published manifest changed")
    pins = {name: pin for pin, name in
            (line.split() for line in raw_manifest.decode("ascii").splitlines())}

    def source(name):
        raw = (SOURCE / name).read_bytes()
        need(digest(raw) == pins[name], f"{name} fails #2996 byte pin")
        return loads(raw)

    modulus, carry, prior_fold, _ = read_inputs()
    lanes = {r["x_mod17"]: r for r in read("scope")["lanes"]}
    plan = source("plan.json")
    need(scope(plan) == ROUTE and plan["pinned_lane_order"] == list(lanes)
         and plan["previous_source_sha256"] == PRIOR_SOURCE
         and plan["previous_fold_sha256"] == PINS["fold"]
         and plan["carry_covered"] == prior_fold["covered_count"]
         and plan["carry_remaining"] == prior_fold["remaining_addresses"]
         and len(plan["slots"]) == 24, "wrong plan or carry reference")
    tiles = []
    for job, slot in enumerate(plan["slots"]):
        name = f"tile-{job:02d}"
        obj = source(f"{name}.json")
        need(scope(obj) == ROUTE and obj["tile"] == job
             and obj["plan_sha256"] == pins["plan.json"]
             and obj["prior_fold_sha256"] == PINS["fold"]
             and obj["projection_sha256"] == PROJECTION
             and obj["modulus_sha256"] == STOCK_PIN
             and all(obj[k] == slot[k] for k in SLOT_FIELDS), f"wrong slot binding: {name}")
        lane = obj["x_mod17"]
        lo, hi = obj["indices"]
        row = lanes[lane]
        step = row["step"]
        need(0 <= lo < hi <= row["count"] and hi-lo == obj["addresses"] == WIDTH**2
             and obj["step"] == step
             and (obj["first"], obj["last"]) == (row["first"] + step*lo,
                                                 row["first"] + step*(hi-1)),
             f"wrong physical/index geometry: {name}")
        primary = obj["primary"]
        value = read_hex(primary["product_hex"], primary["product_sha256"])
        need(0 <= value < modulus and primary["gcd"] == gcd(value, modulus) == 1,
             f"bad committed residue: {name}")
        tiles.append((name, job, lane, lo, hi, obj["first"], obj["last"], value))

    controls = source("controls.json")
    need(controls["omitted_file"] == "tile-00.json" and controls["x_mod17"] == tiles[0][2] == 3
         and controls["indices"] == list(tiles[0][3:5]) == [0, 67108864]
         and controls["omitted_receipt_sha256"] == pins["tile-00.json"]
         and controls["omitted_fold_sha256"] == pins["omit.json"], "wrong omission target")

    results = []
    fold_cases = (("fold.json", tiles, plan["next_cursor"]),
                  ("omit.json", tiles[1:], plan["slots"][0]))
    for filename, delta, cursor in fold_cases:
        record = source(filename)
        need(scope(record) == ROUTE and record["signed_window_status"] == "unresolved"
             and record["whole_branch_gcd"] is None
             and record["next_cursor"] == cursor
             and record["tile_sha256"] == {str(t[1]): pins[t[0]+".json"] for t in delta}
             and set(record["lanes"]) == set(map(str, lanes)), "wrong bounded fold scope")
        for tag, row in lanes.items():
            selected = [dict(indices=list(t[3:5]), receipt_sha256=PINS[t[0]])
                        for t in carry if t[2] == tag]
            selected += [dict(indices=list(t[3:5]), receipt_sha256=pins[t[0]+".json"])
                         for t in delta if t[2] == tag]
            lane_record = record["lanes"][str(tag)]
            need(lane_record["lane_count"] == row["count"]
                 and lane_record["receipts"] == selected, f"wrong {filename} receipts for lane {tag}")
        fold = prod(t[-1] for t in carry + delta) % modulus
        need(digest(format(fold, "x").encode("ascii")) == record["covered_product_sha256"]
             and record["covered_gcd"] == gcd(fold, modulus) == 1, f"wrong fold: {filename}")
        results.append((record, fold))
    return tiles, results


def emit():
    tiles, results = read_round()
    print("-- Generated from the pinned #2996 compact receipts.\n"
          "import BatchData\n\nnamespace D13Block33Round24\n"
          "open D13Block33 D13Block33Batch\n")
    for _, job, tag, lo, hi, first, last, value in tiles:
        print(f"def new{job:02d} : SealedTile := ⟨.r{tag}, ⟨⟨2, {job}, {lo}, {hi}⟩, 0x{value:x}⟩, {first}, {last}⟩")
    labels = [f"new{i:02d}" for i in range(len(tiles))]
    print("def delta : List SealedTile :=\n  new00 :: [" + ", ".join(labels[1:]) + "]")
    for suffix, (record, fold) in zip(("Full", "Omitted"), results):
        print(f"def expected{suffix}Fold : Nat := 0x{fold:x}")
        print(f"def expected{suffix}Covered : Nat := {record['covered_count']}")
        print(f"def expected{suffix}Remaining : Nat := {record['remaining_addresses']}")
        for field in ("coverage", "gaps"):
            print(f"def expected{suffix}{field.capitalize()} : Lane → List (Nat × Nat)")
            for tag, lane_record in record["lanes"].items():
                ranges = ", ".join(f"({lo}, {hi})" for lo, hi in lane_record[field])
                print(f"  | .r{tag} => [{ranges}]")
    print("\nend D13Block33Round24")


if __name__ == "__main__":
    emit()
