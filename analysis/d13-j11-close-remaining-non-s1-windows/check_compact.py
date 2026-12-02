#!/usr/bin/env python3
"""Check a compact wide-batch receipt, fold saved spools or print replay ranges."""
from argparse import ArgumentParser
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory


def covered_ranges(size, missing):
    low = 0
    for start, stop in missing:
        assert low <= start < stop <= size
        if low < start:
            yield low, start
        low = stop
    if low < size:
        yield low, size


def main():
    assert __debug__
    p = ArgumentParser(description=__doc__)
    p.add_argument("--budget", type=Path, required=True)
    p.add_argument("--plan", type=Path, required=True)
    p.add_argument("--selection", type=Path, required=True)
    p.add_argument("--compact", type=Path, required=True)
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--spools", nargs="+", type=Path)
    mode.add_argument("--ranges", choices=(0, 1), type=int)
    args = p.parse_args()
    here = Path(__file__).resolve().parent
    batch = run_path(str(here/"j11_batch.py"))
    schedule = run_path(str(here/"schedule.py"))
    digest, read, canon = (batch[key] for key in ("digest", "read_json", "canonical"))
    rank, pinned, _ = batch["pinned_budget"](args.budget)
    raw_plan = args.plan.read_bytes()
    table, stocks = batch["validate_plan"](read(raw_plan), rank, pinned)
    raw_selection = args.selection.read_bytes()
    selection = read(raw_selection)
    assert selection == schedule["pending_plan"](args.budget)
    assert set(table) == {tuple(k) for job in selection["jobs"] for k in job["keys"]}
    compact_raw = args.compact.read_bytes()
    compact = read(compact_raw)
    assert compact["plan_sha256"] == digest(raw_plan)
    assert compact["selection_sha256"] == digest(raw_selection)
    assert list(table) == [tuple(row["key"]) for row in compact["windows"]]
    assert compact["unique_clips"] == sum(row["clips"] for row in compact["windows"])
    assert compact["whole_windows"] == sum(row["status"]=="excluded" for row in compact["windows"])
    assert compact["complete_nonunit"] == sum(row["status"]=="nonunit_requires_localization"
                                                 for row in compact["windows"])
    chosen_keys = set() if args.ranges is None else set(map(tuple, selection["jobs"][args.ranges]["keys"]))
    for row in compact["windows"]:
        key = tuple(row["key"])
        ref = table[key]
        assert row["cover"] == ref["cover"]["blocks"] and row["bits"] == ref["cover"]["modulus_bits"]
        assert row["expected_clips"] == ref["clips"] and row["expected_terminal"] == ref["terminal_rank"]
        assert 0 <= row["terminal"] <= ref["terminal_rank"]
        assert batch["hash_value"](row["clip_sha256"]) and batch["hash_value"](row["exact_record_sha256"])
        selected = list(covered_ranges(ref["clips"], row["missing"]))
        assert row["clips"] == sum(hi-lo for lo,hi in selected)
        if row["missing"]:
            assert row["status"] == "open" and row["whole_gcd"] is None
        else:
            assert row["visits"] == ref["visits"] and row["terminal"] == ref["terminal_rank"]
            gcd = batch["hex_value"](row["whole_gcd"])
            modulus = batch["window_modulus"](ref,stocks)
            assert gcd > 0 and modulus % gcd == 0
            assert row["status"] == ("excluded" if gcd==1 else "nonunit_requires_localization")
        if key in chosen_keys:
            for start, stop in selected:
                print(f"{key[0]}:{key[1]}:{start}:{stop}")
    if args.ranges is not None:
        return
    if args.spools:
        merged = batch["merge"](digest(raw_plan), table, stocks, args.spools)
        assert digest(canon(merged)) == compact["merged_sha256"]
        with TemporaryDirectory(prefix="j11-compact-check-") as temp:
            d = Path(temp)
            (d/"selection.json").write_bytes(raw_selection)
            (d/"merged.json").write_bytes(canon(merged))
            schedule["compact_summary"](d, args.compact)
    else:
        print("J11_COMPACT_METADATA", digest(compact_raw), compact["whole_windows"],
              compact["unique_clips"], flush=True)


if __name__=="__main__":
    main()
