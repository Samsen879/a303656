"""Independently fold archived D13 clip receipts under the pinned block-31 modulus."""

import argparse
from contextlib import ExitStack
from hashlib import sha256
from io import BytesIO
import json
from math import gcd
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


def digest(data):
    return sha256(data).hexdigest()


def pinned(data, expected, label):
    require(digest(data) == expected, f"{label}: SHA-256 mismatch")
    return data


def canonical(obj):
    return (json.dumps(obj, sort_keys=True, separators=(",", ":")) + "\n").encode()


def read_hex(value):
    require(isinstance(value, str) and re.fullmatch(r"0|[1-9a-f][0-9a-f]*", value),
            "expected canonical lowercase hexadecimal")
    return int(value, 16)


def mulmod(values, modulus):
    product = 1 % modulus
    for value in values:
        product = product * value % modulus
    return product


def read_modulus(archives, pins):
    block = pins["stock_block"]
    bits = pins["modulus_bits"]
    value_pin = pins["modulus_hex_sha256"]
    for wave, pin in pins["archives"].items():
        for directory in pin["reports"]:
            member = f"{directory}/stocks.json"
            data = pinned(archives[wave].read(member), pins["stocks_sha256"], f"{wave}:{member}")
    rows = load(data)
    values = [value for number, value in rows if number == block]
    require(len(values) == 1, "stock block is missing or repeated")
    value = values[0]
    modulus = read_hex(value)
    require(digest(value.encode()) == value_pin and modulus.bit_length() == bits,
            "wrong block modulus")
    return modulus


def read_plan_owners(archives, pins, window):
    owners = {}
    stock = (pins["modulus_bits"], pins["modulus_hex_sha256"])
    for owner, spec in enumerate(pins["plans"]):
        data = pinned(archives[spec["archive"]].read(spec["member"]), spec["sha256"],
                      f"{spec['archive']}:{spec['member']}")
        plan = load(data)
        require(plan["phase"] == pins["phase"] and plan["rank_sha256"] == pins["rank_sha256"]
                and plan["whole_windows"] == [window], f"owner {owner}: wrong rank window")
        require([(bits, tag) for block, _, bits, tag in plan["stock_blocks"]
                 if block == pins["stock_block"]] == [stock], f"owner {owner}: wrong stock modulus")
        require(bool(plan["clip_ranges"]), f"owner {owner}: empty ranges")
        for lo, hi in plan["clip_ranges"]:
            require(type(lo) is int and type(hi) is int and 0 <= lo < hi <= window["clips"],
                    f"owner {owner}: invalid range")
            for clip in range(lo, hi):
                require(clip not in owners, f"clip {clip}: multiple planned owners")
                owners[clip] = owner
    require(sorted(owners) == list(range(pins["prefixEnd"])), "planned prefix has a gap or wrong end")
    return owners


def read_receipt(data, label, clip, plan_sha, window, modulus):
    doc = load(data)
    receipt = doc["receipt"]
    require(digest(canonical(receipt)) == doc["sha256"], f"{label}: receipt seal mismatch")
    require(type(receipt["clip"]) is int and receipt["clip"] == clip
            and receipt["key"] == window["key"] and receipt["role"] == "whole"
            and receipt["plan_sha256"] == plan_sha, f"{label}: wrong clip or original owner")
    require(receipt["cover"] == window["cover"]["blocks"]
            and receipt["modulus_bits"] == modulus.bit_length(), f"{label}: wrong modulus")
    width = window["clip_width"]
    size = window["native"][2]
    require(receipt["index"] == [clip * width, min(size, (clip + 1) * width) - 1],
            f"{label}: wrong integer index endpoints")
    counts = 0
    values = []
    tags = set()
    valid_tags = {mask[0] for mask in window["masks"]}
    for tag, count, hex_value in receipt["atoms"]:
        require(tag in valid_tags and tag not in tags and type(count) is int and count > 0,
                f"{label}: wrong archived mask metadata")
        value = read_hex(hex_value)
        require(value < modulus, f"{label}: noncanonical mask residue")
        tags.add(tag)
        values.append(value)
        counts += count
    product = mulmod(values, modulus)
    require(counts == receipt["terminal"], f"{label}: archived counts do not sum")
    require(product == read_hex(receipt["product"]) and gcd(product, modulus) == read_hex(receipt["gcd"]),
            f"{label}: archived modular product or gcd mismatch")
    return product, counts


def read_clips(archives, pins, window, modulus, owners):
    clips = {}
    pattern = re.compile(r"whole-1-1-([0-9]{5})\.json")
    for wave, pin in pins["archives"].items():
        z = archives[wave]
        ignored = {directory: set() for directory in pin.get("calibrationCopies", {})}
        for member in z.namelist():
            path = PurePosixPath(member)
            if not (path.name.startswith("whole-") and path.suffix == ".json"):
                continue
            label = f"{wave}:{member}"
            match = pattern.fullmatch(path.name)
            require(match is not None, f"{label}: unexpected whole-clip filename")
            clip = int(match[1])
            directory = path.parent.as_posix()
            if directory in ignored:
                ignored[directory].add(clip)
                continue
            require(directory in pin["reports"], f"{label}: unexpected directory")
            owner = pin["reports"][directory]
            require(owners.get(clip) == owner and clip not in clips,
                    f"{label}: unplanned or duplicate clip")
            product, count = read_receipt(z.read(member), label, clip, pins["plans"][owner]["sha256"],
                                          window, modulus)
            clips[clip] = (owner, product, count)
        for directory, (lo, hi) in pin.get("calibrationCopies", {}).items():
            require(ignored[directory] == set(range(lo, hi)), f"{wave}: wrong calibration IDs")
    require({clip: data[0] for clip, data in clips.items()} == owners,
            "observed owner map differs from the original planned prefix")
    return clips


def owner_runs(owners):
    runs = []
    for clip, owner in sorted(owners.items()):
        if runs and runs[-1][0] == owner and runs[-1][2] == clip:
            _, lo, _ = runs[-1]
            runs[-1] = (owner, lo, clip + 1)
        else:
            runs.append((owner, clip, clip + 1))
    expanded = [(clip, owner) for owner, lo, hi in runs for clip in range(lo, hi)]
    require(expanded == sorted(owners.items()), "lossy coalescing")
    return runs


def coverage_ranges(ids):
    return [[lo, hi] for _, lo, hi in owner_runs(dict.fromkeys(ids, 0))]


def fold_certificate(archives, pins, window, modulus, clips, omitted):
    require(omitted is None or omitted in clips, "omission ID is absent")
    surviving = {clip: record for clip, record in clips.items() if clip != omitted}
    runs = owner_runs({clip: record[0] for clip, record in surviving.items()})
    groups = [(owner, lo, hi, mulmod((surviving[i][1] for i in range(lo, hi)), modulus))
              for owner, lo, hi in runs]
    direct = mulmod((surviving[i][1] for i in sorted(surviving)), modulus)
    require(direct == mulmod((value for _, _, _, value in groups), modulus),
            "grouped fold does not equal the direct receipt fold")
    common = gcd(direct, modulus)
    mode = "covered" if omitted is None else "omitted"
    member, expected_sha = pins["certificates"][mode]
    cert = load(pinned(archives["sixth"].read(member), expected_sha, f"sixth:{member}"))
    require(cert["key"] == pins["key"] and cert["phase"] == pins["phase"]
            and cert["cover"] == window["cover"] and cert["whole_clips"] == window["clips"]
            and cert["omitted_control_clip"] == omitted, f"{mode}: wrong certificate identity")
    require(cert["sealed_ranges"] == coverage_ranges(surviving)
            and cert["whole_missing_ranges"] == coverage_ranges(set(range(window["clips"])) - surviving.keys())
            and cert["verified_clips"] == len(surviving) and cert["whole_gcd"] is None
            and cert["whole_status"] == "open", f"{mode}: incorrect coverage in certificate")
    require(cert["verified_terminal"] == sum(record[2] for record in surviving.values()),
            f"{mode}: incorrect sum of reported counts")
    require((direct, common) == (read_hex(cert["covered_product"]), read_hex(cert["covered_product_gcd"])),
            f"{mode}: independently folded product or gcd disagrees with certificate")
    return groups, direct, common


def read_sources(root, pins):
    with ExitStack() as stack:
        archives = {}
        for wave, pin in pins["archives"].items():
            path = root / f"D13_fixed_U_qp3_j10_s1_{wave}_raw.zip"
            data = pinned(path.read_bytes(), pin["sha256"], path.name)
            z = stack.enter_context(ZipFile(BytesIO(data)))
            names = z.namelist()
            require(len(names) == len(set(names)), f"{wave}: duplicate ZIP member")
            archives[wave] = z
            rank_raw = pinned(z.read("rank.json"), pins["rank_sha256"], f"{wave}:rank.json")
        pinned(archives["sixth"].read("README.md"), pins["raw_readme_sha256"], "sixth:README.md")
        rank = load(rank_raw)
        require(rank["phase"] == pins["phase"], "wrong rank phase")
        windows = [row for row in rank["windows"] if row["key"] == pins["key"]]
        require(len(windows) == 1, "expected one original rank window")
        window = windows[0]
        require(window["clips"] == pins["wholeEnd"] and window["cover"]["blocks"] == [pins["stock_block"]]
                and window["cover"]["modulus_bits"] == pins["modulus_bits"], "wrong original window")
        modulus = read_modulus(archives, pins)
        owners = read_plan_owners(archives, pins, window)
        clips = read_clips(archives, pins, window, modulus, owners)
        covered = fold_certificate(archives, pins, window, modulus, clips, None)
        omitted = fold_certificate(archives, pins, window, modulus, clips, pins["omitId"])
        return modulus, owner_runs(owners), covered, omitted


def print_list(name, type_name, entries):
    print(f"def {name} : List {type_name} := [")
    print(",\n".join(f"  {entry}" for entry in entries))
    print("]\n")


def emit_lean(pins, modulus, original, covered, omitted):
    print("-- Generated by export_products.py. Owners index the plans in SOURCE-PINS.json.")
    print("import ReceiptContract\n\nnamespace D13NativeFold\n\nopen ClipLedger ReceiptFold\n")
    print(f"def modulus : Nat := 0x{modulus:x}")
    print(f"def prefixEnd : Nat := {pins['prefixEnd']}")
    print(f"def wholeEnd : Nat := {pins['wholeEnd']}")
    print(f"def omittedId : Nat := {pins['omitId']}\n")
    print_list("original", "Clip", (f"⟨{owner}, {lo}, {lo}, {hi}⟩" for owner, lo, hi in original))
    seen = {}
    for tag, (groups, residue, common) in (("covered", covered), ("omitted", omitted)):
        names = []
        for group in groups:
            owner, lo, hi, factor = group
            if group not in seen:
                name = f"group{owner}" if tag == "covered" else f"omissionGroup{owner}"
                seen[group] = name
                print(f"def {name} : Receipt := ⟨⟨{owner}, {lo}, {lo}, {hi}⟩, 0x{factor:x}⟩")
            names.append(seen[group])
        print_list(f"{tag}Groups", "Receipt", names)
        print(f"def {tag}Product : Nat := 0x{residue:x}")
        print(f"def {tag}Gcd : Nat := {common}\n")
    print("end D13NativeFold")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_dir", type=Path)
    args = parser.parse_args()
    try:
        pins = load(Path(__file__).with_name("SOURCE-PINS.json").read_bytes())
        emit_lean(pins, *read_sources(args.archive_dir, pins))
    except (OSError, BadZipFile, KeyError, TypeError, ValueError) as exc:
        sys.exit(f"export_products: {exc}")


if __name__ == "__main__":
    main()
