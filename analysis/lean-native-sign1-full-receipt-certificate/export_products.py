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
from typing import NamedTuple
from zipfile import BadZipFile, ZipFile


class ClipRecord(NamedTuple):
    owner: int
    product: int
    count: int
    digest: str
    atoms: dict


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
    stock = (pins["order"], pins["modulus_bits"], pins["modulus_hex_sha256"])
    for owner, spec in enumerate(pins["plans"]):
        data = pinned(archives[spec["archive"]].read(spec["member"]), spec["sha256"],
                      f"{spec['archive']}:{spec['member']}")
        plan = load(data)
        require(plan["phase"] == pins["phase"] and plan["rank_sha256"] == pins["rank_sha256"]
                and plan["whole_windows"] == [window], f"owner {owner}: wrong rank window")
        require([(order, bits, tag) for block, order, bits, tag in plan["stock_blocks"]
                 if block == pins["stock_block"]] == [stock], f"owner {owner}: wrong stock modulus")
        require(bool(plan["clip_ranges"]), f"owner {owner}: empty ranges")
        for lo, hi in plan["clip_ranges"]:
            require(type(lo) is int and type(hi) is int and 0 <= lo < hi <= window["clips"],
                    f"owner {owner}: invalid range")
            for clip in range(lo, hi):
                require(clip not in owners, f"clip {clip}: multiple planned owners")
                owners[clip] = owner
    require(sorted(owners) == list(range(pins["wholeEnd"])), "original plans do not partition the full window")
    return owners


def coordinates(window, factor, clip):
    first, step, size = window["native"]
    width = window["clip_width"]
    index = [clip * width, min(size, (clip + 1) * width) - 1]
    us = [first + step*i for i in index]
    es = [factor*u for u in us]
    require(index[0] <= index[1] and all(e % 96 == window["key"][1] for e in es),
            "invalid signed native clip")
    return index, us, es


def read_receipt(data, label, clip, owner, plan_sha, window, modulus, factor):
    doc = load(data)
    receipt = doc["receipt"]
    require(digest(canonical(receipt)) == doc["sha256"], f"{label}: receipt seal mismatch")
    require(type(receipt["clip"]) is int and receipt["clip"] == clip
            and receipt["key"] == window["key"] and receipt["role"] == "whole"
            and receipt["plan_sha256"] == plan_sha, f"{label}: wrong clip or original owner")
    require(receipt["cover"] == window["cover"]["blocks"]
            and receipt["modulus_bits"] == modulus.bit_length(), f"{label}: wrong modulus")
    require((receipt["index"], receipt["u"], receipt["e"]) == coordinates(window, factor, clip),
            f"{label}: wrong native endpoints")
    atoms = {}
    valid_tags = {mask[0] for mask in window["masks"]}
    for tag, count, hex_value in receipt["atoms"]:
        require(tag in valid_tags and tag not in atoms and type(count) is int and count > 0,
                f"{label}: wrong archived mask metadata")
        value = read_hex(hex_value)
        require(value < modulus, f"{label}: noncanonical mask residue")
        atoms[tag] = (count, value)
    term_count = sum(count for count, _ in atoms.values())
    product = mulmod((value for _, value in atoms.values()), modulus)
    require(term_count == receipt["terminal"], f"{label}: archived counts do not sum")
    require(product == read_hex(receipt["product"]) and gcd(product, modulus) == read_hex(receipt["gcd"]),
            f"{label}: archived modular product or gcd mismatch")
    return ClipRecord(owner, product, term_count, digest(data), atoms)


def read_clips(archives, pins, window, modulus, owners):
    clips, sources, retained = {}, [], 0
    factor = pins["fixed_u_factor"]
    pattern = re.compile(r"whole-1-1-([0-9]{5})\.json")
    for wave, pin in pins["archives"].items():
        z = archives[wave]
        copies = {directory: set() for directory in pin.get("calibrationCopies", {})}
        group_ids = {directory: [] for directory in pin["reports"]}
        for member in z.namelist():
            path = PurePosixPath(member)
            if not (path.name.startswith("whole-") and path.suffix == ".json"):
                continue
            label = f"{wave}:{member}"
            match = pattern.fullmatch(path.name)
            require(match is not None, f"{label}: unexpected whole-clip filename")
            clip = int(match[1])
            directory = path.parent.as_posix()
            if directory in copies:
                copies[directory].add(clip)
                require(z.read(member) == z.read(f"evidence/main/{path.name}"),
                        f"{label}: calibration receipt differs from production copy")
                continue
            require(directory in pin["reports"], f"{label}: unexpected directory")
            owner = pin["reports"][directory]
            require(owners.get(clip) == owner and clip not in clips,
                    f"{label}: unplanned or duplicate clip")
            clips[clip] = read_receipt(z.read(member), label, clip, owner,
                                       pins["plans"][owner]["sha256"], window, modulus, factor)
            group_ids[directory].append(clip)
        for directory, (lo, hi) in pin.get("calibrationCopies", {}).items():
            require(copies[directory] == set(range(lo, hi)), f"{wave}: wrong calibration IDs")
            retained += len(copies[directory])
        for directory, ids in group_ids.items():
            require(bool(ids), f"{wave}:{directory}: empty production group")
            ids.sort()
            lo, hi = ids[0], ids[-1] + 1
            require(ids == list(range(lo, hi)), f"{wave}:{directory}: gap in production group")
            sources.append(dict(
                archive={"next": "second", "tenth": "current"}.get(wave, wave),
                folder=PurePosixPath(directory).name, clips=[lo, hi],
                e_bounds=[coordinates(window, factor, lo)[2][0],
                          coordinates(window, factor, hi-1)[2][1]],
                plan_sha256=pins["plans"][pin["reports"][directory]]["sha256"],
                receipts_sha256=digest(b"".join(bytes.fromhex(clips[i].digest) for i in ids))))
    require({clip: record.owner for clip, record in clips.items()} == owners,
            "observed owner map differs from the original whole-window plans")
    require(clips[pins["omitId"]].digest == pins["final_receipt_sha256"], "wrong final receipt")
    return clips, sorted(sources, key=lambda row: row["clips"][0]), retained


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


def fold_certificate(archives, pins, window, modulus, clips, source_groups, retained, omitted):
    require(omitted is None or omitted in clips, "omission ID is absent")
    surviving = {clip: record for clip, record in clips.items() if clip != omitted}
    runs = owner_runs({clip: record.owner for clip, record in surviving.items()})
    groups = [(owner, lo, hi, mulmod((surviving[i].product for i in range(lo, hi)), modulus))
              for owner, lo, hi in runs]
    direct = mulmod((surviving[i].product for i in sorted(surviving)), modulus)
    require(direct == mulmod((value for _, _, _, value in groups), modulus),
            "grouped fold does not equal the direct receipt fold")
    counts_by_mask = {}
    products_by_mask = {}
    for record in surviving.values():
        for tag, (count, factor) in record.atoms.items():
            counts_by_mask[tag] = counts_by_mask.get(tag, 0) + count
            products_by_mask[tag] = products_by_mask.get(tag, 1) * factor % modulus
    require(direct == mulmod(products_by_mask.values(), modulus), "mask fold differs from clip fold")
    per_mask = [[tag, counts_by_mask[tag], format(products_by_mask[tag], "x")]
                for tag in sorted(products_by_mask)]
    common = gcd(direct, modulus)
    missing = coverage_ranges(set(range(window["clips"])) - surviving.keys())
    term_count = sum(record.count for record in surviving.values())
    mode = "full" if omitted is None else "omitted"
    member, expected_sha = pins["certificates"][mode]
    cert = load(pinned(archives["tenth"].read(member), expected_sha, f"tenth:{member}"))
    whole_gcd = None if missing else format(common, "x")
    require(cert["key"] == pins["key"] and cert["phase"] == pins["phase"]
            and cert["cover"] == window["cover"] and cert["whole_clips"] == window["clips"]
            and cert["omitted_control_clip"] == omitted, f"{mode}: wrong certificate identity")
    require(cert["sealed_ranges"] == coverage_ranges(surviving)
            and cert["whole_missing_ranges"] == missing and cert["verified_clips"] == len(surviving)
            and cert["whole_gcd"] == whole_gcd
            and cert["whole_status"] == ("open" if missing else "complete"),
            f"{mode}: incorrect coverage in certificate")
    require(cert["verified_terminal"] == term_count == sum(counts_by_mask.values()),
            f"{mode}: incorrect sum of reported counts")
    require((direct, common) == (read_hex(cert["covered_product"]), read_hex(cert["covered_product_gcd"]))
            and cert["per_mask_products"] == per_mask, f"{mode}: exact fold differs from certificate")
    flat = cert["flat_fold"]
    require(flat["source_groups"] == source_groups and flat["retained_receipt_copies"] == retained
            and flat["verified_clips"] == len(surviving) and flat["verified_terminal"] == term_count
            and flat["missing_ranges"] == missing and flat["per_mask"] == per_mask
            and flat["product"] == cert["covered_product"] and flat["gcd"] == cert["covered_product_gcd"],
            f"{mode}: actual receipt digests or flat fold differ from certificate")
    final = flat["final_receipt"]
    i = pins["omitId"]
    index, us, es = coordinates(window, pins["fixed_u_factor"], i)
    require((final["index"], final["u"], final["e"]) == (index, us, es)
            and final["positions"] == index[1]-index[0]+1
            and final["receipt_sha256"] == clips[i].digest and final["terminal"] == clips[i].count
            and flat["checked_physical_positions"] == window["native"][2]
            and flat["checked_last_e"] == es[-1],
            f"{mode}: wrong final short clip or full span")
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
        pinned(archives["tenth"].read("README.md"), pins["raw_readme_sha256"], "tenth:README.md")
        rank = load(rank_raw)
        require(rank["phase"] == pins["phase"], "wrong rank phase")
        windows = [row for row in rank["windows"] if row["key"] == pins["key"]]
        require(len(windows) == 1, "expected one original rank window")
        window = windows[0]
        require(window["clips"] == pins["wholeEnd"] and window["cover"]["blocks"] == [pins["stock_block"]]
                and window["cover"]["modulus_bits"] == pins["modulus_bits"], "wrong original window")
        modulus = read_modulus(archives, pins)
        owners = read_plan_owners(archives, pins, window)
        clips, sources, retained = read_clips(archives, pins, window, modulus, owners)
        covered = fold_certificate(archives, pins, window, modulus, clips, sources, retained, None)
        omitted = fold_certificate(archives, pins, window, modulus, clips, sources, retained, pins["omitId"])
        return window, modulus, owner_runs(owners), covered, omitted, clips


def print_list(name, type_name, entries):
    print(f"def {name} : List {type_name} := [")
    print(",\n".join(f"  {entry}" for entry in entries))
    print("]\n")


def emit_lean(pins, window, modulus, original, covered, omitted, clips):
    print("-- Generated by export_products.py. Owners index the plans in SOURCE-PINS.json.")
    print("import ReceiptContract\n\nnamespace D13FullData\n\nopen ClipLedger ReceiptFold\n")
    print(f"def modulus : Nat := 0x{modulus:x}")
    print(f"def order : Nat := {pins['order']}")
    print(f"def stockEdges : List (List Nat) := {window['cover']['edges']}")
    print(f"def stockCover : List Nat := {window['cover']['blocks']}")
    for n, v in zip(("firstU", "stepU", "nativeSize", "clipWidth"), (*window["native"], window["clip_width"])):
        print(f"def {n} : Nat := {v}")
    print(f"def wholeEnd : Nat := {pins['wholeEnd']}")
    print(f"def omittedId : Nat := {pins['omitId']}\n")
    last = coordinates(window, pins["fixed_u_factor"], pins["omitId"])
    for n, v in zip(("finalIndexLo", "finalIndexHi", "finalElo", "finalEhi"),
                    (*last[0], *last[2])):
        print(f"def {n} : Nat := {v}")
    print(f"def physicalScale : Nat := {pins['fixed_u_factor']}")
    print(f"def finalCount : Nat := {clips[pins['omitId']].count}")
    print_list("original", "Clip", (f"⟨{owner}, {lo}, {lo}, {hi}⟩" for owner, lo, hi in original))
    print_list("omittedManifest", "Clip",
               (f"⟨{owner}, {lo}, {lo}, {hi}⟩" for owner, lo, hi, _ in omitted[0]))
    seen = {}
    for tag, (groups, residue, common) in (("full", covered), ("omitted", omitted)):
        names = []
        for group in groups:
            owner, lo, hi, factor = group
            if group not in seen:
                name = f"group{owner}" if tag == "full" else f"omissionGroup{owner}"
                seen[group] = name
                print(f"def {name} : Receipt := ⟨⟨{owner}, {lo}, {lo}, {hi}⟩, 0x{factor:x}⟩")
            names.append(seen[group])
        print_list(f"{tag}Groups", "Receipt", names)
        print(f"def {tag}Product : Nat := 0x{residue:x}")
        print(f"def {tag}Gcd : Nat := {common}\n")
    print("end D13FullData")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive_dir", type=Path)
    parser.add_argument("--format", choices=("lean", "ids"), default="lean")
    args = parser.parse_args()
    try:
        pins = load(Path(__file__).with_name("SOURCE-PINS.json").read_bytes())
        data = read_sources(args.archive_dir, pins)
        if args.format == "lean":
            emit_lean(pins, *data)
        else:
            print("clip_id\tplan_sha256\treceipt_sha256")
            for clip, record in sorted(data[-1].items()):
                print(f"{clip}\t{pins['plans'][record.owner]['sha256']}\t{record.digest}")
    except (OSError, BadZipFile, KeyError, TypeError, ValueError) as exc:
        sys.exit(f"export_products: {exc}")


if __name__ == "__main__":
    main()
