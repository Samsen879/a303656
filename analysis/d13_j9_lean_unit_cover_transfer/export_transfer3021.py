#!/usr/bin/env python3
"""Import two pinned signed projection rows and their literal old cover geometry."""
from hashlib import sha256
from json import loads
from lzma import decompress
from pathlib import Path
import sys

HEAD = "afce35094cbf8d84491ebf1eda56d9ed6b516f84"
MANIFEST = "663813c3a0fdc989a7b1420e8ddc6fc423985bc0561635718ea21b37b4cb4ba1"
SCOPE = "0e4aabeae3d58042fdd08a97a90a2c5b8c4ea68edf40ab12944a633838c373a1"
INPUTS = {
    "projection.xz": "c8acb8bc6d25649ef675b1440c2492b2682932b04f356320e848098dbe07c144",
    "stocks.json": "4cb1119d4a020b7610ef6ba7f856a23a6bff0769622f1d2ddfd2bd3b38822eaa",
    "handoff.json": "06d4d7c12beb249ae64c687eabfaa501b5a55bb66b1fbd0e8a681847c86f3e65",
    "signed-bounds.json": "3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec",
    "block30-fold.json": "0f96e242d239f9260adeeb20b594ff89efa262d5b597ccc5f29104e6dec55ce6",
    "block30-tail.json": "b445731e5bd79544d4c43b74311eac8edf7ae0e3e932329fd9bbfc8d7f5c8e0b",
    "block33-fold.json": "a0bb357eb751973d1b291b3f405669a180d9ecb7b478993f784d1f035cd7eb37",
    "block33-scope.json": "461e32f9a5433f6ad75f6c8b3988419414116877a7d1f10f1c14494b1f819c6e",
}


def need(ok, msg):
    if not ok:
        raise ValueError(msg)


def digest(raw):
    return sha256(raw).hexdigest()


def read(path, pin):
    raw = path.read_bytes()
    need(digest(raw) == pin, f"wrong pinned bytes: {path}")
    return raw


def extract(public, source):
    manifest = read(public / "SHA256SUMS", MANIFEST)
    pins = {n: h for h, n in (row.split() for row in manifest.decode("ascii").splitlines())}
    need(pins["scope.json"] == SCOPE, f"wrong scope manifest at {HEAD}")
    scope = loads(read(public / "scope.json", SCOPE))
    data = {name: read(source / name, pin) for name, pin in INPUTS.items()}
    raw = decompress(data.pop("projection.xz"))
    need(digest(raw) == "82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034",
         "wrong projection table")
    projection = loads(raw)
    data = {name: loads(value) for name, value in data.items()}
    handoff, bounds, lanes = (data[n] for n in ("handoff.json", "signed-bounds.json", "block33-scope.json"))
    F, B = handoff["denominator"], handoff["prime_floor"]
    need(handoff["receiver_U_tag"] == 1694572635 and handoff["phase"] == 9
         and handoff["key"] == [1, 17] and handoff["allocation_edges"] == [[30, 31], [31, 33]]
         and handoff["signed_bounds_sha256"] == INPUTS["signed-bounds.json"]
         and handoff["prime_floor_proof_sha256"] ==
             "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
         and scope["source_commit"] == "1a43c693f52966548e453250017e3fd3d3be2db7", "wrong source handoff")
    lo, hi = handoff["e_inclusive"]
    for record in (bounds, lanes):
        need((record["phase"], record["key"], record["F"], record["e_inclusive"]) ==
             (9, [1, 17], F, [lo, hi]), "wrong original geometry")
    stock = dict(data["stocks.json"])
    cover30 = bounds["factor_intervals"]["30"]
    for block in (30, 33):
        name = f"block{block}-fold.json"
        fold = data[name]
        need((fold["phase"], fold["key"], fold["whole_branch_gcd"]) == (9, [1, 17], 1)
             and handoff["blocks"][str(block)] ==
                 dict(covered=fold["covered_count"], gaps=[], whole_gcd=1, fold_sha256=INPUTS[name]),
             f"wrong previous block {block} unit certificate")

    tail = data["block30-tail.json"]
    fold30, fold33 = (data[n] for n in ("block30-fold.json", "block33-fold.json"))
    need(tail["block30_sha256"] == digest(stock[30].encode("ascii"))
         and tail["last"] == cover30["last"] and tail["indices"][-1] == cover30["count"]
         and fold30["coverage"] == [[0, cover30["count"]]] and fold30["gaps"] == []
         and fold30["interval_receipts"][-1]["receipt_sha256"] == INPUTS["block30-tail.json"],
         "block 30 no longer binds its stock and last point")
    need(set(fold33["lanes"]) == {str(row["x_mod17"]) for row in lanes["lanes"]}
         and all(fold33["lanes"][str(row["x_mod17"])]["coverage"] == [[0, row["count"]]]
                 and fold33["lanes"][str(row["x_mod17"])]["gaps"] == [] for row in lanes["lanes"]),
         "wrong old block 33 lanes")

    print("-- Generated from the two pinned #3021 rows and prior cover geometry.")
    print("import Lanes\n\nnamespace Transfer3021\nopen SmallerFactor")
    print(f"def sourceParams : Nat × Nat × Nat × Nat := ({F}, {B}, {lo}, {hi})")
    print(f"def cover30 : Progression := ⟨{cover30['first']}, {cover30['step']}, {cover30['count']}⟩")
    print(f"def end30 : Nat := {cover30['last']}")
    for block in (30, 33):
        print(f"def modulus{block} : Nat := 0x{stock[block]}")
    print(f"def phaseOneRoot : Nat := {projection['root']['1']}")
    for s, name in ((6529, "closed"), (55777, "adverse")):
        [window] = [w for w in projection["windows"] if (w["s"], w["phase"]) == (s, 1)]
        result = scope["controls"]["complete" if s == 6529 else "adversarial_open"]
        need(result["key"] == [s, 1] and result["before"] == window["counts"][8], "wrong selected control")
        lower, upper = window["physical"]
        residues = [r[0] for r in window["states"]]
        need(len(residues) == 112 == len(set(residues))
             and all(0 <= r < 323 for r in residues), "wrong selected band indices")
        print(f"def {name}Height : Nat × Nat := ({lower}, {upper})")
        print(f"def {name}Bands : List Nat := [" + ", ".join(map(str, residues)) + "]")
        if s == 55777:
            witness = result["projected_control"]
            need(witness["orientation"] == [29, 33] and witness["u"] % 323 in residues,
                 "wrong projected orientation control")
            print(f"def adverseU : Nat := {witness['u']}")
            print(f"def adverseE : Nat := {witness['e']}")
    print("end Transfer3021")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: export_transfer3021.py PINNED_3021_DIR PUBLIC_INPUTS")
    extract(Path(sys.argv[1]), Path(sys.argv[2]))
