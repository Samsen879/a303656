#!/usr/bin/env python3
"""Recover and compare X4's control inputs at the frozen upstream revision."""

import argparse
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess
import zipfile


ROOT = Path(__file__).resolve().parent


def read_pinned_sources(manifest, checkout, snapshots):
    sources = {}
    for item in manifest["upstream_files"]:
        name = item["snapshot"]
        if checkout:
            raw = subprocess.check_output(
                ["git", "-C", str(checkout), "show",
                 f'{manifest["source_commit"]}:{item["path"]}']
            )
        else:
            raw = (snapshots / name).read_bytes()
        digest = hashlib.sha256(raw).hexdigest()
        blob = hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()
        if digest != item["sha256"] or blob != item["git_blob"]:
            raise ValueError(f"pinned file mismatch: {item['path']}")
        sources[name] = raw.decode("utf-8")

    hashes = {}
    for line in sources["upstream_SHA256SUMS"].splitlines():
        digest, path = line.split(maxsplit=1)
        hashes[path] = digest
    for item in manifest["upstream_files"]:
        if item["snapshot"] == "upstream_SHA256SUMS":
            continue
        path = item["path"].split("acp_wave2_2026_11_16/", 1)[1]
        if hashes.get(path) != item["sha256"]:
            raise ValueError(f"upstream manifest mismatch: {path}")
    return sources


def extract_controls(sources):
    tree = ast.parse(sources["independent_checks.py"])
    beta = next(
        ast.literal_eval(statement.value) for statement in tree.body
        if isinstance(statement, ast.Assign) and isinstance(statement.targets[0], ast.Name)
        and statement.targets[0].id == "BETA_LINE"
    )
    report_section = sources["REPORT.md"].split("### 3.5 ", 1)[1].split("\n---", 1)[0]
    beta_row = next(
        line for line in report_section.splitlines()
        if "β" in line and "315" in line and "(p, h5, r)" in line
    )
    report_beta = [
        tuple(map(int, fields))
        for fields in re.findall(r"\((\d+),(\d+),(\d+)\)", beta_row)
    ]
    if beta != report_beta or len(beta) != 18:
        raise ValueError("the two pinned beta witnesses do not agree")

    erdos = json.loads(sources["toy_1d.json"])["a0"]
    if (erdos["N"] != 24 or erdos["status"] != "COVERING"
            or [row[0] for row in erdos["solution"]] != [3, 5, 7, 13, 17, 241]):
        raise ValueError("the pinned a0 metadata do not match the brief")
    return {
        "control-beta-315": {"N": 315, "prime_order_residue": list(map(list, beta))},
        "control-erdos-24": {"N": 24, "prime_order_residue": erdos["solution"]},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--git", type=Path, help="Git checkout containing the pinned commit")
    source.add_argument("--snapshots", type=Path, help="directory of raw pinned files")
    parser.add_argument("--attachment", type=Path, help="original Wave 3 ZIP, if available")
    parser.add_argument("--output", type=Path, help="write the normalized controls here")
    args = parser.parse_args()
    manifest = json.loads((ROOT / "inputs.json").read_text(encoding="utf-8"))
    if args.attachment:
        archive = manifest["attachment"]
        if hashlib.sha256(args.attachment.read_bytes()).hexdigest() != archive["sha256"]:
            raise ValueError("attachment hash mismatch")
        with zipfile.ZipFile(args.attachment) as package:
            brief = package.read(archive["task_path"])
        if hashlib.sha256(brief).hexdigest() != archive["task_sha256"]:
            raise ValueError("X4 task brief hash mismatch")
    controls = extract_controls(read_pinned_sources(manifest, args.git, args.snapshots))
    if args.output:
        args.output.write_text(json.dumps(controls, indent=2) + "\n", encoding="utf-8")
    elif controls != json.loads((ROOT / "source_controls.json").read_text(encoding="utf-8")):
        raise ValueError("normalized source control mismatch")
    print("PASS pinned hashes, upstream manifest, and both source controls")


if __name__ == "__main__":
    main()
