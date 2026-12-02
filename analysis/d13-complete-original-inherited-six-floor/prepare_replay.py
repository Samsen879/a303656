#!/usr/bin/env python3
"""Prepare only requested inherited-floor Lean lanes from the exact pinned sources."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import sys
AUDIT_USED = {"audit_floor.py", "BaselineKernel.lean", "BaselineNative.lean", "PRIOR-SOURCE.sha256"}


def extract_pins(prior, audit, directory):
    directory.mkdir(parents=True, exist_ok=True)
    expected = dict((name, digest) for digest, name in
                    (line.split() for line in Path(__file__).with_name("AUDIT-SOURCE.sha256").read_text().splitlines()))
    if set(expected) != AUDIT_USED:
        raise ValueError("incomplete audit source pins")
    for name, digest in sorted(expected.items()):
        data = (audit / name).read_bytes()
        if sha256(data).hexdigest() != digest:
            raise ValueError(f"SHA-256 mismatch: {name}")
        (directory / name).write_bytes(data)
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(directory))
    from audit_floor import prior_source
    prior_files = prior_source(prior)
    for name, data in prior_files.items():
        (directory / Path(name).name).write_bytes(data)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("ancestry", type=Path)
    parser.add_argument("prior", type=Path)
    parser.add_argument("audit", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("blocks", type=int, nargs="+", choices=(29, 30, 31, 32, 33, 35))
    args = parser.parse_args()
    if len(set(args.blocks)) != len(args.blocks):
        parser.error("block labels must be unique")
    extract_pins(args.prior, args.audit, args.directory)
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(args.directory))
    from audit_floor import emit, load
    _, cutoff, rows = load(args.ancestry, args.prior)
    for label in args.blocks:
        step, _, _, _, transfer, (terms, batches, digest) = rows[label]
        if terms != (cutoff-1)//step or batches != (terms+1023)//1024:
            raise ValueError(f"archived lane geometry mismatch at block {label}")
        print(f"Block {label}: {terms} terms through {cutoff}, transfer={transfer}, "
              f"archived transcript SHA-256 {digest}", flush=True)
        emit(label, args.directory, cutoff, rows)


if __name__ == "__main__":
    main()
