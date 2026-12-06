#!/usr/bin/env python3
"""Continue the pinned 0b741ed9 result with 32 serial block-33 tiles."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from math import gcd
from pathlib import Path
from runpy import run_path
from time import monotonic_ns
from types import SimpleNamespace

START_NS = monotonic_ns()
COUNT = 32
MANIFEST = "d9095552ec28ea04550fb60fe85133b9e4548fc46fc74cd8de90fe723dd1d8e4"
PIN = {
    "checkpoint.py": "019948b2e4e9a5c5ef8144448036196215553f10dacb919e2788e72dbd8ece87",
    "fold.json": "0b741ed9c172a9dd857edbd64e39ec0bd503d3707199e3249e66de6565b2c222",
    "plan.json": "34e592fec3b63795709e8c50bbcb80a8b749e4e18ac099c7f272cad831e74a5e",
    "measurements.json": "fd421b64670205be80fde4096e0a0f963850573b13cbd18a17b1095fb174507d",
    "cursor.json": "e9da714a6843ecf96195fcf38d9dd86f7c9d14ea3c24e2e183a5b4dc192dd5da",
}
CURSOR = dict(x_mod17=3, index=738197504, round_robin_slot=6)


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
    offset = CURSOR["round_robin_slot"]
    lanes = {lane["x_mod17"]: lane for lane in domain["lanes"]}
    need(tuple(lanes) == order == (2, 13, 12, 5, 4, 15, 3, 14), "wrong original lane order")
    need(order[offset] == CURSOR["x_mod17"], "wrong original rotation slot")
    front = {}
    for r, lane in lanes.items():
        entry = carry["lanes"][str(r)]
        end = entry["coverage"][0][1]
        need(entry["coverage"] == [[0, end]] and entry["gaps"] == [[end, lane["count"]]],
             "nonprefix carry coverage")
        front[r] = end
    need(front[CURSOR["x_mod17"]] == CURSOR["index"], "wrong first index")
    slots = []
    for i in range(COUNT):
        r = order[(offset + i) % len(order)]
        lane = lanes[r]
        lo, hi = front[r], front[r] + old.WIDTH
        x = lane["first"] + lo * lane["step"]
        z = lane["first"] + (hi - 1) * lane["step"]
        need(hi <= lane["count"] and z <= lane["last"] and x % 17 == z % 17 == r,
             "tile outside its literal lane")
        slots.append(dict(tile=i, kind="round_robin", x_mod17=r, degree=old.DEGREE,
                          indices=[lo, hi], addresses=hi-lo, first=x, last=z, step=lane["step"]))
        front[r] = hi
    after = (offset + COUNT) % len(order)
    return dict(phase=9, key=[1, 17], block=33, degree=old.DEGREE, pinned_lane_order=order,
                slots=slots, carry_covered=carry["covered_count"],
                carry_remaining=carry["remaining_addresses"], previous_fold_sha256=PIN["fold.json"],
                previous_manifest_sha256=MANIFEST,
                next_cursor=dict(x_mod17=order[after], index=front[order[after]], round_robin_slot=after))


def authenticate(args):
    manifest = (args.after3001 / "SHA256SUMS").read_bytes()
    need(digest(manifest) == MANIFEST, "wrong after3001 manifest")
    manifest_pins = {}
    for line in manifest.decode().splitlines():
        sha, name = line.split("  ")
        need(name not in manifest_pins, "duplicate after3001 manifest entry")
        manifest_pins[name] = sha
    for name, sha in PIN.items():
        need(manifest_pins[name] == sha and digest((args.after3001 / name).read_bytes()) == sha,
             f"wrong after3001 dependency {name}")

    predecessor = run_path(str(args.after3001 / "checkpoint.py"))
    old, state = predecessor["authenticate"](args)
    module, base, projection, modulus, domain, _, product, _, old_plan = state
    runtime = old.run_batch.__globals__
    need(runtime is old.fold.__globals__ is old.inspect.__globals__, "wrong inherited runtime")
    need(predecessor["COUNT"] == runtime["COUNT"] == 32 and old.DEGREE == 8192
         and old.WIDTH == 8192**2 and old.CAP == 384 * 1024**2 and modulus.bit_length() == 4074
         and canonical(old_plan) == (args.after3001 / "plan.json").read_bytes(), "wrong arithmetic configuration")

    paths = [args.after3001 / f"tile-{i:02d}.json" for i in range(32)]
    for path in paths:
        raw = path.read_bytes()
        need(digest(raw) == manifest_pins[path.name], f"wrong after3001 receipt {path.name}")
        product = product * int(loads(raw)["primary"]["product_hex"], 16) % modulus
    carry = old.fold(paths, state)
    need(canonical(carry) == (args.after3001 / "fold.json").read_bytes()
         and carry["covered_count"] == 6375342080 and carry["remaining_addresses"] == 4336486983
         and carry["next_cursor"] == CURSOR and carry["covered_gcd"] == 1
         and carry["whole_branch_gcd"] is None, "wrong after3001 cumulative fold")
    need(gcd(product, modulus) == 1
         and digest(format(product, "x").encode()) == carry["covered_product_sha256"],
         "wrong after3001 numeric product")
    cursor = loads((args.after3001 / "cursor.json").read_bytes())
    need(cursor == dict(sealed_prefix=32, next_cursor=CURSOR), "wrong authenticated cursor")
    measured = loads((args.after3001 / "measurements.json").read_bytes())
    need(len(measured["seals"]) == 32 and len(measured["evaluations"]) == 160
         and measured["peak_engine_rss_kib"] == 141288, "wrong calibrated carry-in")
    longest = max(item["elapsed_tile_seconds"] for item in measured["seals"])
    need(0 < longest < 12, "unexpected calibrated tile maximum")

    new_plan = plan(old, domain, carry)
    # Rebind only the batch parameters of the pinned arithmetic and lease driver.
    runtime.update(COUNT=COUNT, START_NS=START_NS, PRIOR={**runtime["PRIOR"], "fold.json": PIN["fold.json"]})
    return old, (module, base, projection, modulus, domain, carry, product, longest, new_plan)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("plan", "run", "fold", "cursor"))
    for name in ("prior", "round24", "next32", "after3001"):
        parser.add_argument("--" + name, type=lambda p: Path(p).resolve(), required=True)
    parser.add_argument("--binary", type=lambda p: Path(p).resolve())
    parser.add_argument("--out", type=Path)
    parser.add_argument("--receipts", type=Path, nargs="*", default=[])
    parser.add_argument("--lease", type=int, default=900)
    args = parser.parse_args()
    need(0 < args.lease <= 900, "lease exceeds 900 seconds")
    old, state = authenticate(args)
    if args.mode == "plan":
        emit(state[-1])
    elif args.mode == "run":
        old.run_batch(args, state)
    elif args.mode == "fold":
        emit(old.fold(args.receipts, state))
    else:
        prefix = old.verified_prefix(state, args.out)
        p = state[-1]
        emit(dict(sealed_prefix=prefix, next_cursor=p["slots"][prefix] if prefix < COUNT else p["next_cursor"]))
