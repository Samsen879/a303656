"""Verify source identities and receipts, optionally rerunning every check."""
import argparse
from hashlib import sha1, sha256
import json
from math import isclose
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
FROZEN = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS = {
    2419: "2cc1980add95679100dfc0a3614327819163ec14",
    2420: "f114a172b1f23b048bc62409c18197a8b41dd33c",
    2421: "4e0a7f4dc60b6e86a883c7bb330914ec2b3a2dc3",
    2422: "5bb1f3beefcaf89608d29371c6e3dce049924d95",
}


def receipt(name):
    return (ROOT / "receipts" / name).read_bytes()


def check_slice_receipt(actual, expected):
    first = actual.splitlines()
    second = expected.splitlines()
    assert len(first) == len(second) == 5
    assert first[2:] == second[2:]
    for a, b in zip(first[:2], second[:2]):
        aa, bb = a.split(), b.split()
        assert len(aa) == len(bb) == 5
        assert aa[:4] == bb[:4]
        assert isclose(float(aa[4]), float(bb[4]), rel_tol=0, abs_tol=1e-8)


def verify_sources():
    manifest_file = ROOT / "manifest.json"
    manifest = json.loads(manifest_file.read_bytes())
    inventory = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
                 if p.is_file() and p != manifest_file}
    assert set(manifest) == inventory
    for name, digest in manifest.items():
        assert sha256((ROOT / name).read_bytes()).hexdigest() == digest, name

    indices = ROOT / "indices"
    scope = json.loads((indices / "scope.json").read_bytes())
    assert scope["frozen_main"] == FROZEN
    deps = {row["pr"]: row for row in json.loads((indices / "dependency-heads.json").read_bytes())}
    assert all(row["base"] == FROZEN for row in deps.values())
    for edges in scope["dependency_edges"].values():
        assert all(pr in deps for pr in edges)
    seen = set()
    blob_count = 0
    pins = sorted(indices.glob("blob-pins-*.json")) + [indices / "analytic-source-pins.json"]
    for pin in pins:
        for row in json.loads(pin.read_bytes()):
            pr = row["pr"]
            ref = HEADS.get(pr) if pr in HEADS else deps[pr]["head"]
            assert row["ref"] == ref, row
            seen.add(pr)
            src = ROOT / "sources" / str(pr) / Path(*Path(row["path"]).parts[2:])
            data = src.read_bytes()
            header = f"blob {len(data)}".encode() + bytes([0])
            assert sha1(header + data).hexdigest() == row["sha"], src
            blob_count += 1
    assert set(HEADS) <= seen and blob_count == 17
    assert manifest["sources/protected_h91.py"] == (
        "5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
    )
    return len(manifest), blob_count


def verify_receipts():
    rows = receipt("2419.txt").splitlines()
    assert len(rows) == 6
    for index, phases in enumerate(((0, 19486), (22610, 21179))):
        row = json.loads(rows[index + 2])
        assert row["status"] == "PROVED_ORIGINAL_D13_SEVEN"
        assert (row["minus_phase"], row["plus_phase"]) == phases
        assert row["all_42_inert"] and row["both_original_norms"] and row["ordinary_height"]
        assert len(row["all_49_exact_valuations"]) == 7
        assert all(len(values) == 7 for values in row["all_49_exact_valuations"])
    assert rows[4:] == [b"4193723995 (22610, 21284) [73, 29, 53, 956353]",
                        b"267103771 (22610, 20534) [73, 29, 956353]"]

    rows = receipt("2420-frame.txt").splitlines()
    assert len(rows) == 8 and rows[0].startswith(b"2 ") and rows[1].startswith(b"5 ")
    assert [tuple(map(int, row.split())) for row in rows[2:]] == [
        (1, 396, 397), (3, 397, 398), (9, 398, 399), (73, 402, 403),
        (219, 403, 404), (657, 404, 405),
    ]
    assert receipt("2420-origin.txt") == b"P9 changed-origin control passed\n"
    assert receipt("2421.txt") == b"Exact divisor-chain, overlap, and physical finite controls passed\n"

    slice_output = receipt("2422.txt")
    check_slice_receipt(slice_output, (ROOT / "sources/2422/root-receipt.txt").read_bytes())
    rows = slice_output.splitlines()
    assert rows[0].split()[:4] == [b"73", b"1218", b"3956", b"15824"]
    assert rows[1].split()[:4] == [b"181", b"1218", b"3956", b"15824"]
    assert rows[2:] == [
        b"endpoint and square-modulus gate 22321 (4, 16)",
        b"endpoint and square-modulus gate 45541 (24, 96)",
        b"fixed-shift turning control: 31281649/1865",
    ]
    assert receipt("protected.txt").endswith(b"protected 9/47/e73 checked\n")
    assert len(receipt("independent.txt").splitlines()) == 9


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true", help="rerun the audited arithmetic")
    args = parser.parse_args()
    files, blobs = verify_sources()
    verify_receipts()
    print(f"PASS {files} content seals, {blobs} Git blob identities, and all recorded receipts", flush=True)
    if args.full:
        for script, output in (
            ("sources/2419/replay.py", "2419.txt"),
            ("sources/2420/short_frame_and_bounds.py", "2420-frame.txt"),
            ("sources/2420/changed_origin_control.py", "2420-origin.txt"),
            ("sources/2421/replay.py", "2421.txt"),
            ("sources/2422/replay.py", "2422.txt"),
            ("sources/protected_h91.py", "protected.txt"),
            ("independent.py", "independent.txt"),
        ):
            path = ROOT / script
            actual = subprocess.check_output([sys.executable, "-IB", path.name], cwd=path.parent)
            expected = receipt(output)
            if output == "2422.txt":
                check_slice_receipt(actual, expected)
            else:
                assert actual == expected, script
        print("PASS all seven fresh primary and independent replays", flush=True)


if __name__ == "__main__":
    main()
