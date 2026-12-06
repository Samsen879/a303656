"""Read pinned D13 ZIP metadata and emit exact clip ownership. Writes only to stdout."""

import argparse
from contextlib import ExitStack
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
import re
import sys
from zipfile import BadZipFile, ZipFile


class InvalidSource(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise InvalidSource(message)


def unique_fields(fields):
    obj = {}
    for name, value in fields:
        require(name not in obj, f"duplicate JSON field {name!r}")
        obj[name] = value
    return obj


def load(data):
    return json.loads(data, object_pairs_hook=unique_fields)


def pinned(data, expected, label):
    actual = sha256(data).hexdigest()
    require(actual == expected, f"{label}: SHA-256 mismatch ({actual})")
    return data


def select_window(rows, key):
    matches = [row for row in rows if row["key"] == key]
    require(len(matches) == 1, f"expected a unique window {key}")
    return matches[0]


def planned_clips(archives, pins, rank_window):
    expected = {}
    for owner, plan_pin in enumerate(pins["plans"]):
        name = plan_pin["member"]
        z = archives[plan_pin["archive"]]
        plan = load(pinned(z.read(name), plan_pin["sha256"], f"{plan_pin['archive']}:{name}"))
        require(plan["phase"] == pins["phase"], f"owner {owner}: wrong phase")
        require(plan["rank_sha256"] == pins["rank_sha256"], f"owner {owner}: wrong rank digest")
        require(plan["whole_windows"] == [rank_window], f"owner {owner}: wrong rank window")
        ranges = plan["clip_ranges"]
        require(bool(ranges), f"owner {owner}: empty plan")
        for lo, hi in ranges:
            require(type(lo) is int and type(hi) is int and 0 <= lo < hi <= rank_window["clips"],
                    f"owner {owner}: invalid range")
            for clip in range(lo, hi):
                require(clip not in expected, f"clip {clip}: multiple planned owners")
                expected[clip] = owner
    return expected


def reported_clips(archives, pins, expected):
    observed = {}
    pattern = re.compile(r"whole-1-1-([0-9]{5})\.json")
    for wave, archive_pin in pins["archives"].items():
        z = archives[wave]
        ignored = {directory: set() for directory in archive_pin.get("calibrationCopies", {})}
        for member in z.namelist():
            path = PurePosixPath(member)
            if not (path.name.startswith("whole-") and path.suffix == ".json"):
                continue
            match = pattern.fullmatch(path.name)
            require(match is not None, f"{wave}:{member}: unexpected whole-clip filename")
            clip = int(match[1])
            directory = path.parent.as_posix()
            if directory in ignored:
                ignored[directory].add(clip)
                continue
            require(directory in archive_pin["reports"], f"{wave}:{member}: unexpected directory")
            owner = archive_pin["reports"][directory]
            receipt = load(z.read(member))["receipt"]
            require(type(receipt["clip"]) is int and receipt["clip"] == clip,
                    f"{wave}:{member}: clip does not match filename")
            require(receipt["key"] == pins["key"] and receipt["role"] == "whole",
                    f"{wave}:{member}: wrong window or role")
            require(receipt["plan_sha256"] == pins["plans"][owner]["sha256"],
                    f"{wave}:{member}: wrong original plan digest")
            require(expected.get(clip) == owner, f"{wave}:{member}: outside the original plan")
            require(clip not in observed, f"{wave}:{member}: repeated production clip")
            observed[clip] = owner
        for directory, (lo, hi) in archive_pin.get("calibrationCopies", {}).items():
            require(ignored[directory] == set(range(lo, hi)), f"{wave}: unexpected sample IDs")
    return observed


def read_sources(root, pins):
    with ExitStack() as stack:
        archives = {}
        rank_window = None
        for wave, archive_pin in pins["archives"].items():
            path = root / f"D13_fixed_U_qp3_j10_s1_{wave}_raw.zip"
            # ZIP reads use the exact bytes whose digest was checked.
            data = pinned(path.read_bytes(), archive_pin["sha256"], path.name)
            z = stack.enter_context(ZipFile(BytesIO(data)))
            names = z.namelist()
            require(len(names) == len(set(names)), f"{path.name}: duplicate ZIP members")
            archives[wave] = z
            rank = load(pinned(z.read("rank.json"), pins["rank_sha256"], f"{wave}:rank.json"))
            require(rank["phase"] == pins["phase"], f"{wave}: wrong rank phase")
            rank_window = select_window(rank["windows"], pins["key"])
            require(rank_window["clips"] == pins["wholeEnd"], f"{wave}: wrong full endpoint")
        expected = planned_clips(archives, pins, rank_window)
        observed = reported_clips(archives, pins, expected)
    require(sorted(expected) == list(range(pins["prefixEnd"])), "plans do not span exact prefix")
    return expected, observed, rank_window["clips"]


def coalesce(clips):
    runs = []
    for clip, owner in sorted(clips.items()):
        if runs and runs[-1][0] == owner and runs[-1][2] == clip:
            _, lo, _ = runs[-1]
            runs[-1] = (owner, lo, clip + 1)
        else:
            runs.append((owner, clip, clip + 1))
    expanded = [(clip, owner) for owner, lo, hi in runs for clip in range(lo, hi)]
    require(expanded == sorted(clips.items()), "lossy coalescing")
    return runs


def emit_lean(pins, expected, observed, whole_end):
    omit = pins["omitId"]
    require(omit in observed, f"omission control clip {omit} absent from archived report")
    omitted = {clip: owner for clip, owner in observed.items() if clip != omit}
    print("-- Generated by export_clips.py. Owner ordinals index SOURCE-PINS.json plans.")
    print("import Ledger\n\nnamespace D13Native\n\nopen ClipLedger\n")
    print(f"def prefixEnd : Nat := {pins['prefixEnd']}")
    print(f"def wholeEnd : Nat := {whole_end}")
    print(f"def omittedId : Nat := {omit}\n")
    for name, clips in (("original", expected), ("reported", observed), ("omitted", omitted)):
        print(f"def {name} : List Clip := [")
        print(",\n".join(f"  ⟨{owner}, {lo}, {lo}, {hi}⟩" for owner, lo, hi in coalesce(clips)))
        print("]\n")
    print("end D13Native")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_dir", type=Path)
    parser.add_argument("--format", choices=("lean", "ids"), default="lean")
    args = parser.parse_args()
    try:
        pins = load(Path(__file__).with_name("SOURCE-PINS.json").read_bytes())
        expected, observed, whole_end = read_sources(args.archive_dir, pins)
        if args.format == "lean":
            emit_lean(pins, expected, observed, whole_end)
        else:
            print("clip_id\tplan_sha256")
            for clip, owner in sorted(observed.items()):
                print(f"{clip}\t{pins['plans'][owner]['sha256']}")
    except (OSError, BadZipFile, KeyError, TypeError, ValueError) as exc:
        sys.exit(f"export_clips: {exc}")


if __name__ == "__main__":
    main()
