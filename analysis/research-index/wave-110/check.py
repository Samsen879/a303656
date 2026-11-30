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
    prior = ROOT / "../wave-108/scope.json"
    if prior.is_file():
        assert digest(prior.read_bytes()) == "992ea26f99c02a9a6c20e630b515ef465ec86d781cd0e16ede53316635c6f04a"
        previous = loads(prior.read_text())["projections"]["pair"]
        assert (previous["overall_num"], previous["fixed_num"]) == (
            old["overall_numerator"], old["fixed_mod216_numerator"])

    receipts = load("receipt-index.json")
    assert {r["id"] for r in receipts} == {
        "pr-1503", "pr-1507", "pr-1436", "pr-1249", "pr-1494", "independent"}
    for rec in receipts:
        assert rec["exit_code"] == 0 and rec["wall_seconds"] > 0
        for stream in ("stdout", "stderr"):
            assert digest((ROOT / rec[stream]["path"]).read_bytes()) == rec[stream]["sha256"], rec
        if args.full:
            result = run([sys.executable, *rec["argv"][1:]], cwd=ROOT / rec["cwd"],
                         capture_output=True, check=True)
            for stream in ("stdout", "stderr"):
                assert digest(getattr(result, stream)) == rec[stream]["sha256"], rec
    assert "PASS: 9 integer identities +47 coprime negative blocks" in (
        ROOT / "receipts/pr-1249.stdout").read_text()
    native = (ROOT / "receipts/independent.stdout").read_text()
    assert "relative unit norm -1" in native
    assert "Z=2 checked candidates 43 B 342" in native
    assert "complete bounded D test for 17 even heights 0..32" in native
    print(f"Wave 110 PASS: {len(sources)} pinned blobs, {len(receipts)} receipts")

if __name__ == "__main__":
    verify()
