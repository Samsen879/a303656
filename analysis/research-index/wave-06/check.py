"""Verify wave-06 source pins, transcript claims and small arithmetic controls."""
import argparse
import ast
from fractions import Fraction
import hashlib
import json
from math import lcm, prod
from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parent


def read(name):
    return (ROOT / name).read_bytes()


def data(name):
    return json.loads(read(name))


def sha256(raw):
    return hashlib.sha256(raw).hexdigest()


def blob(raw):
    return hashlib.sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def progression(pr):
    tree = ast.parse(read(f"sources/{pr}/check.py"))
    return {
        node.targets[0].id: ast.literal_eval(node.value)
        for node in tree.body
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
        and node.targets[0].id in {"R", "M"}
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light", action="store_true")
    parser.add_argument("--stack", type=Path, help="Verify the optional frozen #771 input directory")
    opts = parser.parse_args()
    pins, manifest = data("source-map.json"), data("manifest.json")
    assert pins["baseline"]["head"] == manifest["baseline_head"]
    assert set(map(int, pins["prs"])) == {845, *range(847, 856)}
    assert {pin["pr"] for pin in pins["sources"]} >= set(range(847, 856))
    for pin in pins["sources"]:
        assert blob(read(pin["file"])) == pin["git_blob"], pin["file"]
        if str(pin["pr"]) in pins["prs"]:
            assert pin["head"] == pins["prs"][str(pin["pr"])]["head_sha"]

    if opts.stack:
        for pin in pins["upstream"]:
            if "stack_file" in pin:
                assert blob((opts.stack / pin["stack_file"]).read_bytes()) == pin["git_blob"], pin["stack_file"]

    light = data("receipts/light-runs.json")
    assert set(map(int, light)) == {845, *range(847, 856)}
    for pr, record in light.items():
        assert record["exit_code"] == 0
        assert sha256(read(f"receipts/{pr}.stdout")) == record["stdout_sha256"]
        assert record["stderr_sha256"] == sha256(b"")
        if opts.replay_light:
            completed = run(record["argv"], cwd=ROOT, capture_output=True, timeout=110)
            assert completed.returncode == 0 and not completed.stderr, pr
            assert sha256(completed.stdout) == record["stdout_sha256"], pr

    p18 = manifest["p18"]
    lines = read("sources/853/replay-output.txt").decode().splitlines()
    got = [tuple(map(int, line.split()[1:])) for line in lines if line.startswith("LAM ")]
    expected = []
    for value in range(1, 11):
        special = {5: 1, 6: 10}
        slope = special.get(value, 9 * (value - 3 * pow(value, -1, 11)) % 11)
        assert slope
        expected.append((value, int(value not in special), slope))
    assert got == expected
    assert lines[-1].split() == ["ROWS18", p18["ledger_sha256"], p18["roots"]]
    assert int(p18["roots"]) == len(got) * 11**(20 + 4*5 + 3)
    assert int(p18["liftable_p17_roots"]) * 11**(32-27) == int(p18["roots"])
    assert read("receipts/853.stdout").splitlines() == [b"{15: 1, 28: 2}", b"{}"]

    residual = manifest["residual"]
    primes = (103, 131, 151)
    assert prod(primes) == residual["inverse_words"] == (
        residual["inverse_outer_allowed"] + residual["inverse_uniformly_excluded"]
    )
    depth = residual["projected_control_depth"]
    mods = (64, 27, 103, 127, 131, 151)
    periods = (16, 18, 102, 42, 65, 75)
    assert lcm(*periods) == residual["projected_control_modulus"]
    assert all(pow(5, period, m) == 1 for period, m in zip(periods, mods))
    assert [113 * pow(5, depth, m) % m for m in mods] == [5, 1, 18, 65, 53, 73]
    assert 7**2 + 8**2 == residual["projection_minimum"] == 113

    assert progression(848) == progression(851) == progression(855)
    p = 1319
    assert (586**2 - 1775) % p == 0
    assert pow(1172, (p-1)//2, p) == p-1
    assert pow(7100, (p-1)//2, p) == 1
    assert 52 + 659 * 1002 == 660370 and (1 + 985**2) % p == 761
    assert 659 * p**2 == manifest["pell"]["even_valuation_control_period"]
    fibre = Fraction(216, 432*5*49)
    for pr, expected in [(850, "1/2722500"), (854, "2/53247486875")]:
        variance, bound = read(f"receipts/{pr}.stdout").decode().rsplit(maxsplit=2)[-2:]
        assert Fraction(variance) * fibre == Fraction(bound) == Fraction(expected)
    print(f'WAVE06 PASS {len(pins["sources"])} Git blobs, {len(light)} light receipts; '
          f'{len(got)} p18 branches; light rerun={opts.replay_light}')


if __name__ == "__main__":
    main()
