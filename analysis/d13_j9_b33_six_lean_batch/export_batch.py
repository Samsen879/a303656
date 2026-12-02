#!/usr/bin/env python3
"""Import only the bounded public receipt metadata and supplied modular residues."""
from hashlib import sha256
from json import loads
from math import prod
from pathlib import Path
import re

INPUTS = Path(__file__).resolve().parent / "inputs"
PINS = {
    "arithmetic": "92a27a16c98a890324fc1fb7537c0d8356c547b98771676234fa2436f32fffb0",
    "scope": "461e32f9a5433f6ad75f6c8b3988419414116877a7d1f10f1c14494b1f819c6e",
    "plan": "5c71402162e87f28e510d1766890c56cf50e5122e8a6fd4216a6605c83f4d799",
    "carry": "99f1a075f3649ba6f17c7832062958d057c70e69a42c76aa8eab67cfcfa334ef",
    "carry-verify": "9ab0ff777d19d2e12d24da9611c87762e6a9baa429ee89250df176f2f7294c34",
    "tile-00": "aca831e4c4eb3605706101db50d07a3977fece14930fc6ae5113073007ea0703",
    "tile-01": "11c6d65cceea251d1db321f2ea12973cb74985e13fb96fc7399cd5331ffaf5a9",
    "tile-02": "a19c6d4ef8d754d8621a39e7585513341d07d035ca6956d81d0609a0cf99224c",
    "tile-03": "a5c585b312b7c6c026114c7ba9eaff854030cd167103c0115c7014d442371a2e",
    "tile-04": "c120044cbc9967714727dd982c5ec0af42ddbc41ad835bb2013d19b142dfdc02",
    "tile-05": "41476cff123b9012aa71eccd794975ea5003fac44b0784ecf15d3ae119433db2",
    "fold": "0caa84b23b70de9513fb579f520508d85857a80018b0c473268cd0747bce279b",
    "omit": "420d0a3a73ae766eb92acc5e8f4ec9675cf247f7446ce29e1ceceb0c0204ca8a",
    "omission": "9a7cd2c4a1350a3047643cebfc88d20b70f2672b2a06c21f2fa41564640fbf3b",
}
STOCK_PIN = "9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878"
WIDTH = 8192


def digest(raw):
    return sha256(raw).hexdigest()


def need(ok, why):
    if not ok:
        raise ValueError(why)


def read(name):
    raw = (INPUTS / f"{name}.json").read_bytes()
    need(digest(raw) == PINS[name], f"{name} fails the public source pin")
    return loads(raw)


def read_hex(text, pin):
    need(re.fullmatch(r"0|[1-9a-f][0-9a-f]*", text) is not None, "bad hex encoding")
    need(digest(text.encode("ascii")) == pin, "bad numeric commitment")
    return int(text, 16)


def read_inputs():
    arithmetic, scope, plan = (read(n) for n in ("arithmetic", "scope", "plan"))
    modulus = read_hex(arithmetic["stock33_hex"], STOCK_PIN)
    need(modulus.bit_length() == 4074, "wrong block-33 stock")
    lanes = {r["x_mod17"]: r for r in scope["lanes"]}
    lane_order = plan["lane_order"]
    need(plan["degree"] == WIDTH and plan["carry_interval"] == [0, WIDTH**2]
         and lane_order == [2, 13, 12, 5, 4, 15], "wrong source plan")
    tiles = []
    for job in range(-1, 6):
        name = "carry" if job < 0 else f"tile-{job:02d}"
        obj = read(name)
        lane = 2 if job < 0 else lane_order[job]
        lo = WIDTH**2 if job == 0 else 0
        hi = lo + WIDTH**2
        spec = lanes[lane]
        need((obj["phase"], obj["key"], obj["block"], obj["degree"]) == (9, [1, 17], 33, WIDTH)
             and obj["scope_sha256"] == PINS["scope"] and obj["x_mod17"] == lane
             and obj["indices"] == [lo, hi] and hi <= spec["count"]
             and obj["addresses"] == hi-lo and obj["step"] == spec["step"]
             and (obj["first"], obj["last"]) == (spec["first"] + spec["step"]*lo,
                                                 spec["first"] + spec["step"]*(hi-1)),
             f"wrong physical/index geometry: {name}")
        if job < 0:
            verify = read("carry-verify")
            need(obj["modulus_sha256"] == STOCK_PIN and verify["receipt_sha256"] == PINS[name]
                 and verify["covered"] == [[lo, hi]] and verify["covered_lane_mod17"] == lane
                 and verify["gcd"] == 1, "wrong carry-in binding")
        else:
            need(obj["tile"] == job and obj["plan_sha256"] == PINS["plan"]
                 and obj["prior_tile_sha256"] == PINS["carry"], f"wrong plan binding: {name}")
        primary = obj["primary"]
        value = read_hex(primary["product_hex"], primary["product_sha256"])
        need(0 <= value < modulus and primary["gcd"] == 1, f"bad primary metadata: {name}")
        tiles.append((name, job, lane, lo, hi, obj["first"], obj["last"], value))
    omission, fold, omit = (read(n) for n in ("omission", "fold", "omit"))
    need(omission["file"] == "tile-00.json" and omission["x_mod17"] == 2
         and omission["indices"] == [tiles[1][3], tiles[1][4]]
         and omission["omitted_receipt_sha256"] == PINS["tile-00"]
         and omission["fold_sha256"] == PINS["omit"], "wrong omission binding")
    for record, entries in ((fold, tiles), (omit, [tiles[0], *tiles[2:]])):
        need((record["phase"], record["key"], record["block"], record["degree"]) == (9, [1, 17], 33, WIDTH)
             and record["whole_branch_gcd"] is None and record["covered_gcd"] == 1, "wrong fold scope")
        for tag, lane in lanes.items():
            selected = [dict(indices=[t[3], t[4]], receipt_sha256=PINS[t[0]]) for t in entries if t[2] == tag]
            lane_record = record["lanes"][str(tag)]
            need(lane_record["lane_count"] == lane["count"] and lane_record["receipts"] == selected,
                 f"wrong receipts for lane {tag}")
        value = prod(t[-1] for t in entries) % modulus
        need(digest(format(value, "x").encode()) == record["covered_product_sha256"],
             "wrong committed bounded fold")
    return modulus, tiles, fold, omit


def emit():
    modulus, tiles, fold, omit = read_inputs()
    print("-- Generated from the pinned #2991 compact receipts.\n"
          "import Lanes\nimport PartialBatch\n\nnamespace D13Block33Batch\n"
          "open D13Block33 SmallerFactor\n")
    print(f"def modulus : Nat := 0x{modulus:x}")
    print("structure SealedTile where\n  lane : Lane\n  receipt : Receipt\n  first : Nat\n  last : Nat\n")
    for name, job, tag, lo, hi, first, last, value in tiles:
        label = name.replace("-", "")
        plan, number = (0, 0) if job < 0 else (1, job)
        print(f"def {label} : SealedTile := ⟨.r{tag}, ⟨⟨{plan}, {number}, {lo}, {hi}⟩, 0x{value:x}⟩, {first}, {last}⟩")
    print("def tiles : List SealedTile := [carry, tile00, tile01, tile02, tile03, tile04, tile05]")
    for suffix, record, entries in (("Full", fold, tiles), ("Omitted", omit, [tiles[0], *tiles[2:]])):
        print(f"def expected{suffix}Fold : Nat := 0x{prod(t[-1] for t in entries) % modulus:x}")
        print(f"def expected{suffix}Covered : Nat := {record['covered_count']}")
        print(f"def expected{suffix}Remaining : Nat := {record['remaining_addresses']}")
        print(f"def expected{suffix}Gaps : Lane → List (Nat × Nat)")
        for tag, lane in record["lanes"].items():
            out = ", ".join(f"({lo}, {hi})" for lo, hi in lane["gaps"])
            print(f"  | .r{tag} => [{out}]")
    print("\nend D13Block33Batch")


if __name__ == "__main__":
    emit()
