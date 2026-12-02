#!/usr/bin/env python3
"""Check the A303656 audit index. The default check uses only audit.json."""

import argparse
import hashlib
import json
from itertools import permutations
from pathlib import Path
import re
import subprocess
import sys


def require(condition, message):
    if not condition:
        raise ValueError(message)


def git(repo, *args):
    return subprocess.check_output(
        ["git", "-C", str(repo), *args], text=True
    ).strip()


def check_index(index):
    require(index["schema_version"] == 1, "Unknown schema version")
    numbers = [356, 367, 693, *range(765, 775)]
    require(index["priority_prs"] == numbers, "Incorrect priority PR list")
    require([claim["pr"] for claim in index["claims"]] == numbers, "Missing priority claim")
    for number, pull in index["prs"].items():
        require(re.fullmatch(r"[0-9a-f]{40}", pull["head_sha"]), f"Bad head for #{number}")
        require(pull["url"].endswith(f"/pull/{number}"), f"Bad URL for #{number}")
        require(pull["source_path"] in pull["paths"], f"Missing source path for #{number}")
        if int(number) in numbers:
            require(
                pull["state"] == "open" and pull["draft"] and not pull["merged"],
                f"Unexpected recorded state for #{number}",
            )
    keys = set()
    for edge in index["edges"]:
        source, target, relation = edge["from"], edge["to"], edge["type"]
        require(source != target and {str(source), str(target)} <= index["prs"].keys(),
                f"Unknown or reflexive edge {edge}")
        require(relation in {"proof", "input", "comparison"}, f"Unknown edge type {relation}")
        key = (source, target, relation)
        require(key not in keys, f"Duplicate edge {key}")
        keys.add(key)

    for claim in index["claims"]:
        number = str(claim["pr"])
        require(claim["category"] in {"proved", "finite"}, f"Missing scope category for #{number}")
        runs = index["replays"][number]
        require(any(run["exit_code"] == 0 for run in runs), f"No completed check for #{number}")
        require(all((run["status"] == "pass") == (run["exit_code"] == 0) for run in runs),
                f"Replay status disagrees with exit code for #{number}")

    data = index["metrics"]
    density = data["367"]
    old, low, high, weighted = density["rows"]
    require(int(density["denominator"]) == 10**18, "Density denominator changed")
    require(all(a <= b < c < d for a, b, c, d in zip(low, high, weighted, old)),
            "Unexpected ordering of #367 certificates")
    require(density["improved_slices"] == 216 and density["worst_slices"] == [23, 131],
            "Unexpected #367 slice scope")

    crt = data["356"]
    proved, total = crt["physical"]
    require(total - proved == len(set(crt["gaps"])), "Physical row gaps disagree")
    require(crt["phases"] * crt["corners_per_phase"] ==
            crt["inherited_corners"] + len(crt["final_corners"]), "CRT corner count disagrees")
    require(all(states == 313 * 163 and margin > 0 for _, states, margin in crt["final_corners"]),
            "Invalid last-corner state counts or margins")

    seed = data["693"]
    failures = {int(depth): count for depth, count in seed["first_failure"].items()}
    require(sorted(failures) == list(range(3, 12)), "Missing failure depth")
    require(sum(failures.values()) == seed["p"]**7 == seed["parents"], "Parent coverage differs")
    require(sum(failures[depth] for depth in range(6, 12)) ==
            sum(seed["partition"]) == seed["fifth_survivors"], "Late partition differs")
    require(failures[11] == seed["last_survivors"] and seed["last_surviving_depth"] == 10,
            "Extinction layer differs")

    thin, extinction = data["771"], data["779"]
    require(int(thin["roots_per_parent"]) == 4 * thin["p"]**29, "Thin count per parent differs")
    require(len(thin["j"]) * int(thin["roots_per_parent"]) == int(thin["roots_total"]),
            "Thin total differs")
    require(extinction["prior_ledger_sha256"] == thin["ledger_sha256"] and
            extinction["j"] == thin["j"] and extinction["lift"] == thin["lift"] + 1,
            "Thin follow-up targets a different ledger")

    for key in ("356", "367", "693", "771"):
        record = data[key]
        for digest in record.get("digests", {}).values():
            require(re.fullmatch(r"[0-9a-f]{64}", digest), f"Malformed #{key} digest")
    print(f"PASS index, {len(numbers)} priority claims and {len(keys)} typed edges")


def check_blobs(index, root):
    artifacts = index["artifacts"] + index["inherited_356_blob_checks"]
    for item in artifacts:
        path = root / item["local"]
        body = path.read_bytes()
        content = f"blob {len(body)}\0".encode("ascii") + body
        require(hashlib.sha1(content).hexdigest() == item["git_blob"], f"Blob mismatch: {path}")

    metrics = index["metrics"]
    density = metrics["367"]
    replay = root / "367" / "replay.py"
    require(hashlib.sha256(replay.read_bytes()).hexdigest() == density["digests"]["replay"],
            "#367 standalone SHA-256 differs")
    receipt = (root / "367" / "root.log").read_text()
    for row, (global_num, slice_num) in enumerate(density["rows"]):
        require(f"{row} {global_num} {slice_num} {density['worst_slices']}" in receipt,
                f"#367 row {row} differs from its source receipt")
    for name in ("packets", "literal", "scores"):
        require(density["digests"][name] in receipt, f"#367 {name} SHA differs from receipt")

    receipt = (root / "356" / "replay_log.txt").read_text()
    for residue, states, margin in metrics["356"]["final_corners"]:
        require(f"whole state {residue} {states} ({margin}," in receipt,
                f"#356 corner {residue} differs from its source receipt")
    thin = metrics["771"]
    receipt = (root / "771" / "replay-output.txt").read_text()
    require(f"{thin['roots_total']} {thin['ledger_sha256']}" in receipt,
            "#771 count or ledger SHA differs from its source receipt")
    print(f"PASS {len(artifacts)} pinned local blobs")


def check_ancestry(index, repo):
    graph = index["git"]
    require(git(repo, "rev-parse", graph["main_ref"]) == index["repository"]["main_sha"],
            "Local main snapshot changed")
    for record in graph["parents"]:
        require(git(repo, "rev-parse", record["ref"]) == record["sha"],
                f"Commit mismatch: {record['ref']}")
        require(git(repo, "show", "-s", "--format=%P", record["sha"]).split() == record["parents"],
                f"Parent mismatch: {record['ref']}")
    previous = graph["previous_367"]
    require(git(repo, "show", "-s", "--format=%P", previous["sha"]) == previous["parent"],
            "PR #367 previous revision differs")
    heads = {n: index["prs"][str(n)]["head_sha"] for n in index["priority_prs"]}
    for number, head in heads.items():
        require(git(repo, "rev-parse", f"refs/audit/pr/{number}") == head,
                f"Priority commit mismatch: #{number}")
    ancestors = []
    for (a, sha_a), (b, sha_b) in permutations(heads.items(), 2):
        proc = subprocess.run(
            ["git", "-C", str(repo), "merge-base", "--is-ancestor", sha_a, sha_b], check=False
        )
        require(proc.returncode in (0, 1), f"Git ancestry check failed: #{a}, #{b}")
        if proc.returncode == 0:
            ancestors.append([a, b])
    require(sorted(ancestors) == sorted(graph["internal_priority_ancestry"]),
            "Actual Git ancestry differs from the index")
    print(f"PASS Git parent records and all {len(heads) * (len(heads) - 1)} directed priority pairs")


def replay_light(root):
    for number in (765, 766, 767, 768, 769, 770, 772, 773, 774):
        subprocess.run(
            [sys.executable, "-B", str(root / str(number) / "verify.py")],
            cwd=root / str(number), check=True, timeout=30,
        )
    print("PASS nine standalone controls")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", type=Path, help="Path to locally staged pinned files")
    parser.add_argument("--git", type=Path, help="Path to the isolated Git snapshot")
    parser.add_argument("--replay-light", action="store_true", help="Run nine standalone checkers")
    args = parser.parse_args()
    if args.replay_light and args.evidence is None:
        parser.error("--replay-light requires --evidence")
    index = json.loads(Path(__file__).with_name("audit.json").read_text(encoding="utf-8"))
    check_index(index)
    if args.evidence:
        check_blobs(index, args.evidence)
    if args.git:
        check_ancestry(index, args.git)
    if args.replay_light:
        replay_light(args.evidence.resolve())


if __name__ == "__main__":
    try:
        main()
    except (KeyError, ValueError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"FAIL {error}")
