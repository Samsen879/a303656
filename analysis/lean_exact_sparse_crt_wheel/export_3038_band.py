#!/usr/bin/env python3
"""Import one small native control from pinned bytes, without executing source scripts."""
from ast import Assign, Name, literal_eval, parse
from hashlib import sha256
from json import loads
from math import prod
from pathlib import Path
import sys

HEAD = "cb142b18c2ef21124aa16a7814f331f4ce094673"
MANIFEST = "94e04cacc62e468568293c9abf33e6c1e23f9aae8ac2ce5157d37a89c50080cc"
RECEIPT = "f211e4d1edda46e6a375e25cd65c1cea2729b64aa0620d2bacce49106450c0de"
ROUTE = "761cdef4dfa4e7b2aa87cbc3abd7eb87206a5da7aeb0465cde6451f08f035551"
WHEEL_SOURCE = "4a239447ac7763022f5ea7538649d15f205cdd84bb24fa105584a00a75209386"


def read(path, pin):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != pin:
        raise ValueError(f"wrong pinned bytes: {path}")
    return raw


def emit(checkpoint, inputs):
    manifest = read(checkpoint / "SHA256SUMS", MANIFEST)
    pins = {name: pin for pin, name in (line.split() for line in manifest.decode().splitlines())}
    if pins["receipt.json"] != RECEIPT:
        raise ValueError(f"wrong receipt at {HEAD}")
    receipt = loads(read(checkpoint / "receipt.json", RECEIPT))
    route = loads(read(inputs / "signed-route.json", ROUTE))
    source = parse(read(inputs / "singleton-replay.py", WHEEL_SOURCE).decode())
    selections = {}
    for stmt in source.body:
        if isinstance(stmt, Assign):
            for target in stmt.targets:
                if isinstance(target, Name) and target.id in {"LEFT", "RIGHT", "SECOND"}:
                    selections[target.id] = literal_eval(stmt.value)
    [window] = [w for w in receipt["windows"] if w["key"] == [951473, 1]]
    [row] = [b for b in window["bands"] if b["band"]["r"] == 58]
    band, control = row["band"], row["direct_control"]
    [index] = control["passing"]
    point = window["controls"]["pass_both"]
    if (point["index"], point["band_residue"]) != (index, band["r"]):
        raise ValueError("different published band control")
    gates = dict(route["gate_data"])
    modulus_left, modulus_right = (prod(selections[name]) for name in ("LEFT", "RIGHT"))
    definitions = {
        "first": band["first"], "last": row["last"], "bandCount": band["addresses"],
        "stride": receipt["stride"], "signedScale": receipt["E"], "s": window["key"][0],
        "bandTag": band["r"], "uLo": window["u_inclusive"][0], "uHi": window["u_inclusive"][1],
        "eLo": receipt["original_height"][0], "eHi": receipt["original_height"][1],
        "sign": window["e_phase"][0], "root3": window["e_phase"][1],
        "sampleLo": control["index_interval"][0], "sampleStop": control["index_interval"][1],
        "witnessIndex": index, "witnessU": point["u"], "witnessE": point["e"],
        "m": modulus_left, "q": modulus_right, "inv": pow(modulus_left, -1, modulus_right),
    }
    print("-- Generated only from pinned #3038 control metadata.")
    print("import SparseWheel\n\nnamespace Native3038")
    for name, value in definitions.items():
        print(f"def {name} : Nat := {value}")
    for name, selection in selections.items():
        table = ", ".join(f"({p}, {gates[p]})" for p in selection)
        print(f"def gate{name} : List (Nat × List Nat) := [{table}]")
    for key, table in [("17", receipt["mod17"]["allowed"]), *receipt["new_gates"].items()]:
        print(f"def gate{key} : List Nat := {table}")
    print(f"def expected : List Nat := {control['passing']}")
    print("end Native3038")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: export_3038_band.py CHECKPOINT_DIR PUBLIC_GATE_INPUTS")
    emit(Path(sys.argv[1]), Path(sys.argv[2]))
