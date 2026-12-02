#!/usr/bin/env python3
"""Project only incidence and band IDs from the SHA-pinned public #3056 receipt."""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import sys

MANIFEST_SHA = "3cf0365bbd8fa82ee5d2789c0b5ca96d36c5a5c1a8108a51dfe6368c27544fc3"
RECEIPT_SHA = "cae6fbf6ea47a942eb281e49d618a11f338dae0d7094e0daaaa5e84c97c20487"


def pin(path, digest):
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"wrong immutable bytes: {path}")
    return data


def lean_list(values):
    if isinstance(values, (list, tuple)):
        return "[" + ", ".join(map(lean_list, values)) + "]"
    return str(values)


def emit(source):
    manifest = pin(source / "SHA256SUMS", MANIFEST_SHA).decode("ascii")
    if f"{RECEIPT_SHA}  receipt.json" not in manifest.splitlines():
        raise ValueError("wrong receipt pin")
    data = json.loads(pin(source / "receipt.json", RECEIPT_SHA))
    if data["key"] != [693617, 17]:
        raise ValueError("wrong native signed key")
    families = defaultdict(list)
    for row in data["bands"]:
        band = row["band"]
        oriented = tuple(tuple(entry["edge"]) for entry in band["orientations"])
        families[tuple(row["cover"]["blocks"]), oriented].append(band["r"])
    if len(families) != 2 or {c for c, _ in families} != {(29,), (29, 32)}:
        raise ValueError("wrong incidence families")
    print("-- Generated from the pinned #3056 receipt by extract_cover.py.")
    print("import StockHit\n\nnamespace StockHit.Native3056\n")
    for i, ((cover, edges), ids) in enumerate(sorted(families.items()), 1):
        print(f"def cover{i} : List Nat := {lean_list(cover)}")
        print(f"def ids{i} : List Nat := {lean_list(tuple(ids))}")
        print(f"def edges{i} : List Allocation := {lean_list(edges)}")
        print(f"def bands{i} : List Band := ids{i}.map (fun id => ⟨id,edges{i}⟩)\n")
    print("end StockHit.Native3056")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: extract_cover.py SOURCE_3056_DIR")
    emit(Path(sys.argv[1]))
