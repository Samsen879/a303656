#!/usr/bin/env python3
"""Continue the pinned 6b6df01 result with 32 serial block-33 tiles."""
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
MANIFEST = "778c5b213ef15e1c7bf2de8ef47fedac98047bf3861c6777d6b171598c90c602"
PIN = {
    "checkpoint.py": "f2d86dbefcf5fdf6a7d2597938799f318c03de8e08a17fd281be818720e49a64",
    "fold.json": "6b6df01b17252c0296811923c71f47d381481e26a07e9759f6461efd1042f941",
    "plan.json": "99d3f92dbb8d18d62762cf46f4b70ec7f350168f89d415ace6a8aa53d96fd1bb",
    "measurements.json": "232de2fdcedabb7692ebf2c054cd1cd1f3e0f3295361479513ea66265e1eb68e",
    "cursor.json": "e917d23f024c61a74770ecf9f99beabc9867ee35efdeec89301c79c457756aa6",
}
CURSOR = dict(x_mod17=3, index=1006632960, round_robin_slot=6)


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
    after = offset
    for i in range(COUNT):
        for _ in order:
            r = order[after]
            after = (after + 1) % len(order)
            if front[r] < lanes[r]["count"]:
                break
        else:
            raise ValueError("all lanes exhausted before this bounded checkpoint")
        lane = lanes[r]
        lo, hi = front[r], min(front[r] + old.WIDTH, lane["count"])
        x = lane["first"] + lo * lane["step"]
        z = lane["first"] + (hi - 1) * lane["step"]
        n = hi - lo
        need(2*old.DEGREE <= n <= old.WIDTH and z <= lane["last"] and x % 17 == z % 17 == r,
             "tile outside its literal lane")
        need((hi == lane["count"]) == (z == lane["last"]), "wrong lane-end seam")
        slots.append(dict(tile=i, kind="round_robin", x_mod17=r, degree=old.DEGREE,
                          indices=[lo, hi], addresses=n, first=x, last=z, step=lane["step"]))
        front[r] = hi
    live = [q for q in range(len(order))
            if front[order[(after+q) % len(order)]] < lanes[order[(after+q) % len(order)]]["count"]]
    need(live, "complete branch needs the full-coverage fold")
    after = (after + live[0]) % len(order)
    return dict(phase=9, key=[1, 17], block=33, degree=old.DEGREE, pinned_lane_order=order,
                slots=slots, carry_covered=carry["covered_count"],
                carry_remaining=carry["remaining_addresses"], previous_fold_sha256=PIN["fold.json"],
                previous_manifest_sha256=MANIFEST,
                next_cursor=dict(x_mod17=order[after], index=front[order[after]], round_robin_slot=after))


def authenticate(args):
    manifest = (args.last / "SHA256SUMS").read_bytes()
    need(digest(manifest) == MANIFEST, "wrong immediate checkpoint manifest")
    manifest_pins = {}
    for line in manifest.decode().splitlines():
        sha, name = line.split("  ")
        need(name not in manifest_pins, "duplicate immediate checkpoint manifest entry")
        manifest_pins[name] = sha
    for name, sha in PIN.items():
        need(manifest_pins[name] == sha and digest((args.last / name).read_bytes()) == sha,
             f"wrong immediate checkpoint dependency {name}")

    predecessor = run_path(str(args.last / "checkpoint.py"))
    old, state = predecessor["authenticate"](args)
    module, base, projection, modulus, domain, _, product, _, old_plan = state
    runtime = old.run_batch.__globals__
    need(runtime is old.fold.__globals__ is old.inspect.__globals__, "wrong inherited runtime")
    need(predecessor["COUNT"] == runtime["COUNT"] == 32 and old.DEGREE == 8192
         and old.WIDTH == 8192**2 and old.CAP == 384 * 1024**2 and modulus.bit_length() == 4074
         and canonical(old_plan) == (args.last / "plan.json").read_bytes(), "wrong arithmetic configuration")

    paths = [args.last / f"tile-{i:02d}.json" for i in range(32)]
    for path in paths:
        raw = path.read_bytes()
        need(digest(raw) == manifest_pins[path.name], f"wrong immediate checkpoint receipt {path.name}")
        product = product * int(loads(raw)["primary"]["product_hex"], 16) % modulus
    carry = old.fold(paths, state)
    need(canonical(carry) == (args.last / "fold.json").read_bytes()
         and carry["covered_count"] == 8522825728 and carry["remaining_addresses"] == 2189003335
         and carry["next_cursor"] == CURSOR and carry["covered_gcd"] == 1
         and carry["whole_branch_gcd"] is None, "wrong immediate checkpoint cumulative fold")
    need(gcd(product, modulus) == 1
         and digest(format(product, "x").encode()) == carry["covered_product_sha256"],
         "wrong immediate checkpoint numeric product")
    cursor = loads((args.last / "cursor.json").read_bytes())
    need(cursor == dict(sealed_prefix=32, next_cursor=CURSOR), "wrong authenticated cursor")
    measured = loads((args.last / "measurements.json").read_bytes())
    need(len(measured["seals"]) == 32 and len(measured["evaluations"]) == 160
         and measured["peak_engine_rss_kib"] == 141364, "wrong calibrated carry-in")
    longest = max(item["elapsed_tile_seconds"] for item in measured["seals"])
    need(0 < longest < 12, "unexpected calibrated tile maximum")

    new_plan = plan(old, domain, carry)
    # Rebind only the batch parameters of the pinned arithmetic and lease driver.
    runtime.update(COUNT=COUNT, START_NS=START_NS, PRIOR={**runtime["PRIOR"], "fold.json": PIN["fold.json"]})
    return old, (module, base, projection, modulus, domain, carry, product, longest, new_plan)


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("plan", "run", "fold", "cursor"))
    for name in ("prior", "round24", "next32", "after3001", "last"):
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
