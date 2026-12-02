#!/usr/bin/env python3
"""Bind observed engine resource measurements to exact sealed receipt bytes."""
from argparse import ArgumentParser
from json import loads
from pathlib import Path

from checkpoint import canonical, digest, emit, need

ROLES = ("primary", "0", "1", "2", "3")
CAP = 384 * 1024**2


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("run_log", type=Path)
    parser.add_argument("spool", type=Path)
    parser.add_argument("plan", type=Path)
    args = parser.parse_args()
    plan_bytes = args.plan.read_bytes()
    plan = loads(plan_bytes)
    rows = [loads(line) for line in args.run_log.read_bytes().splitlines()]
    need(len(plan["slots"]) == 32 and rows[0] == dict(
        start=0, total_slots=32, admitted_degree=8192, lease_seconds=900), "wrong run admission")
    lease_bytes = (args.spool / "lease.json").read_bytes()
    lease = loads(lease_bytes)
    need(lease_bytes == canonical(lease) and lease["initial_seconds"] == 900
         and lease["plan_sha256"] == digest(plan_bytes), "wrong lease")
    evaluations = [row for row in rows if "engine_seconds" in row]
    seals = [row for row in rows if "receipt_sha256" in row]
    need(0 < len(seals) <= 32 and len(evaluations) >= 5*len(seals), "wrong record count")
    for i, seal in enumerate(seals):
        path = args.spool / f"tile-{i:02d}.json"
        raw = path.read_bytes()
        receipt = loads(raw)
        need(seal["tile"] == i and seal["receipt_sha256"] == digest(raw)
             and seal["product_sha256"] == receipt["primary"]["product_sha256"]
             and all(receipt[k] == v for k, v in plan["slots"][i].items()), "wrong seal identity")
        for role, call in zip(ROLES, evaluations[5*i:5*i+5]):
            expected_degree = 8192 if role == "primary" else 4096
            threshold = 220 if role == "primary" else 128
            need(call["tile"] == i and call["role"] == role and call["degree"] == expected_degree
                 and call["gcd"] == 1 and call["cap_bytes"] == CAP
                 and 0 < call["engine_peak_rss_kib"] < threshold*1024, "wrong sealed resource record")
    if len(seals) == 32:
        need(len(evaluations) == 160 and not any("stop" in row for row in rows),
             "complete run has additional calls or a stop")
    emit(dict(sealed_count=len(seals), seals=seals, evaluations=evaluations,
              stops=[row for row in rows if "stop" in row], lease_sha256=digest(lease_bytes),
              peak_engine_rss_kib=max(row["engine_peak_rss_kib"] for row in evaluations),
              engine_seconds=sum(row["engine_seconds"] for row in evaluations),
              elapsed_tile_seconds=sum(row["elapsed_tile_seconds"] for row in seals)))


if __name__ == "__main__":
    main()
