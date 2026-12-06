#!/usr/bin/env python3
"""Decode pinned arithmetic metadata without executing source scripts or tiles."""
from hashlib import sha256
from json import loads
from pathlib import Path

PIN = {
    "scope": "461e32f9a5433f6ad75f6c8b3988419414116877a7d1f10f1c14494b1f819c6e",
    "bounds": "3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec",
    "arithmetic": "92a27a16c98a890324fc1fb7537c0d8356c547b98771676234fa2436f32fffb0",
}


def load(name):
    raw = (Path(__file__).resolve().parent / "inputs" / f"{name}.json").read_bytes()
    if sha256(raw).hexdigest() != PIN[name]:
        raise ValueError(f"bad compact metadata hash: {name}")
    return loads(raw)


def emit():
    scope, bounds, arithmetic = (load(name) for name in ("scope", "bounds", "arithmetic"))
    if any(obj["phase"] != 9 or obj["key"] != [1, 17] for obj in (scope, bounds, arithmetic)):
        raise ValueError("wrong signed key")
    if scope["block"] != 33 or scope["u_signed_inclusive"] != bounds["u_signed_inclusive"]:
        raise ValueError("wrong signed bounds")
    if any(obj["F"] != scope["F"] or obj["e_inclusive"] != scope["e_inclusive"]
           for obj in (bounds, arithmetic)):
        raise ValueError("wrong physical exponent box")
    first, stride, length = arithmetic["u_native"]
    if [first, first + stride * (length - 1)] != scope["u_signed_inclusive"]:
        raise ValueError("wrong signed phase interval")
    hull = bounds["factor_intervals"]["33"]
    print("-- Generated only from the pinned compact arithmetic metadata.\n"
          "import D13J9\n\nnamespace D13Block33\n")
    names = {
        "sourceScale": scope["F"], "sourcePhysicalLo": scope["e_inclusive"][0],
        "sourcePhysicalHi": scope["e_inclusive"][1],
        "sourceRawLo": bounds["u_raw_inclusive"][0], "sourceRawHi": bounds["u_raw_inclusive"][1],
        "sourcePivotResidue": bounds["block31_residue"], "sourcePivotStride": bounds["block31_step"],
        "signedLo": first, "signedHi": scope["u_signed_inclusive"][1],
        "nativeStride": stride, "nativeCount": length, "nativeResidue": bounds["u_residue"],
        "oldPivotFloor": bounds["block31_floor"], "cofactorFloor": scope["cofactor_lower"],
        "cofactorResidue": scope["cofactor_residue"], "cofactorStride": scope["cofactor_stride"],
        "hullLo": hull["first"], "hullHi": hull["last"], "outerStride": hull["step"],
        "oldCount": scope["old_hull_count"], "publishedTotal": scope["lane_total"],
        "publishedRemoved": scope["removed"], "wrongPhaseExponent": scope["exact_quotient_control"]["e"],
    }
    for name, value in names.items():
        print(f"def {name} : Nat := {value}")
    print(f"def gates17 : List Nat := {arithmetic['gates17']}")
    print(f"def gates19 : List Nat := {arithmetic['gates19']}")
    rows = scope["lanes"]
    tags = [f"r{row['x_mod17']}" for row in rows]
    print("\ninductive Lane where\n  | " + " | ".join(tags) + "\n  deriving DecidableEq")
    print("\ndef lanes : List Lane := [" + ", ".join(f".{tag}" for tag in tags) + "]")
    print("\nstructure LaneRow where\n  gate : Nat\n  residue : Nat\n  step : Nat\n"
          "  first : Nat\n  last : Nat\n  count : Nat\n  cofactorUpper : Nat\n")
    print("def row : Lane → LaneRow")
    for tag, item in zip(tags, rows):
        cols = ("x_mod17", "residue", "step", "first", "last", "count", "cofactor_upper")
        print(f"  | .{tag} => ⟨" + ", ".join(str(item[key]) for key in cols) + "⟩")
    print("\nend D13Block33")


if __name__ == "__main__":
    emit()
