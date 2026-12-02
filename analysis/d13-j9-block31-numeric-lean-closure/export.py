#!/usr/bin/env python3
"""Bind the compact published receipts and exact seed and emit exact Lean literals to stdout."""
from hashlib import sha256
from json import loads
from math import prod
from pathlib import Path
import re

INPUTS = Path(__file__).resolve().parent / "inputs"
STOCK_PIN = "380397cb0f38077d82629e5a4682119f398a4444f67d867fa671cebc8e84029c"
FOLD_PIN = "70b765d6cba439f8b32982845fe764e2158e32fd6ae733776a50d29a289141c7"
OMIT_PIN = "111e0f2aa447f8ffe0fd1a5deb7da0d83b503e1d88b831e66b989cad3ec6d967"
INITIAL_PRODUCT_PIN = "cb87598c3673f1a59c27786365bbe3ce3d50c937237e97e34df29d6c9e37fc97"
SEED_FILE_PIN = "4b72d583d41b7c7d11cc93f85fb1d3a63f0a14d76b310536ff1a5118eaa9d891"
LABELS = ["initial", "first/0", "first/1", *(f"six/{i}" for i in range(6)),
          *(f"close/{i}" for i in range(6)), "far-end"]
PLAN = {"first": 1, "six": 2, "close": 3}
N = 4016943376
FIRST = 296728570193
STEP = 93024
SHORT = "close/5"


def need(condition, explanation):
    if not condition:
        raise ValueError(explanation)


def read_json(name, pin):
    raw = (INPUTS / f"{name}.json").read_bytes()
    need(sha256(raw).hexdigest() == pin, f"source pin mismatch: {name}")
    return loads(raw)


def hex_nat(s):
    need(re.fullmatch(r"0|[1-9a-f][0-9a-f]*", s) is not None, "noncanonical hex literal")
    return int(s, 16)


def residue(row, modulus):
    literal = row["product_hex"]
    value = hex_nat(literal)
    need(value < modulus, "unreduced residue")
    need(sha256(literal.encode()).hexdigest() == row["product_sha256"], "bad residue pin")
    return value


def read_rows():
    stock_text = (INPUTS / "block31.hex").read_text().strip()
    modulus = hex_nat(stock_text)
    need(sha256(stock_text.encode()).hexdigest() == STOCK_PIN, "wrong block modulus")
    fold, omit = read_json("fold", FOLD_PIN), read_json("omit-short", OMIT_PIN)
    full = fold["interval_receipts"]
    for sheet in (fold, omit):
        need((sheet["phase"], sheet["key"], sheet["block31_sha256"]) == (9, [1, 17], STOCK_PIN),
             "wrong signed window")
    need([r["label"] for r in full] == LABELS, "wrong ordered receipt identities")
    need(omit["interval_receipts"] == [r for r in full if r["label"] != SHORT],
         "the omission differs from dropping only close/5")
    need(fold["coverage"] == [[0, N]] and fold["gaps"] == [] and fold["whole_branch_gcd"] == 1,
         "wrong published full geometry")
    need(omit["coverage"] == [[0, 3506438161], [3758096384, N]]
         and omit["gaps"] == [[3506438161, 3758096384]] and omit["whole_branch_gcd"] is None,
         "wrong published omission geometry")

    seed = read_json("seed-exact", SEED_FILE_PIN)
    primary, records = {}, {}
    for entry in full:
        label = entry["label"]
        lo, hi = entry["indices"]
        row = read_json(label.replace("/", "-"), entry["receipt_sha256"])
        need((row["phase"], row["key"]) == (9, [1, 17]), f"wrong window at {label}")
        if label == "initial":
            p = row["verified_factor_subwindow"]
            need(row["block31_sha256"] == STOCK_PIN and [lo, hi] == [0, p["addresses"]]
                 and (p["first"], p["step"], p["last"]) == (FIRST, STEP, FIRST + STEP * (hi - 1))
                 and p["gcd"] == 1 and p["product_sha256"] == INITIAL_PRODUCT_PIN
                 and "product_hex" not in p, "unexpected initial receipt format")
            need((seed["phase"], seed["key"], seed["block"], seed["interval"], seed["gcd"])
                 == (row["phase"], row["key"], 31, [lo, hi], p["gcd"]),
                 "seed does not match the published initial interval")
            seed_hex = seed["residue_hex"]
            seed_value = hex_nat(seed_hex)
            canonical = format(seed_value, "x")
            need(seed_hex == canonical and seed_value < modulus, "noncanonical or unreduced seed")
            need(sha256(canonical.encode("ascii")).hexdigest() == seed["residue_sha256"]
                 == p["product_sha256"], "seed differs from the published residue commitment")
            continue
        if label == "far-end":
            need(row["block_sha256"] == STOCK_PIN, "wrong far-end stock")
            first, last = row["factor_first"], row["factor_last"]
            data = row
            plan, number = 4, 0
        else:
            name, idx = label.split("/")
            plan, number = PLAN[name], int(idx)
            need(row["block31_sha256"] == STOCK_PIN and row["tile"] == number,
                 f"wrong stock or tile identity at {label}")
            first, last = row["first"], row["last"]
            data = row["primary"]
        need(row["block"] == 31 and row["indices"] == [lo, hi]
             and row["addresses"] == hi - lo and row["step"] == STEP
             and (first, last) == (FIRST + STEP * lo, FIRST + STEP * (hi - 1)),
             f"wrong progression shape at {label}")
        primary[label] = (plan, number, lo, hi, residue(data, modulus))
        records[label] = row
    short = records[SHORT]
    quarters = short["quarters"]
    need([r["index_mod4"] for r in quarters] == list(range(4)), "wrong shortened retile identities")
    new_six = prod(primary[f"close/{i}"][-1] for i in range(6)) % modulus
    new_five = prod(primary[f"close/{i}"][-1] for i in range(5)) % modulus
    for value, sheet in ((new_six, fold), (new_five, omit)):
        need(sha256(format(value, "x").encode()).hexdigest() == sheet["new_product_sha256"],
             "new tile fold disagrees with its published numeric digest")
    return modulus, full[0]["indices"][1], seed_value, primary, short, quarters, new_six, new_five


def emit():
    modulus, initial_stop, seed_value, primary, short, quarters, new_six, new_five = read_rows()

    def row(label):
        plan, number, lo, hi, value = primary[label]
        return f"  ⟨⟨{plan}, {number}, {lo}, {hi}⟩, 0x{value:x}⟩"

    a, b = short["indices"]
    print("-- Generated by export.py from hash-pinned compact receipts only.")
    print("import D13J9\n\nnamespace D13Block31Closure\n\nopen SmallerFactor\n")
    print(f"def modulus : Nat := 0x{modulus:x}")
    print(f"def initialClip : ClipLedger.Clip := ⟨0, 0, 0, {initial_stop}⟩")
    print(f"def seedResidue : Nat := 0x{seed_value:x}")
    print(f"def initialProductSha256 : String := \"{INITIAL_PRODUCT_PIN}\"")
    print(f"def gapLo : Nat := {a}\ndef gapHi : Nat := {b}")
    print("def beforeShort : List Receipt := [\n" + ",\n".join(map(row, LABELS[1:-2])) + "\n]")
    print("def shortened : Receipt :=\n" + row(SHORT))
    print("def farEnd : Receipt :=\n" + row("far-end"))
    print("def shortQuarterResidues : List Nat := [\n" +
          ",\n".join(f"  0x{residue(r, modulus):x}" for r in quarters) + "\n]")
    print(f"def shortQuarterCounts : List Nat := {list(r['addresses'] for r in quarters)}")
    print(f"def shortGroups : Nat := {short['primary']['groups']}")
    print(f"def shortTail : Nat := {short['primary']['tail']}")
    print(f"def expectedNewSix : Nat := 0x{new_six:x}")
    print(f"def expectedNewFive : Nat := 0x{new_five:x}")
    known = prod(r[-1] for r in primary.values()) % modulus
    without_short = prod(r[-1] for label, r in primary.items() if label != SHORT) % modulus
    print(f"def expectedKnown : Nat := 0x{known:x}")
    print(f"def expectedKnownOmitted : Nat := 0x{without_short:x}")
    print(f"def expectedFull : Nat := 0x{seed_value * known % modulus:x}")
    print(f"def expectedFullOmitted : Nat := 0x{seed_value * without_short % modulus:x}")
    print("\nend D13Block31Closure")


if __name__ == "__main__":
    emit()
