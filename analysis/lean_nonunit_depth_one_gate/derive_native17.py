#!/usr/bin/env python3
"""Optional provenance replay. Reconstruct the pinned receiver only."""
from hashlib import sha256
from json import loads
from pathlib import Path
from runpy import run_path
import sys

PINS = (
    "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957",
    "811620391e0a8e869732f40bab56aae7f8cf370c6353854cf6a1496e5d036fb7",
    "12ac5d2777da5790eebffa5285f259fdb5195f59add5de3f46ddb24189776c2b",
    "134f162acf95d5c49965e660b6572d28d0d2622a5036bb558fc0388a01523e29",
)


def pinned(path, expected):
    raw = path.read_bytes()
    if sha256(raw).hexdigest() != expected:
        raise ValueError(f"wrong pinned bytes: {path}")
    return raw


def emit(inputs, scope, receiver, receipt):
    archive = inputs / "order-caps.zip"
    parts = [pinned(p, pin) for p, pin in zip((archive, scope, receiver, receipt), PINS)]
    data = loads(parts[-1])
    g, H, N, A, sigma, tags = run_path(str(receiver))["receiver"](inputs, run_path(str(scope)))
    C = sigma + 52*A
    if (tags != data["receiver_tags"]
            or sha256(format(N, "x").encode()).hexdigest() != data["original_N_sha256"]
            or N % 4913 != 289 or C % 4913 != 289):
        raise ValueError("wrong receiver or exact depth-one normalization")
    normal = (g*(N//289) % 17, 13*H % 17, sigma % 17, (C//289) % 17)
    print("-- Generated from the pinned receiver and #3044 projected controls.")
    print("import DepthOne\n\nnamespace Native17\nopen ReceiverTable\n")
    print("def receiver : Receiver := ⟨" + ", ".join(map(str, normal)) + "⟩")
    print(f"def nMod17Cubed : Int := {N%4913}")
    print(f"def upperMod17Cubed : Int := {C%4913}")
    for i, key in enumerate(([693617, 1], [279089, 17]), 1):
        [row] = [w for w in data["windows"] if w["key"] == key]
        sample = row["controls"]["pass_both"]
        E, u = row["E"], sample["u"]
        if E*u != sample["e"] or E % 17 != 0 or E % 289 == 0 or u % 17 == 0:
            raise ValueError(f"wrong native depth or product coordinate: {key}")
        w = (E//17)*u
        inverse = pow(w, -1, 17)
        for name, value in (("E", E), ("u", u), ("e", sample["e"]), ("inv", inverse),
                            ("recordedRemainder", sample["N_mod_e"])):
            print(f"def {name}{i} : Int := {value}")
        print(f"def expectedPair{i} : Int × Int := ({sample['mod17'][0]}, {sample['mod17'][1]})")
        print(f"def expectedTable{i} : List Int := {row['mod17_allowed']}")
    print("end Native17")


if __name__ == "__main__":
    if len(sys.argv) != 5:
        raise SystemExit("usage: derive_native17.py ORDER_CAPS_DIR SCOPE_REPLAY RECEIVER_REPLAY RECEIPT_3044")
    emit(*map(Path, sys.argv[1:]))
