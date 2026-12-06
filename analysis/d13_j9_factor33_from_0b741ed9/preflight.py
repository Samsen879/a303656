#!/usr/bin/env python3
"""Check the planned rotation and exercise receipt rejection without an engine."""
from argparse import ArgumentParser
from json import loads
from pathlib import Path
from runpy import run_path

from checkpoint import authenticate, canonical, digest, emit, need


def rejection(run, message):
    try:
        run()
    except ValueError as error:
        need(str(error) == message, f"unexpected rejection: {error}")
        return message
    raise ValueError(f"missing rejection: {message}")


def main():
    parser = ArgumentParser(description=__doc__)
    for name in ("prior", "round24", "next32", "after3001"):
        parser.add_argument("--" + name, type=Path, required=True)
    args = parser.parse_args()
    engine, state = authenticate(args)
    plan = state[-1]
    carry = state[5]
    empty = engine.fold([], state)
    need(empty["lanes"] == carry["lanes"]
         and empty["covered_count"] == carry["covered_count"]
         and empty["covered_product_sha256"] == carry["covered_product_sha256"]
         and empty["remaining_addresses"] == carry["remaining_addresses"]
         and empty["whole_branch_gcd"] is None and not empty["tile_sha256"]
         and empty["next_cursor"] == plan["slots"][0], "no-receipt fold moved the checkpoint")
    need(len(plan["slots"]) == 32 and sum(x["addresses"] for x in plan["slots"]) == 32 * 8192**2,
         "wrong planned count")
    for lane, entry in carry["lanes"].items():
        rows = [slot for slot in plan["slots"] if str(slot["x_mod17"]) == lane]
        cursor = entry["coverage"][0][1]
        need(len(rows) == 4, "unbalanced lane rotation")
        for row in rows:
            lo, hi = row["indices"]
            need(lo == cursor and hi - lo == 8192**2 and hi <= entry["lane_count"],
                 "planned coverage overlaps or leaves carry")
            cursor = hi

    previous = run_path(str(args.after3001 / "checkpoint.py"))
    old, old_state = previous["authenticate"](args)
    paths = [args.after3001 / f"tile-{i:02d}.json" for i in range(32)]
    real = loads(paths[-1].read_bytes())
    no_cross_plan = rejection(lambda: engine.inspect(state, real), "wrong tile identity or interval")
    duplicate = rejection(lambda: old.fold([paths[0], paths[0]], old_state), "duplicate or noncanonical receipt")
    real["primary"]["seams"][1]["product_sha256"] = "0" * 64
    counterfeit = rejection(lambda: old.inspect(old_state, real), "wrong scalar seam")
    omitted = old.fold(paths[:-1], old_state)
    r = str(real["x_mod17"])
    lo, hi = real["indices"]
    need(omitted["covered_count"] == carry["covered_count"] - (hi - lo)
         and omitted["remaining_addresses"] == carry["remaining_addresses"] + (hi - lo)
         and all(omitted["lanes"][k] == row for k, row in carry["lanes"].items() if k != r)
         and omitted["lanes"][r]["gaps"] == [[lo, carry["lanes"][r]["lane_count"]]],
         "predecessor omission did not reopen the exact trailing tile")
    emit(dict(plan_sha256=digest(canonical(plan)), authenticated_next_cursor=carry["next_cursor"],
              lane_gaps={k:v["gaps"] for k,v in empty["lanes"].items()},
              covered_count=empty["covered_count"], remaining_addresses=empty["remaining_addresses"],
              newly_sealed=0, whole_branch_gcd=None, stale_receipt_rejection=no_cross_plan,
              predecessor_duplicate_rejection=duplicate, predecessor_counterfeit_rejection=counterfeit,
              predecessor_omission=dict(lane=int(r), indices=[lo, hi]), first_planned=plan["slots"][0],
              final_planned=plan["slots"][-1]))


if __name__ == "__main__":
    main()
