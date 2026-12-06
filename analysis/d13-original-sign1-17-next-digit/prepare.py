#!/usr/bin/env python3
"""Stage only the pinned literal modules and the previous local-gate proof."""
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import sys
from zipfile import ZipFile

PINS = json.loads(Path(__file__).with_name("SOURCE-PINS.json").read_text())


def pin(data, digest, what):
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"SHA-256 mismatch: {what}")
    return data


def member(data, name):
    with ZipFile(BytesIO(data)) as archive:
        if archive.namelist().count(name) != 1:
            raise ValueError(f"missing or duplicate pinned archive member: {name}")
        return archive.read(name)


def main(stock, prestock, stage):
    a = PINS["archives"]
    m = PINS["modules"]
    raw = pin(stock.read_bytes(),a["stock_split"],"stock split")
    anchor = pin(member(raw,"D13-original-signed-gaussian-witness.zip"),
                 a["gaussian"],"signed Gaussian")
    prior = pin(prestock.read_bytes(),a["prestock"],"pre-stock eligibility")
    modules = {
        "AnchorData.lean": member(anchor,"AnchorData.lean"),
        "StockData.lean": member(raw,"StockData.lean"),
        "Marked17.lean": member(prior,"D13-original-sign1-prestock-eligibility/Marked17.lean"),
    }
    for name, data in modules.items():
        (stage/name).write_bytes(pin(data,m[name],name))
    print("Pinned native literal modules and pre-stock gate verified")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        raise SystemExit("usage: python3 prepare.py STOCK_SPLIT.zip PRESTOCK.zip STAGE")
    main(*map(Path,sys.argv[1:]))
