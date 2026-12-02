#!/usr/bin/env python3
"""Plan, run or merge exact resumable D13 fixed-U j=11 window certificates."""
import argparse
from collections import Counter
from hashlib import sha256
from io import BytesIO
import json
from math import gcd, prod
import os
from pathlib import Path
import resource
import signal
import struct
import sys
from tempfile import NamedTemporaryFile
from time import monotonic
from zipfile import ZipFile

BUDGET_PIN = "0acab91312e4fb7a5622a459c51ac16b94ededa2d67779c8326d502444733008"
RANK_PIN = "5c5c56c0a47667ddd36ce32460e1443bd13d1fdfb87d5799c6b85bac73c1f7f2"
MAIN_PIN = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
F = 44207255603145529268429377537
EL = 6052340913597920775225260228174851431103096879347420921089
EU = 6182504721181719864649965336131991909024182184542026695705
STEP = 323323
NATIVE_STEP = 32 * 3**23
MAX_VISITS = 1 << 32
MAX_SPAN = 1 << 39
SCHEMA = "d13-fixed-u-qp3-j11-dual-v1"
ALREADY_COMPLETE = {(40801, 1), (1326817, 1)}


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(row):
    return (json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n").encode()


def read_json(raw):
    row = json.loads(raw)
    assert canonical(row) == raw
    return row


def hex_value(text):
    n = int(text, 16)
    assert n >= 0 and format(n, "x") == text
    return n


def hash_value(text):
    return isinstance(text, str) and len(text) == 64 and all(c in "0123456789abcdef" for c in text)


def pinned_budget(path):
    if path.is_dir():
        # Published Git tree contains the exact rank receipt and driver bytes
        # that the sealed archive provided. Preserve its provenance in the plan.
        audited = (path / "exact.json").read_bytes()
        source = (path / "verify_j11_budget.py").read_bytes()
    else:
        raw = path.read_bytes()
        assert digest(raw) == BUDGET_PIN, "budget archive pin"
        with ZipFile(BytesIO(raw)) as archive:
            audited = archive.read("exact.json")
            source = archive.read("verify_j11_budget.py")
    assert digest(source) == "d608a6eb21adf7ea06e57a0210100645d3eda3ad0ee31db0eb434ed143a73d90", "budget driver pin"
    assert digest(audited) == RANK_PIN
    rank = read_json(audited)
    windows = {tuple(row["key"]): row for row in rank["windows"]}
    assert len(windows) == 74
    return rank, windows, source


def native_setup(args, rank, source, seconds):
    # The inherited C++ reference shim reads its executable at argv[2].
    saved = sys.argv
    try:
        sys.argv = [saved[0], str(args.native), str(args.legacy.resolve())]
        kit = {"__name__": "sealed_j11_arithmetic"}
        exec(compile(source, "<pinned j11 budget>", "exec"), kit)
        g = kit["load_native"](args.native, str(getattr(args, "packed", "")),
                               str(getattr(args, "wheel", "")))
    finally:
        sys.argv = saved
    signal.alarm(seconds)
    assert (g["PHASE"], g["F"], g["EL"], g["EU"], g["ALIGNED"]) == (11, F, EL, EU, STEP)
    assert g["nonunit_control"]() == rank["nonsquare"]
    products = kit["support_data"](g)
    return kit, g, products


def parse_key(text):
    try:
        s, sign = (int(v) for v in text.split(":"))
    except ValueError as err:
        raise argparse.ArgumentTypeError("use S:SIGN") from err
    if s <= 0 or sign not in (1, 17):
        raise argparse.ArgumentTypeError("require S>0 and SIGN in {1,17}")
    return (s, sign)


def parse_shard(text):
    try:
        s, sign, first, stop = (int(v) for v in text.split(":"))
    except ValueError as err:
        raise argparse.ArgumentTypeError("use S:SIGN:FIRST:STOP") from err
    if s <= 0 or sign not in (1, 17) or not 0 <= first < stop:
        raise argparse.ArgumentTypeError("invalid half-open clip range")
    return (s, sign), first, stop


def stock_table(plan, rank):
    inventory = plan["stock"]
    assert len(inventory) == len(rank["residual_blocks"]) == 6
    stock = {}
    for (i, h), (ix, _, bits, sha) in zip(inventory, rank["residual_blocks"], strict=True):
        assert i == ix and digest(h.encode()) == sha
        stock[i] = hex_value(h)
        assert stock[i].bit_length() == bits
    r1 = prod(stock.values())
    assert all(gcd(m, r1 // m) == 1 for m in stock.values())
    return stock


def clip_geometry(row, clip):
    key = tuple(row["key"])
    width = row["clip_width"]
    a, b, n = row["native"]
    assert 0 <= clip < row["clips"]
    lo, hi = clip * width, min(n - 1, (clip + 1) * width - 1)
    assert 0 <= lo <= hi < n and hi - lo < MAX_SPAN
    u = [a + b * lo, a + b * hi]
    e = [F * key[0] * v for v in u]
    assert EL <= e[0] <= e[1] <= EU
    return [lo, hi], u, e


def window_modulus(row, stock):
    cover = row["cover"]
    chosen = cover["blocks"]
    assert chosen == sorted(set(chosen)) and chosen
    assert all(set(chosen).intersection(edge) for edge in cover["edges"])
    modulus = prod(stock[i] for i in chosen)
    assert modulus.bit_length() == cover["modulus_bits"]
    return modulus


def validate_plan(plan, rank, pinned_windows):
    assert set(plan) == {"schema", "main", "budget_sha256", "rank_sha256", "anchors",
                         "native_nonsquare", "stock", "windows"}
    assert (plan["schema"], plan["main"], plan["budget_sha256"], plan["rank_sha256"]) == (
        SCHEMA, MAIN_PIN, BUDGET_PIN, RANK_PIN)
    assert plan["anchors"] == rank["anchors"] and plan["native_nonsquare"] == rank["nonsquare"]
    stock = stock_table(plan, rank)
    keys = [tuple(row["key"]) for row in plan["windows"]]
    assert keys and keys == sorted(set(keys)) and not ALREADY_COMPLETE.intersection(keys)
    rows = {}
    for key, row in zip(keys, plan["windows"], strict=True):
        assert row == pinned_windows[key] and row["terminal_rank"] > 0
        a, b, n = row["native"]
        low, high = row["physical"]
        e_multiplier = F * key[0]
        assert (low, high) == ((EL + e_multiplier - 1) // e_multiplier, EU // e_multiplier)
        assert b == NATIVE_STEP and e_multiplier * a % 96 == key[1]
        assert a - b < low <= a <= a + b * (n - 1) <= high < a + b * n
        assert 0 < row["clip_width"] <= MAX_SPAN
        assert row["clips"] == (n + row["clip_width"] - 1) // row["clip_width"]
        window_modulus(row, stock)
        rows[key] = row
    return rows, stock


def validate_live(row, native_row, kit, g, products):
    h = g["prepare"](native_row)
    assert h["key"] == row["key"] and h["native"] == row["native"] and h["physical"] == row["physical"]
    assert h["after_prefix"] == row["visits"][0] and sum(h["stage"].values()) == row["ordinary_17_19"]
    assert kit["cover"](h, g, products) == row["cover"]
    count = len(h["starts"])
    width = min(MAX_SPAN, STEP * (MAX_VISITS // count))
    assert width == row["clip_width"]
    return h


def publish_once(path, raw):
    """Commit an entire immutable file with same-directory atomic no-replace."""
    if path.exists():
        assert path.read_bytes() == raw, f"conflicting immutable file at {path}"
        return
    with NamedTemporaryFile(dir=path.parent, prefix=".pending-", delete=False) as temporary:
        temp = Path(temporary.name)
        try:
            temporary.write(raw)
            temporary.flush()
            os.fsync(temporary.fileno())
            try:
                os.link(temp, path)
            except FileExistsError:
                assert path.read_bytes() == raw, f"conflicting immutable file at {path}"
            # Durable directory entry. Workers never glob the pending names.
            dir_fd = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(dir_fd)
            finally:
                os.close(dir_fd)
        finally:
            temp.unlink(missing_ok=True)


def atom_table(atoms, modulus):
    table = {}
    last = 0
    for t, count, text in atoms:
        v = hex_value(text)
        assert last < t < 64 and count > 0 and v < modulus
        table[t] = (count, v)
        last = t
    return table


def check_receipt(raw, plan_hash, rows, stock):
    frame = read_json(raw)
    assert set(frame) == {"receipt", "receipt_sha256"}
    rec = frame["receipt"]
    assert digest(canonical(rec)) == frame["receipt_sha256"], "clip self-hash"
    assert set(rec) == {"plan_sha256", "key", "clip", "index", "u", "e", "cover", "visits", "terminal",
                        "stream_bytes", "stream_sha256", "atom_sha256", "atoms", "product", "gcd"}
    assert rec["plan_sha256"] == plan_hash
    key = tuple(rec["key"])
    row = rows[key]
    assert [rec["index"], rec["u"], rec["e"]] == list(clip_geometry(row, rec["clip"]))
    modulus = window_modulus(row, stock)
    assert rec["cover"] == row["cover"]["blocks"]
    v, v4, v6, words = rec["visits"]
    n = rec["terminal"]
    assert 0 <= n <= v6 <= v4 <= v <= MAX_VISITS
    assert (v + 255) // 256 <= words <= v
    assert n <= row["terminal_rank"] and rec["stream_bytes"] == 9 * n
    astream, bstream = rec["stream_sha256"]
    assert hash_value(astream) and astream == bstream
    if n == 0:
        assert astream == digest(b"")
    aatom, batom = rec["atom_sha256"]
    assert aatom == batom == digest(canonical(rec["atoms"]))
    atoms = atom_table(rec["atoms"], modulus)
    max_masks = {t: z for t, _, _, _, z in row["masks"]}
    assert all(t in max_masks and m <= max_masks[t] for t, (m, _) in atoms.items())
    assert sum(m for m, _ in atoms.values()) == n
    product = prod(p for _, p in atoms.values()) % modulus
    assert product == hex_value(rec["product"]) and gcd(product, modulus) == hex_value(rec["gcd"])
    return (key, rec["clip"]), rec, atoms


def receipt_name(key, clip):
    return f"{key[0]}-{key[1]}-{clip:05d}.clip.json"


def make_plan(args, rank, pinned_windows, source):
    _, g, _ = native_setup(args, rank, source, 250)
    keys = sorted(set(args.window))
    assert len(keys) == len(args.window)
    plan = dict(schema=SCHEMA, main=MAIN_PIN, budget_sha256=BUDGET_PIN,
                rank_sha256=RANK_PIN, anchors=rank["anchors"], native_nonsquare=rank["nonsquare"],
                stock=[[i, format(m, "x")] for i, m in sorted(g["mods"].items())],
                windows=[pinned_windows[k] for k in keys])
    validate_plan(plan, rank, pinned_windows)
    publish_once(args.plan, canonical(plan))
    print("J11_BATCH_PLAN", digest(canonical(plan)),
          [(row["key"], row["clips"], row["cover"]["blocks"]) for row in plan["windows"]], flush=True)


def run_clip(args, plan_hash, key, row, clip, h, kit, g, modulus):
    index, u, e = clip_geometry(row, clip)
    lo, hi = index
    _, _, _, starts = kit["job"](h, lo, hi, g)
    v = g["counts_in"](starts, hi + 1, STEP)
    assert v <= MAX_VISITS
    ordered = [(p, h["gates"][p]) for p in row["order"]]
    baseline = g["packed_request"](h, lo, hi, starts).splitlines()
    a, b, _ = row["native"]
    assert baseline[1] == f'{a} {b} {g["R1"]}'
    baseline[1] = f"{a} {b} {modulus}"
    quotients = kit["request"]([(h, lo, hi, starts)], ordered, g, True, modulus)
    sa, A, ia, ma, ta = g["binary_result"](str(args.packed.resolve()), "\n".join(baseline) + "\n")
    sb, B, ib, mb, tb = g["binary_result"](str(args.wheel.resolve()), quotients)
    assert sa == sb and A == B and not ma, "dual stream or atom mismatch"
    shape, (ranks,) = kit["parse_ranks"](mb)
    assert shape == row["shape"] and ia[:3] == (v, sum(1 + ((hi - x) // STEP) // 256 for x in starts), len(sa)//9)
    assert ib[0] == 6 and ib[2] == ia[2] and ranks[0][0] == v and ranks[0][2] == ib[1]
    ((rank8, _, _), tags8), = kit["parse_terminal_ranks"](mb)
    assert rank8 == ia[2] and all(tags8[t] == (A[t][0] if t in A else 0) for t in tags8)
    observed = Counter()
    previous = {x % STEP: x - STEP for x in starts}
    for x, tag in struct.iter_unpack("<QB", sa):
        residue = x % STEP
        assert lo <= x <= hi and tag == h["tags"][x % 323]
        assert residue in previous and previous[residue] < x
        previous[residue] = x
        observed[tag] += 1
    assert observed == Counter({t: c for t, (c, _) in A.items()})
    atom_a = [[t, n, format(p, "x")] for t, (n, p) in sorted(A.items())]
    atom_b = [[t, n, format(p, "x")] for t, (n, p) in sorted(B.items())]
    p = prod(z for _, z in A.values()) % modulus
    rec = dict(plan_sha256=plan_hash, key=list(key), clip=clip, index=index, u=u, e=e,
               cover=row["cover"]["blocks"], visits=[v, ranks[0][1], ib[1], ia[1]], terminal=ia[2],
               stream_bytes=len(sa), stream_sha256=[digest(sa), digest(sb)], atoms=atom_a,
               atom_sha256=[digest(canonical(atom_a)), digest(canonical(atom_b))],
               product=format(p, "x"), gcd=format(gcd(p, modulus), "x"))
    return canonical(dict(receipt=rec, receipt_sha256=digest(canonical(rec)))), [ta, tb]


def run_batch(args, rank, rows, stock, source, plan_hash):
    t0 = monotonic()
    assert 0 < args.seconds <= 680
    # Absolute timeout is also set by the batch launcher so bootstrap counts.
    kit, g, products = native_setup(args, rank, source, args.seconds)
    native_rows = {(r["s"], r["phase"]): r for r in g["windows"]}
    assert set(native_rows).issuperset(rows)
    assert g["mods"] == stock
    selected = set()
    spans = args.shard or [(key, 0, row["clips"]) for key, row in rows.items()]
    for key, first, stop in spans:
        assert key in rows and stop <= rows[key]["clips"]
        selected.update((key, i) for i in range(first, stop))
    args.spool.mkdir(exist_ok=True)
    live = {}
    done = skipped = 0
    engine_wall = [0.0, 0.0]
    for key, clip in sorted(selected):
        row = rows[key]
        path = args.spool / receipt_name(key, clip)
        if path.exists():
            ident, _, _ = check_receipt(path.read_bytes(), plan_hash, rows, stock)
            assert ident == (key, clip)
            skipped += 1
            print("J11_BATCH_RESUME_SKIP", key, clip, flush=True)
            continue
        if monotonic() - t0 >= args.seconds:
            break
        if key not in live:
            live[key] = validate_live(row, native_rows[key], kit, g, products)
        modulus = window_modulus(row, stock)
        raw, dt = run_clip(args, plan_hash, key, row, clip, live[key], kit, g, modulus)
        ident, rec, _ = check_receipt(raw, plan_hash, rows, stock)
        assert ident == (key, clip)
        for i, elapsed in enumerate(dt):
            engine_wall[i] += elapsed
        publish_once(path, raw)
        done += 1
        print("J11_BATCH_CLIP", key, clip, rec["terminal"], rec["gcd"], digest(raw), flush=True)
    rss = [resource.getrusage(who).ru_maxrss for who in (resource.RUSAGE_SELF, resource.RUSAGE_CHILDREN)]
    assert sum(rss) <= 512 * 1024
    metrics = dict(new=done, skipped=skipped, requested=len(selected),
                   wall=monotonic()-t0, engine_wall=engine_wall, peak_kib=rss)
    print("J11_BATCH_METRICS", json.dumps(metrics, sort_keys=True), flush=True)
    if args.metrics:
        publish_once(args.metrics, canonical(metrics))
    if done + skipped != len(selected):
        raise SystemExit(3)


def missing_ranges(count, clips):
    gaps = []
    next_index = 0
    for i in clips:
        if next_index < i:
            gaps.append([next_index, i])
        next_index = i + 1
    if next_index < count:
        gaps.append([next_index, count])
    return gaps


def merge(plan_hash, rows, stock, folders):
    records = {}
    for folder in folders:
        assert folder.is_dir()
        for path in sorted(folder.glob("*.clip.json")):
            raw = path.read_bytes()
            ident, rec, atom = check_receipt(raw, plan_hash, rows, stock)
            assert path.name == receipt_name(*ident)
            if ident in records:
                assert records[ident][0] == raw, f"conflicting duplicate {ident}"
            else:
                records[ident] = raw, rec, atom
    report = []
    for key, row in rows.items():
        modulus = window_modulus(row, stock)
        entries = [(i, records[(key, i)]) for i in range(row["clips"]) if (key, i) in records]
        missing = missing_ranges(row["clips"], [i for i, _ in entries])
        folded = {}
        v = [0, 0, 0, 0]
        n = 0
        committed = []
        for i, (raw, rec, atoms) in entries:
            for j, x in enumerate(rec["visits"]):
                v[j] += x
            n += rec["terminal"]
            for t, (c, p) in atoms.items():
                k, z = folded.get(t, (0, 1))
                folded[t] = k + c, z * p % modulus
            committed.append([i, digest(raw), rec["stream_sha256"][0]])
        atom_counts = {t: m for t, (m, _) in folded.items()}
        aim = {t: z for t, _, _, _, z in row["masks"] if z}
        assert n == sum(atom_counts.values()) and all(m <= aim[t] for t, m in atom_counts.items())
        assert all(x <= y for x, y in zip(v, row["visits"], strict=True))
        product = prod(p for _, p in folded.values()) % modulus
        g = gcd(product, modulus)
        complete = not missing
        if complete:
            assert n == row["terminal_rank"] and atom_counts == aim and v == row["visits"]
        report.append(dict(key=list(key), cover=row["cover"]["blocks"], modulus_bits=modulus.bit_length(),
                           clips=len(entries), expected_clips=row["clips"], missing=missing, visits=v,
                           terminal=n, expected_terminal=row["terminal_rank"], complete=complete,
                           status=("excluded" if g == 1 else "nonunit_requires_localization") if complete else "open",
                           whole_gcd=format(g, "x") if complete else None,
                           whole_product=format(product, "x") if complete else None,
                           atoms=[[t, m, format(p, "x")] for t, (m, p) in sorted(folded.items())] if complete else None,
                           clip_commitment_sha256=digest(canonical(committed))))
    return dict(schema=SCHEMA, plan_sha256=plan_hash, unique_clips=len(records), windows=report)


def main():
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled")
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--budget", type=Path, required=True)
    sub = ap.add_subparsers(dest="operation", required=True)
    planner = sub.add_parser("plan")
    planner.add_argument("plan", type=Path)
    planner.add_argument("--window", action="append", type=parse_key, required=True)
    worker = sub.add_parser("run")
    worker.add_argument("plan", type=Path)
    worker.add_argument("spool", type=Path)
    worker.add_argument("--packed", required=True, type=Path)
    worker.add_argument("--wheel", required=True, type=Path)
    worker.add_argument("--shard", action="append", type=parse_shard)
    worker.add_argument("--seconds", type=int, default=360)
    worker.add_argument("--metrics", type=Path)
    for command in (planner, worker):
        command.add_argument("--native", type=Path, required=True)
        command.add_argument("--legacy", type=Path, required=True)
    merger = sub.add_parser("merge")
    merger.add_argument("plan", type=Path)
    merger.add_argument("spools", nargs="+", type=Path)
    merger.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    rank, pinned_windows, source = pinned_budget(args.budget)
    if args.operation == "plan":
        make_plan(args, rank, pinned_windows, source)
        return
    plan_raw = args.plan.read_bytes()
    plan_hash = digest(plan_raw)
    rows, stock = validate_plan(read_json(plan_raw), rank, pinned_windows)
    if args.operation == "run":
        run_batch(args, rank, rows, stock, source, plan_hash)
        return
    report = merge(plan_hash, rows, stock, args.spools)
    raw = canonical(report)
    publish_once(args.out, raw)
    print("J11_BATCH_MERGE", digest(raw), report["unique_clips"],
          [(r["key"], r["status"], r["terminal"], r["whole_gcd"]) for r in report["windows"]], flush=True)


if __name__ == "__main__":
    main()
