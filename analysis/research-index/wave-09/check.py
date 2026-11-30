"""Verify the pinned wave-09 bundle and optionally rerun its light controls."""
import argparse
from hashlib import sha1, sha256
import json
from math import prod
from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parent
WAVE = {878, 879, 881, 882, 883, 884, 885}


def read(path):
    return (ROOT / path).read_bytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light", action="store_true")
    opts = parser.parse_args()
    manifest = json.loads(read("manifest.json"))
    pins = json.loads(read(manifest["source_map"]))
    assert pins["baseline"]["head"] == manifest["baseline_head"]
    assert set(map(int, pins["prs"])) == WAVE | {787, 880}
    sources = pins["sources"] + pins["upstream"]
    by_file = {s["file"]: s for s in sources}
    assert len(by_file) == len(sources)
    for pin in sources:
        raw = read(pin["file"])
        assert sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == pin["blob"], pin["path"]
    for number, meta in pins["prs"].items():
        matching = [p for p in pins["sources"] if p["pr"] == int(number)]
        assert meta["number"] == int(number)
        assert {p["head"] for p in matching} == {meta["head_sha"]}
        assert {p["path"] for p in matching} == set(meta["selected_files"])
    receipts = json.loads(read(manifest["light_runs"]))
    assert set(map(int, receipts)) == WAVE
    for number, receipt in receipts.items():
        argv = receipt["argv"]
        assert len(argv) == 5 and argv[:4] == ["python3", "-I", "-S", "-B"]
        assert by_file[argv[4]]["pr"] == int(number)
        out = read(f"receipts/{number}.stdout")
        assert receipt["exit_code"] == 0 and receipt["wall_seconds"] >= 0
        assert receipt["stdout_sha256"] == sha256(out).hexdigest()
        assert receipt["stderr_sha256"] == sha256(b"").hexdigest()
        if opts.replay_light:
            result = run(argv, cwd=ROOT, capture_output=True, timeout=25)
            assert result.returncode == 0 and not result.stderr and result.stdout == out, number

    donor = manifest["protected_donor"]
    c = donor["donor_product"]
    assert c == prod(donor["valuation_one_donors"]) == sum(x*x for x in donor["donor_pair"])
    assert pow(donor["donor_root"], 2, c) == c-1
    p = donor["veto_prime"]
    assert donor["veto_modulus_in_b"] == p*6991
    assert donor["relative_odd_valuation_density"] == f"{2*p}/{6991*(p+1)}"
    profiles = donor["profiles"]
    for names in (("69911", "complement"), ("4909", "7342297")):
        assert [a*b for a, b in zip(*(profiles[n] for n in names))] == profiles["W"]

    assert 13*5659*(28+281*23) - 281*(5912+73567*23) == 398604
    assert 4*13*5659*(28+281*23)+32 == manifest["boolean_cutoff"]["native_control_target"]
    p20 = manifest["p20_readback"]
    transcript = read("sources/880/replay-output.txt").decode().splitlines()
    assert transcript[-1] == f'ROWS20 {p20["ledger_sha256"]}'
    assert [int(line.split()[1]) for line in transcript if line.startswith("RAW20 ")] == [4, 7]
    print(f"WAVE09 PASS {len(sources)} Git blobs, {len(receipts)} light receipts, "
          f"p20 digest readback; light rerun={opts.replay_light}")


if __name__ == "__main__":
    main()
