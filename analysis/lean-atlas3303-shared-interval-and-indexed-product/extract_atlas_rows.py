#!/usr/bin/env python3
"""Extract only the named residue-62017 components of the pinned atlas."""
import argparse
import hashlib
import json
from pathlib import Path

ATLAS_SHA = "5e189dc38853bc299f562b6e804bddefd78a7acd8afad1e23ecc7e8b60474e99"
SOURCE_SHA = "04534d344c217d195b61535a768e7f7de2c750a2ad05261ac1a025be6ea7d93b"
KEYS = [(1649,17),(55969,1),(74593,17)]
D, R = 279072, 62017
F = 44207255603145529268429377537
B = 296728550909
EL = 6052340913597920775225260228174851431103096879347420921089
EU = 6182504721181719864649965336131991909024182184542026695705


def require(x, label):
    if not x:
        raise ValueError(label)


def pinned(path, digest):
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == digest, f"wrong SHA-256 for {path}")
    return json.loads(raw)


def join(*spans):
    lo = max(s[0] for s in spans)
    hi = min(s[1] for s in spans)
    return (lo,hi) if lo <= hi else None


def show(w):
    return f"⟨{w[0]}, {w[1]}⟩"


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("atlas",type=Path)
    ap.add_argument("--source-scalars",type=Path)
    args = ap.parse_args()
    atlas = pinned(args.atlas,ATLAS_SHA)
    if args.source_scalars is not None:
        # Only global scalars are read from the old receipt.
        source = pinned(args.source_scalars,SOURCE_SHA)
        require((source["source_floor"],source["original_denominator"],source["original_height"])
                == (B,F,[EL,EU]), "wrong common physical metadata")
    triple = atlas["triple_control"]
    require(list(map(tuple,triple["keys"])) == KEYS and triple["residue"] == R
            and atlas["receiver"] == 1694572635 and atlas["j"] == 1, "wrong named atlas cohort")
    rows = {tuple(k):v for k,v in atlas["by_key"] if tuple(k) in KEYS}
    require(set(rows) == set(KEYS), "missing exact named row")
    spans = {k: {s:rows[k][s][str(R)] for s in ("before","after")} for k in KEYS}
    require(all(a <= b and a%D == b%D == R for row in spans.values()
                for parts in row.values() for a,b in parts), "wrong named residue or endpoints")
    comps = [spans[k]["after"] for k in KEYS]
    shared = sorted(v for a in comps[0] for b in comps[1] for c in comps[2]
                    if (v:=join(a,b,c)) is not None)
    require(list(map(list,shared)) == triple["fresh"] and len(shared) == 1, "wrong intersection")
    a,b = shared[0]
    require((b-a)//D+1 == triple["terms"] and a == triple["prior_unit"][1]+D
            and comps[1][-1] == triple["same_class_far"] and b < comps[1][-1][0],
            "wrong first, last, count or separated component")

    print("import PartnerWindow\n\nnamespace AtlasRows3303\n")
    print("open PartnerWindow\n")
    for name,value in (("period",D),("residue",R),("factorFloor",B),("denominator",F),
                       ("physicalLo",EL),("physicalHi",EU)):
        print(f"def {name} : Int := {value}")
    print(f"def shared : Bounds := {show(shared[0])}")
    print(f"def priorUnit : Bounds := {show(triple['prior_unit'])}")
    print(f"def terms : Nat := {triple['terms']}")
    for k in KEYS:
        for side in ("before","after"):
            vs = ", ".join(map(show,spans[k][side]))
            print(f"def {side}_{k[0]}_{k[1]} : List Bounds := [{vs}]")
    print("\nend AtlasRows3303")


if __name__ == "__main__":
    main()
