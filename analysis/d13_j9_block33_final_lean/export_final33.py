#!/usr/bin/env python3
"""Bind the compact continuation to the already checked #3007 prefix."""
from json import loads
from math import gcd
from pathlib import Path
import sys

from export_after3001 import MANIFEST as PREFIX_MANIFEST
from export_batch import STOCK_PIN, WIDTH, digest, need, read, read_hex
from export_round24 import PROJECTION, ROUTE, SLOT_FIELDS, scope

PINS = (
    (PREFIX_MANIFEST, "0b741ed9c172a9dd857edbd64e39ec0bd503d3707199e3249e66de6565b2c222"),
    ("778c5b213ef15e1c7bf2de8ef47fedac98047bf3861c6777d6b171598c90c602",
     "6b6df01b17252c0296811923c71f47d381481e26a07e9759f6461efd1042f941"),
    ("e84b320e206d37ff2699b9939e70e6b4aa264d2593f3469fdfac67a969a8d248",
     "55197cba26a00dc4e628b0e29f8d565f86c0288072d7a2ecb63a07c46a0bcb14"),
    ("8759300e3e6a2d844b77aae64b0bece473d1a650a0dd64cf132ff241d1a1d6d7",
     "a0bb357eb751973d1b291b3f405669a180d9ecb7b478993f784d1f035cd7eb37"),
)
FINAL_INTERVAL = [1275068416, 1338978632]


def pinned(source, pin):
    manifest = (source / "SHA256SUMS").read_bytes()
    need(digest(manifest) == pin[0], f"wrong public manifest: {source}")
    files = {name: sha for sha, name in (line.split() for line in manifest.decode("ascii").splitlines())}
    need(files["fold.json"] == pin[1], f"wrong published fold pin: {source}")

    def load(name):
        raw = (source / name).read_bytes()
        need(digest(raw) == files[name], f"wrong pinned bytes: {source / name}")
        return loads(raw)

    return files, load


def continuation(source, stage, prior, domain, modulus):
    files, load = pinned(source, PINS[stage])
    prev_manifest, prev_fold = PINS[stage-1]
    count = 1 if stage == 3 else 32
    plan = load("plan.json")
    need(scope(plan) == ROUTE and plan["previous_fold_sha256"] == prev_fold
         and plan["previous_manifest_sha256"] == prev_manifest
         and plan["pinned_lane_order"] == list(domain)
         and plan["carry_covered"] == prior["covered_count"]
         and plan["carry_remaining"] == prior["remaining_addresses"]
         and len(plan["slots"]) == count, f"wrong checkpoint handoff: {source}")
    rows = {tag: list(prior["lanes"][str(tag)]["receipts"]) for tag in domain}
    tiles = []
    for i, slot in enumerate(plan["slots"]):
        filename = f"tile-{i:02d}.json"
        tile = load(filename)
        need(scope(tile) == ROUTE and tile["tile"] == i
             and tile["plan_sha256"] == files["plan.json"]
             and tile["prior_fold_sha256"] == prev_fold
             and tile["projection_sha256"] == PROJECTION and tile["modulus_sha256"] == STOCK_PIN
             and all(tile[k] == slot[k] for k in SLOT_FIELDS), f"wrong plan slot: {source / filename}")
        tag, (lo, hi) = tile["x_mod17"], tile["indices"]
        lane = domain[tag]
        first, step = lane["first"], lane["step"]
        need(lo == rows[tag][-1]["indices"][1] and lo < hi <= lane["count"]
             and hi-lo == tile["addresses"] <= WIDTH**2
             and tile["step"] == step
             and (tile["first"], tile["last"]) == (first + lo*step, first + (hi-1)*step),
             f"wrong signed index or physical endpoint: {source / filename}")
        primary = tile["primary"]
        residue = read_hex(primary["product_hex"], primary["product_sha256"])
        need(residue < modulus and primary["gcd"] == gcd(residue, modulus) == 1,
             f"bad supplied unit: {source / filename}")
        tiles.append((tag, lo, hi, tile["first"], tile["last"], residue))
        rows[tag].append(dict(indices=[lo, hi], receipt_sha256=files[filename]))

    fold = load("fold.json")
    need((fold["phase"], fold["key"], fold["block"]) == ROUTE[:3]
         and fold["covered_gcd"] == 1 and fold["next_cursor"] == plan["next_cursor"]
         and set(fold["lanes"]) == set(map(str, domain))
         and fold["covered_count"] == prior["covered_count"] + sum(t[2]-t[1] for t in tiles)
         and fold["remaining_addresses"] + fold["covered_count"] ==
             sum(row["count"] for row in domain.values()), f"wrong bounded counts: {source}")
    for tag, lane in domain.items():
        row = fold["lanes"][str(tag)]
        stop = rows[tag][-1]["indices"][1]
        limit = lane["count"]
        need(row == dict(lane_count=limit, receipts=rows[tag], coverage=[[0, stop]],
                         gaps=[[stop, limit]] if stop < limit else []), f"wrong lane {tag}: {source}")
    if stage < 3:
        need(fold["whole_branch_gcd"] is None and fold["signed_window_status"] == "unresolved"
             and fold["tile_sha256"] == {str(i): files[f"tile-{i:02d}.json"] for i in range(count)},
             "wrong bounded scope")
        return tiles, fold, None

    need(tiles[0][:3] == (14, *FINAL_INTERVAL) and fold["whole_branch_gcd"] == 1
         and fold["remaining_addresses"] == 0 and fold["carry_fold_sha256"] == prev_fold
         and fold["plan_sha256"] == files["plan.json"] and fold["receipt_count"] == 160
         and fold["final_receipt_sha256"] == files["tile-00.json"], "wrong final closure record")
    omit = load("omit.json")
    controls = load("controls.json")
    need(omit["lanes"] == prior["lanes"] and omit["whole_branch_gcd"] is None
         and omit["covered_product_sha256"] == prior["covered_product_sha256"]
         and omit["covered_count"] == prior["covered_count"]
         and omit["remaining_addresses"] == prior["remaining_addresses"]
         and omit["next_cursor"] == prior["next_cursor"]
         and omit["final_receipt_sha256"] is None and omit["receipt_count"] == 159
         and controls["reopened"] == dict(indices=FINAL_INTERVAL, x_mod17=14)
         and controls["reopened_addresses"] == FINAL_INTERVAL[1]-FINAL_INTERVAL[0]
         and controls["omitted_fold_sha256"] == files["omit.json"]
         and controls["omitted_receipt_sha256"] == files["tile-00.json"], "wrong actual omission")
    handoff = load("handoff.json")
    need(handoff["receiver_U_tag"] == 1694572635 and handoff["phase"] == 9
         and handoff["key"] == [1, 17] and handoff["allocation_edges"] == [[30, 31], [31, 33]]
         and handoff["prime_floor"] == 296728550909
         and handoff["blocks"]["33"]["fold_sha256"] == PINS[stage][1], "wrong source-facing handoff")
    return tiles, fold, omit


def emit(prefix, last, clipped, final):
    modulus = read_hex(read("arithmetic")["stock33_hex"], STOCK_PIN)
    domain = {lane["x_mod17"]: lane for lane in read("scope")["lanes"]}
    _, load_prefix = pinned(prefix, PINS[0])
    prior = load_prefix("fold.json")
    print("-- Generated from literal public residues and their pinned ledger.\n"
          "import After3001Data\n\nnamespace Block33Final\nopen D13Block33Batch\n")
    for stage, path in enumerate((last, clipped, final), 1):
        tiles, prior, omit = continuation(path, stage, prior, domain, modulus)
        names = []
        for i, (tag, lo, hi, first, last, residue) in enumerate(tiles):
            name = "finalTile" if stage == 3 else f"tile{stage}_{i:02d}"
            names.append(name)
            print(f"def {name} : SealedTile := ⟨.r{tag}, ⟨⟨{stage+4}, {i}, {lo}, {hi}⟩, 0x{residue:x}⟩, {first}, {last}⟩")
        if stage < 3:
            print(f"def batch{stage} : List SealedTile := [" + ", ".join(names) + "]")
            product = 1
            for *_, residue in tiles:
                product = product * residue % modulus
            print(f"def expectedBatch{stage}Fold : Nat := 0x{product:x}")
    for name, record in (("Complete", prior), ("Carry", omit)):
        value = read_hex(record["covered_product_hex"], record["covered_product_sha256"])
        need(value < modulus and record["covered_gcd"] == gcd(value, modulus) == 1,
             f"wrong literal {name} fold")
        print(f"def expected{name}Fold : Nat := 0x{value:x}")
        print(f"def expected{name}Covered : Nat := {record['covered_count']}")
        print(f"def expected{name}Remaining : Nat := {record['remaining_addresses']}")
    print("end Block33Final")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit("usage: export_final33.py AFTER3001 LAST CLIPPED FINAL")
    emit(*map(Path, sys.argv[1:]))
