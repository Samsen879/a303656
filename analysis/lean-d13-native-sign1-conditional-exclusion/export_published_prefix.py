"""Regenerate the negative control from the bundled immutable public snapshots."""
from hashlib import sha256
import json
from pathlib import Path
import re


ROOT = Path(__file__).resolve().parent
PINS = json.loads((ROOT / "SOURCE-PINS.json").read_bytes())


def require(condition, label):
    if not condition:
        raise ValueError(label)


def read(kind):
    spec = PINS[kind]
    raw = (ROOT / "published" / spec["file"]).read_bytes()
    require(sha256(raw).hexdigest() == spec["sha256"], f"{kind}: wrong published SHA-256")
    return json.loads(raw)


def main():
    rank = read("rank")
    cert = read("certificate")
    key = [1, 1]
    rows = [row for row in rank["windows"] if row["key"] == key]
    require(rank["phase"] == cert["phase"] == 10 and cert["key"] == key and len(rows) == 1,
            "wrong signed window")
    row = rows[0]
    require(cert["cover"] == row["cover"] and row["cover"]["blocks"] == [31],
            "changed published stock selection")
    prefix, whole = cert["verified_clips"], row["clips"]
    require(0 < prefix < whole == cert["whole_clips"] and cert["sealed_ranges"] == [[0, prefix]]
            and cert["whole_missing_ranges"] == [[prefix, whole]]
            and cert["whole_gcd"] is None and cert["whole_status"] == "open"
            and cert["omitted_control_clip"] is None, "expected a genuine open prefix")
    value = cert["covered_product"]
    require(re.fullmatch(r"[1-9a-f][0-9a-f]*", value) and cert["covered_product_gcd"] == "1",
            "bad covered residue or reported covered gcd")
    first, step, size = row["native"]
    print("-- Generated from the pinned published #2852 rank and prefix certificate.")
    print("namespace PublishedD13\n")
    for name, number in [("firstU", first), ("stepU", step), ("nativeSize", size),
                         ("clipWidth", row["clip_width"]), ("prefixEnd", prefix),
                         ("wholeEnd", whole), ("coveredGcd", 1)]:
        print(f"def {name} : Nat := {number}")
    print(f"def coveredProduct : Nat := 0x{value}")
    print("def wholeGcd : Option Nat := none\n")
    print("end PublishedD13")


if __name__ == "__main__":
    main()
