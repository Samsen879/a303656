"""Check pinned wave-08 sources, local controls, and the finite branch arithmetic."""
import argparse
import ast
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
from subprocess import run

ROOT = Path(__file__).resolve().parent
WAVE = set(range(872, 877))


def read(path):
    return (ROOT / path).read_bytes()


def git_blob(data):
    return sha1(f"blob {len(data)}\0".encode() + data).hexdigest()


def check_branches(manifest):
    p19 = manifest["p19"]
    prime = p19["prime"]
    branches = p19["p18_branch_labels"]
    digits = [7 * (lam - 5 * pow(lam, -1, prime))**2 % prime for lam in branches]
    assert digits == p19["row29_digits_by_branch"]
    assert [lam for lam, digit in zip(branches, digits) if digit == 0] == p19["surviving_branches"]
    old_lines = read("sources/853/replay-output.txt").decode().splitlines()
    transcript = read("sources/876/replay-output.txt").decode().splitlines()
    assert [line for line in transcript if line.startswith("LAM ")] == [
        line for line in old_lines if line.startswith("LAM ")
    ]
    assert [line for line in transcript if line.startswith("DENSE DIGEST ")] == [
        f'DENSE DIGEST {p19["p19_ledger_sha256"]}'
    ]
    dense_live = [int(line.split()[2]) for line in transcript if line.startswith("DENSE LIVE ")]
    assert dense_live == p19["surviving_branches"]
    for line in transcript:
        if line.startswith("DENSE19 "):
            _, branch, _, vector = line.split(maxsplit=3)
            digit = digits[int(branch) - 1]
            assert ast.literal_eval(vector) == [[((0,)*24, digit)] if digit else [], [], []]
    assert transcript[-1] == old_lines[-1] == f'ROWS18 {p19["p18_ledger_sha256"]} {10*11**43}'
    assert p19["field_parameters"] - 2 == p19["field_free_exponent"] == 22
    assert p19["coordinate_weight_exponent"] == 4*5 + 3
    per_branch = prime**(p19["field_free_exponent"] + p19["coordinate_weight_exponent"])
    assert per_branch == int(p19["root_count_per_surviving_branch"]) == prime**40 * prime**5
    assert int(p19["total_roots"]) == per_branch * len(dense_live)
    assert read("receipts/876.stdout").splitlines() == [b"{14: 7, 15: 4, 28: 4, 29: 2}", b"{}"]

    wrapper = read("sources/876/replay9_p19.py")
    gate = wrapper.split(b"sys.argv = ", 1)[0]
    expected = re.findall(rb'"([a-f0-9]{64})"', gate)
    sources = ["853/replay9_p18.py", "839/replay9_p17.py", "833/replay9_p16.py", "823/replay9_p15.py"]
    assert [sha256(read(f"sources/{path}")).hexdigest().encode() for path in sources] == expected


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--stack", type=Path)
    parser.add_argument("--replay-light", action="store_true")
    opts = parser.parse_args()
    manifest = json.loads(read("manifest.json"))
    pins = json.loads(read(manifest["source_map"]))
    assert pins["baseline"]["head"] == manifest["baseline_head"]
    assert set(map(int, pins["prs"])) == {787, 853} | WAVE
    files = pins["sources"] + pins["upstream"]
    by_file = {p["file"]: p for p in files}
    assert len(by_file) == len(files)
    for pin in files:
        assert git_blob(read(pin["file"])) == pin["blob"], pin["path"]
    for number, meta in pins["prs"].items():
        matching = [p for p in pins["sources"] if p["pr"] == int(number)]
        assert meta["number"] == int(number)
        assert {p["head"] for p in matching} == {meta["head_sha"]}
        assert {p["path"] for p in matching} == set(meta["files"])
    if opts.stack:
        for pin in pins["stack"]:
            assert git_blob((opts.stack / pin["stack_file"]).read_bytes()) == pin["git_blob"], pin["stack_file"]

    light = json.loads(read(manifest["light_runs"]))
    assert set(map(int, light)) == WAVE
    for number, receipt in light.items():
        argv = receipt["argv"]
        assert len(argv) == 5 and argv[:4] == ["python3", "-I", "-S", "-B"]
        assert by_file[argv[-1]]["pr"] == int(number)
        out = read(f"receipts/{number}.stdout")
        assert receipt["exit_code"] == 0 and receipt["wall_seconds"] >= 0
        assert receipt["stdout_sha256"] == sha256(out).hexdigest()
        assert receipt["stderr_sha256"] == sha256(b"").hexdigest()
        if opts.replay_light:
            result = run(argv, cwd=ROOT, capture_output=True, timeout=25)
            assert result.returncode == 0 and not result.stderr and result.stdout == out, number

    check_branches(manifest)
    barrier = manifest["formula_barriers"]
    assert barrier["constant_C"] == 105*34441
    assert 4553**2 % 73**2 == 73**2-1
    print(f"WAVE08 PASS {len(files)} Git blobs, 4 wrapper inputs, 5 light receipts, "
          f"10 field branches; light rerun={opts.replay_light}")


if __name__ == "__main__":
    main()
