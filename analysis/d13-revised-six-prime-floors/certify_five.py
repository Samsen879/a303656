#!/usr/bin/env python3
"""Bind and certify the five remaining archived reduced-block windows."""
from argparse import ArgumentParser
from math import gcd, prod
from pathlib import Path
import re

from certify_floor35 import PINS, ROOT, assignment, literal_eval, member, pin, require

LABELS = (29, 30, 31, 32, 33, 35)
MAX_DEPTH = 10
CHUNKS_PER_FILE = 8


def native_stock():
    lean = (ROOT / "Upstream" / "RouteData.lean").read_text()
    stocks = {int(label): int(modulus, 16)
              for label, modulus in re.findall(r"⟨(\d+), (0x[0-9a-f]+)⟩", lean)}
    require(tuple(stocks) == LABELS, "unexpected reduced-stock labels")
    order_line, = re.findall(r"^def orders : .* := (\[.*\])$", lean, re.MULTILINE)
    orders = dict(literal_eval(order_line))
    require(tuple(orders) == LABELS, "unexpected order labels")
    return stocks, orders


def floors():
    source = (ROOT / "FloorData.lean").read_text()
    names = ("inheritedFloor", "revisedFloor")
    return tuple(int(re.search(rf"^def {name} : Nat := (\d+)$", source, re.MULTILINE)[1])
                 for name in names)


def bind_ancestry(path):
    stocks, orders = native_stock()
    root = pin(path.read_bytes(), PINS["sha256"], path.name)
    sources = {name: pin(member(root, item["path"]), item["sha256"], name)
               for name, item in PINS["members"].items()}
    compact = literal_eval(sources["compact_stock"].decode())
    gcd_rows = assignment(sources["prime_source"], "gcd_rows")
    preceding = assignment(sources["prime_source"], "preceding")
    mixed = sources["mixed_source"]
    q = assignment(mixed, "q")
    p2, p3 = map(int, re.search(rb"^p2,p3=(\d+),(\d+)$", mixed, re.MULTILINE).groups())
    verify_rows = re.findall(rb"^(?:.*\"\"\"|)(29|30|31|32|33|35) \d+ \d+ [0-9a-f]{64}",
                             sources["mixed_caps"], re.MULTILINE)
    require(tuple(map(int, verify_rows)) == LABELS * 2, "missing two archived size tables")
    require(assignment(sources["fast_phases"], "cutoff") + 1 == floors()[0],
            "inherited cutoff mismatch")
    require(tuple(row[0] for row in gcd_rows) == LABELS, "missing removal rows")
    for i, order, _, h in gcd_rows:
        base, exponent = compact[i]
        original = int(base, 16)**exponent
        intermediate, rest = divmod(original, preceding.get(i, 1) * h)
        require(rest == 0, f"inexact earlier removal for block {i}")
        factor = gcd(intermediate, q*p2*p3)
        require(intermediate//factor == stocks[i] and order == orders[i],
                f"reduced block or order identity mismatch at {i}")
        require(q*p2*p3 % factor == 0, f"bad mixed removal at {i}")
        print(f"archived reduced block {i} identity passed ({stocks[i].bit_length()} bits)")


def chunks(count):
    lo = 0
    while lo < count:
        depth = min(MAX_DEPTH, (count-lo).bit_length()-1)
        yield lo, depth
        lo += 2**depth


def exact_product(first, step, lo, size):
    return prod(first+step*k for k in range(lo,lo+size))


def window_header(label, first, count, step):
    return "\n".join([
        "import SixWindows",
        "",
        "namespace D13PrimeFloor",
        "set_option maxRecDepth 6500",
        "set_option maxHeartbeats 6500000",
        "",
        f"def window{label} : FloorWindow :=",
        f"  ⟨NativeD13.stock[{LABELS.index(label)}]'(by decide +kernel), {step}, {first}, {count}⟩",
        "",
        f"theorem window{label}_valid : window{label}.Valid := by decide +kernel",
        f"theorem window{label}_label : window{label}.block.id = {label} := by decide +kernel",
        "",
        "end D13PrimeFloor",
        "",
    ])


def emit(label, target):
    stocks, orders = native_stock()
    m, step = stocks[label], orders[label]
    baseline, revised = floors()
    first = 1+step*((baseline+step-2)//step)
    count = (revised-1-first)//step+1
    require(baseline <= first < baseline+step and first%step == 1 and count > 0,
            f"incorrect progression start for block {label}")
    require(first+step*(count-1) < revised <= first+step*count,
            f"incorrect progression endpoint for block {label}")
    division = list(chunks(count))
    batches = [division[i:i+CHUNKS_PER_FILE] for i in range(0,len(division),CHUNKS_PER_FILE)]
    target.mkdir(parents=True, exist_ok=True)
    (target / f"Window{label}.lean").write_text(window_header(label, first, count, step))
    header = f"Block{label}Part"
    w = f"window{label}"
    for i in reversed(range(len(batches))):
        dependency = f"{header}{i+1}" if i+1 < len(batches) else f"Window{label}"
        lines = [f"import {dependency}", "", "namespace D13PrimeFloor",
                 "set_option maxRecDepth 6500", "set_option maxHeartbeats 6500000", ""]
        for lo, depth in reversed(batches[i]):
            size = 2**depth
            hi = lo+size
            product = exact_product(first, step, lo, size) % m
            inverse = pow(product,-1,m)
            require(product*inverse%m == 1, f"invalid inverse for {label} at {lo}")
            tail = f"block{label}From{hi}" if hi < count else ".done _"
            lines.extend([
                f"theorem block{label}From{lo} :",
                f"    PowerCover {w}.block.modulus {w}.first {w}.step {lo} {w}.count := by",
                f"  exact .chunk (depth := {depth}) (inverse := {hex(inverse)})",
                f"    (by decide +kernel) ({tail})",
                "",
            ])
        if i == 0:
            lines.extend([
                f"theorem floor{label}_checked :",
                f"    ∀ p, PrimewiseOrder.IsPrime p → p ∣ {w}.block.modulus →",
                "      inheritedFloor ≤ p → revisedFloor ≤ p :=",
                f"  floor_of_power_cover window{label}_valid block{label}From0",
                "",
            ])
        lines.extend(["end D13PrimeFloor",""])
        (target / f"{header}{i}.lean").write_text("\n".join(lines))
    print(f"{label}: first={first} count={count} last={first+step*(count-1)} first_uncovered={first+step*count}", flush=True)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    check = sub.add_parser("bind-ancestry")
    check.add_argument("archive", type=Path)
    generate = sub.add_parser("generate")
    generate.add_argument("directory", type=Path)
    generate.add_argument("labels", nargs="+", type=int, choices=LABELS[:-1])
    args = parser.parse_args()
    if args.action == "bind-ancestry":
        bind_ancestry(args.archive)
    else:
        for label in args.labels:
            emit(label,args.directory)
