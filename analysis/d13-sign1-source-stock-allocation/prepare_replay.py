#!/usr/bin/env python3
"""Stage the exact upstream Lean sources with one shared RouteKernel."""
from hashlib import sha256
from pathlib import Path
from json import loads
import sys

PINS = loads(Path(__file__).with_name("UPSTREAM-SOURCE.json").read_text())


def pin(data, digest, label):
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"pinned source SHA-256 mismatch: {label}")
    return data


def read_sources(key, directory):
    out = {}
    for path, digest in PINS[key].items():
        rel = Path(path)
        if rel.is_absolute() or ".." in rel.parts:
            raise ValueError(f"invalid dependency path: {path}")
        out[rel.name] = pin((directory / rel).read_bytes(), digest, path)
    return out


def segment(source, start, stop):
    left = source.index(start)
    right = source.index(stop,left)
    return source[left:right].strip()


def main(stock, floors, gaussian, output):
    staged = read_sources("floors", floors)
    route_stock = staged.pop("StockData.lean")
    staged.update(read_sources("stock", stock))
    if staged["StockData.lean"] != route_stock:
        raise ValueError("route and stock stock-data sources differ")
    staged.update(read_sources("gaussian", gaussian))
    gates = staged.pop("GateTable.lean")
    route = staged["RouteKernel.lean"]
    pairs = [(b"structure Gate",b"structure Route",b"def gatesAt"),
             (b"def gatesAt",b"def routeAt",b"end RouteKernel")]
    for start, stop, old_stop in pairs:
        if segment(route,start,stop) != segment(gates,start,old_stop):
            raise ValueError("shared gate declarations differ")
    kernel = staged["Kernel.lean"]
    if kernel.count(b"import GateTable\n") != 1:
        raise ValueError("unexpected archived gate import")
    staged["Kernel.lean"] = kernel.replace(b"import GateTable\n",b"import RouteKernel\n")
    for name, data in staged.items():
        (output / name).write_bytes(data)
    print("Pinned upstream sources checked, including identical stock data and common gate definitions")


if __name__ == "__main__":
    main(*map(Path,sys.argv[1:]))
