#!/usr/bin/env python3
"""Stage the pinned literal native constants and bind the saved mixed control."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
import sys
from zipfile import ZipFile

CAPS_SHA = "0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"
STOCK_SHA = "2a180a5d7f91c7adfda6e75a5f76c9b4f38aeaf386200cd9d1a7c58d2bc329d1"
ANCHOR_SHA = "ee89362635326c260b76a894c75c7d6f677062e4d4c8ab2214717f7d018cad3d"
MIXED_CODE_SHA = "233f99a625f591e7f742f6304b6245c0c87a4733733f77f13960cabc82f215b6"
CHAIN = ("D13_fixed_U_mixed_p2p3_low_complete.zip",
         "D13_fixed_U_interpolated_phases.zip",
         "D13_fixed_U_mixed_and_phase49.zip", "verify_mixed_and_phase49.py")


def pinned(data, digest):
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"source SHA-256 mismatch against {digest}")
    return data


def nested(data, names):
    for name in names:
        with ZipFile(BytesIO(data)) as z:
            if z.namelist().count(name) != 1:
                raise ValueError(f"missing or duplicate pinned member {name}")
            data = z.read(name)
    return data


def main(caps, stock, stage):
    root = pinned(caps.read_bytes(),CAPS_SHA)
    mixed = pinned(nested(root,CHAIN),MIXED_CODE_SHA)
    stock_data = pinned(stock.read_bytes(),STOCK_SHA)
    stock_module = nested(stock_data,("StockData.lean",))
    anchor_bundle = pinned(nested(stock_data,("D13-original-signed-gaussian-witness.zip",)),ANCHOR_SHA)
    anchor_module = nested(anchor_bundle,("AnchorData.lean",))
    old = re.search(rb"^control_e=(\d+)$",mixed,re.MULTILINE)
    formal = re.search(rb"^def controlE : Nat := (\d+)$",stock_module,re.MULTILINE)
    if not old or not formal or old[1] != formal[1]:
        raise ValueError("archived mixed control differs from the pinned Lean literal")
    (stage/"StockData.lean").write_bytes(stock_module)
    (stage/"AnchorData.lean").write_bytes(anchor_module)
    print("Pinned native literals and archived mixed-control identity checked")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("usage: python3 prepare.py ORDER_CAPS.zip STOCK_SPLIT.zip STAGE")
    main(*map(Path,sys.argv[1:]))
