import argparse
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

ROOT = Path(__file__).resolve().parent

def load(path):
    return loads((ROOT / path).read_text())

def digest(data):
    return sha256(data).hexdigest()

def verify():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    for name, expected in load("manifest.json").items():
        assert digest((ROOT / name).read_bytes()) == expected, name

    sources = load("source-map.json")["sources"]
    for entry in sources:
        data = (ROOT / entry["local"]).read_bytes()
        blob = f"blob {len(data)}\0".encode() + data
        assert sha1(blob).hexdigest() == entry["git_blob"], entry
    scope = load("scope.json")
    for number, proof in scope["results"].items():
        assert {s["head"] for s in sources if str(s["pr"]) == number} == {proof["head"]}
    old = scope["global_best"]
    prior = ROOT / old["source"]
    if prior.is_file():
        assert digest(prior.read_bytes()) == old["source_sha256"]
        previous = load(old["source"])["projections"]["pair"]
        assert (previous["overall_num"], previous["fixed_num"]) == (
            old["overall_numerator"], old["fixed_mod216_numerator"])

    receipts = load("receipt-index.json")
    assert {r["id"] for r in receipts} == {
        "pr-1489", "pr-1498", "pr-1436", "pr-1249", "pr-1494", "independent"}
    for rec in receipts:
        assert rec["exit_code"] == 0 and rec["wall_seconds"] > 0
        for stream in ("stdout", "stderr"):
            assert digest((ROOT / rec[stream]["path"]).read_bytes()) == rec[stream]["sha256"], rec
        if args.full:
            result = run([sys.executable, *rec["argv"][1:]], cwd=ROOT / rec["cwd"],
                         capture_output=True, check=True)
            for stream in ("stdout", "stderr"):
                assert digest(getattr(result, stream)) == rec[stream]["sha256"], rec
    baseline = (ROOT / "receipts/pr-1249.stdout").read_text()
    frozen = (ROOT / "sources/pr-1489/verify.py").read_text()
    for name in ("R", "M"):
        line = next(line for line in baseline.splitlines() if line.startswith(f"{name} = "))
        assert line in frozen.splitlines()
    native = (ROOT / "receipts/independent.stdout").read_text()
    assert "6163 singleton 1027 79 8 affine lift 5130 1531 5741 units 5130 1782" in native
    assert "5483 guard 274 1 2678 preserves 22 bans and e73" in native
    assert "5483 guard 4895700 2 4491 preserves 22 bans and e73" in native
    assert "all seven nontrivial squareclasses screened; s+2 subnorm 50000" in native
    print(f"Wave 109 PASS: {len(sources)} pinned blobs, {len(receipts)} receipts")

if __name__ == "__main__":
    verify()
