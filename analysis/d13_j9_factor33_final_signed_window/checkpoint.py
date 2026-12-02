#!/usr/bin/env python3
"""Complete the one remaining authenticated block-33 lane interval."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd
from pathlib import Path
from runpy import run_path
from time import monotonic_ns
from types import SimpleNamespace

START_NS = monotonic_ns()
COUNT = 1
MANIFEST = "e84b320e206d37ff2699b9939e70e6b4aa264d2593f3469fdfac67a969a8d248"
PIN = {
    "checkpoint.py": "dd5a65157bf7c39fd6fa14f3c115b26bd30e84d905e6ce08e0303c2d8b641f58",
    "fold.json": "55197cba26a00dc4e628b0e29f8d565f86c0288072d7a2ecb63a07c46a0bcb14",
    "plan.json": "97f386d87d7c11e23f8d186b134cfbe64c7f1f4604b56ab9d7212ad8318e9950",
    "measurements.json": "2ed2d57c5ed20710f1f80b05394da8dbadddc2652f7dce16120fb7e63589e49c",
    "cursor.json": "21dc4dae8a2a8c768106bdbd9822e05208e2c4c52b0673049d4124ce7fa56dc3",
}
CURSOR = dict(x_mod17=14, index=1275068416, round_robin_slot=7)


def need(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return (dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def emit(value):
    print(canonical(value).decode(), end="", flush=True)


def plan(old, domain, carry):
    order = old.ORDER
    lanes = {lane["x_mod17"]: lane for lane in domain["lanes"]}
    need(tuple(lanes) == order == (2, 13, 12, 5, 4, 15, 3, 14), "wrong original lane order")
    need(order[CURSOR["round_robin_slot"]] == 14, "wrong original rotation slot")
    lo, hi = CURSOR["index"], 1338978632
    for r, lane in lanes.items():
        entry = carry["lanes"][str(r)]
        count = lane["count"]
        need(entry["lane_count"] == count, "wrong lane length")
        if r == 14:
            need(count == hi and entry["coverage"] == [[0,lo]]
                 and entry["gaps"] == [[lo,hi]], "wrong final lane gap")
        else:
            need(entry["coverage"] == [[0,count]] and entry["gaps"] == [], "unexpected other lane gap")
    lane = lanes[14]
    step = lane["step"]
    x, z = lane["first"] + lo*step, lane["first"] + (hi-1)*step
    need(hi-lo == 63910216 and 2*old.DEGREE <= hi-lo < old.WIDTH
         and x%17 == z%17 == 14 and z == lane["last"], "wrong final factor endpoints")
    slot = dict(tile=0, kind="round_robin", x_mod17=14, degree=old.DEGREE,
                indices=[lo,hi], addresses=hi-lo, first=x, last=z, step=step)
    return dict(phase=9,key=[1,17],block=33,degree=old.DEGREE,pinned_lane_order=order,
                slots=[slot],carry_covered=carry["covered_count"],carry_remaining=carry["remaining_addresses"],
                previous_fold_sha256=PIN["fold.json"],previous_manifest_sha256=MANIFEST,next_cursor=None)


def authenticate(args):
    manifest = (args.clipped / "SHA256SUMS").read_bytes()
    need(digest(manifest) == MANIFEST, "wrong immediate checkpoint manifest")
    manifest_pins = {}
    for line in manifest.decode().splitlines():
        sha, name = line.split("  ")
        need(name not in manifest_pins, "duplicate immediate checkpoint manifest entry")
        manifest_pins[name] = sha
    for name, sha in PIN.items():
        need(manifest_pins[name] == sha and digest((args.clipped / name).read_bytes()) == sha,
             f"wrong immediate checkpoint dependency {name}")

    predecessor = run_path(str(args.clipped / "checkpoint.py"))
    old, state = predecessor["authenticate"](args)
    module, base, projection, modulus, domain, _, product, _, old_plan = state
    runtime = old.run_batch.__globals__
    need(runtime is old.fold.__globals__ is old.inspect.__globals__, "wrong inherited runtime")
    need(predecessor["COUNT"] == runtime["COUNT"] == 32 and old.DEGREE == 8192
         and old.WIDTH == 8192**2 and old.CAP == 384 * 1024**2 and modulus.bit_length() == 4074
         and canonical(old_plan) == (args.clipped / "plan.json").read_bytes(), "wrong arithmetic configuration")

    paths = [args.clipped / f"tile-{i:02d}.json" for i in range(32)]
    for path in paths:
        raw = path.read_bytes()
        need(digest(raw) == manifest_pins[path.name], f"wrong immediate checkpoint receipt {path.name}")
        product = product * int(loads(raw)["primary"]["product_hex"], 16) % modulus
    carry = old.fold(paths, state)
    need(canonical(carry) == (args.clipped / "fold.json").read_bytes()
         and carry["covered_count"] == 10647918847 and carry["remaining_addresses"] == 63910216
         and carry["next_cursor"] == CURSOR and carry["covered_gcd"] == 1
         and carry["whole_branch_gcd"] is None, "wrong immediate checkpoint cumulative fold")
    need(gcd(product, modulus) == 1
         and digest(format(product, "x").encode()) == carry["covered_product_sha256"],
         "wrong immediate checkpoint numeric product")
    cursor = loads((args.clipped / "cursor.json").read_bytes())
    need(cursor == dict(sealed_prefix=32, next_cursor=CURSOR), "wrong authenticated cursor")
    measured = loads((args.clipped / "measurements.json").read_bytes())
    need(len(measured["seals"]) == 32 and len(measured["evaluations"]) == 160
         and measured["peak_engine_rss_kib"] == 141264, "wrong calibrated carry-in")
    longest = max(item["elapsed_tile_seconds"] for item in measured["seals"])
    need(0 < longest < 12, "unexpected calibrated tile maximum")

    new_plan = plan(old, domain, carry)
    # Rebind only the batch parameters of the pinned arithmetic and lease driver.
    runtime.update(COUNT=COUNT, START_NS=START_NS, PRIOR={**runtime["PRIOR"], "fold.json": PIN["fold.json"]})
    return old, (module, base, projection, modulus, domain, carry, product, longest, new_plan)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("plan", "run", "cursor"))
    for name in ("prior", "round24", "next32", "after3001", "last", "clipped"):
        parser.add_argument("--" + name, type=lambda p: Path(p).resolve(), required=True)
    parser.add_argument("--binary", type=lambda p: Path(p).resolve())
    parser.add_argument("--out", type=Path)
    parser.add_argument("--lease", type=int, default=900)
    args = parser.parse_args()
    need(0 < args.lease <= 900, "lease exceeds 900 seconds")
    old, state = authenticate(args)
    if args.mode == "plan":
        emit(state[-1])
    elif args.mode == "run":
        old.run_batch(args, state)
    else:
        prefix = old.verified_prefix(state, args.out)
        p = state[-1]
        emit(dict(sealed_prefix=prefix, next_cursor=p["slots"][prefix] if prefix < COUNT else p["next_cursor"]))
