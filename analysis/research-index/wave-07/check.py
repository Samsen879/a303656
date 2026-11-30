"""Verify the pinned wave-07 bundle; optionally rerun its twelve light controls."""
import argparse
from fractions import Fraction
from hashlib import sha1, sha256
import json
from math import isqrt, prod
from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parent
WAVE = set(range(856, 868))


def read(path):
    return (ROOT / path).read_bytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light", action="store_true")
    args = parser.parse_args()
    pins = json.loads(read("source-map.json"))
    manifest = json.loads(read("manifest.json"))
    receipts = json.loads(read(manifest["replay_receipts"]))
    assert pins["baseline"]["head"] == manifest["baseline_head"]
    assert set(map(int, pins["prs"])) == WAVE | {787}
    assert set(map(int, receipts)) == WAVE
    sources = pins["sources"] + pins["upstream"]
    by_file = {pin["file"]: pin for pin in sources}
    assert len(by_file) == len(sources)
    for pin in sources:
        raw = read(pin["file"])
        assert sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == pin["blob"], pin["path"]
    for number, metadata in pins["prs"].items():
        matching = [p for p in pins["sources"] if p["pr"] == int(number)]
        assert metadata["number"] == int(number)
        assert {p["head"] for p in matching} == {metadata["head_sha"]}
        assert {p["path"] for p in matching} == set(metadata["files"])
    for number, receipt in receipts.items():
        argv = receipt["argv"]
        assert argv[:4] == ["python3", "-I", "-S", "-B"] and len(argv) == 5
        assert by_file[argv[4]]["pr"] == int(number)
        assert receipt["exit_code"] == 0 and receipt["wall_seconds"] >= 0
        assert sha256(read(f"receipts/{number}.stdout")).hexdigest() == receipt["stdout_sha256"]
        assert receipt["stderr_sha256"] == sha256(b"").hexdigest()
        if args.replay_light:
            result = run(argv, cwd=ROOT, capture_output=True, timeout=20)
            assert result.returncode == 0 and not result.stderr, number
            assert result.stdout == read(f"receipts/{number}.stdout"), number

    residual = manifest["residual_pell"]
    assert 322**2 + 1 == 5 * 20737
    assert 408**2 - 5 * (14**2+1) * 13**2 == -1
    assert all(isqrt(985*y*y-1)**2 != 985*y*y-1 for y in range(1, 13))
    for m, a in zip(residual["mark_moduli"], residual["A_control"]):
        assert residual["transferred_B_residue"] * pow(5, residual["formal_marked_depth"], m) % m == a

    boolean = manifest["boolean"]
    rational_height = Fraction(boolean["normalized_scaled_height_lower_bound_at_Q"])
    assert rational_height > Fraction(1124, 10**8)
    assert Fraction(read("receipts/858.stdout").decode().split()[-1]) == rational_height
    ratio = Fraction(9, 2) * Fraction(70, 100)**2 * Fraction(12, 100)**2
    ratio /= Fraction(30, 100) * Fraction(49, 100)**3
    assert ratio == Fraction(boolean["squared_kernel_ratio_upper"]) < Fraction(95, 100)**2

    raw = manifest["protected_raw_plus2"]
    k, period = raw["joint_index_class"]
    assert k % (659 * 1319**2) == 660370 and k % (74 * 14207) == 58
    assert period == prod((659, 1319**2, 74, 14207))
    forms = {
        (a, b, (b*b+71)//(4*a))
        for a in range(1, isqrt(71//3)+1)
        for b in range(a+1)
        if (b*b+71) % (4*a) == 0 and (b*b+71)//(4*a) >= a
    }
    assert forms == set(map(tuple, raw["binary_forms"]))
    u, v = raw["off_orbit_recovered_pair"]
    assert 125*(u*u+v*v) == (raw["off_orbit_trace"]**2+44)**2-1775
    print(f"WAVE07 PASS {len(sources)} pinned blobs, {len(receipts)} light receipts; "
          f"light rerun={args.replay_light}")


if __name__ == "__main__":
    main()
