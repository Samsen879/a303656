"""Verify wave-11 pinned sources and optionally replay all nine light controls."""
import argparse
from ast import Assign, Name, Tuple, literal_eval, parse
from fractions import Fraction
from hashlib import sha1, sha256
import json
from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parent
WAVE = set(range(894,903))


def read(path):
    return (ROOT / path).read_bytes()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light", action="store_true")
    opts = parser.parse_args()
    manifest = json.loads(read("manifest.json"))
    pins = json.loads(read(manifest["source_map"]))
    assert pins["baseline"]["head"] == manifest["baseline_head"]
    assert set(map(int,pins["prs"])) == WAVE | {787}
    assert set(map(int,manifest["results"])) == WAVE
    assert pins["pending_replay"]["pr"] == manifest["pending"]["pr"] == 893
    files = pins["sources"] + pins["upstream"]
    by_file = {p["file"]:p for p in files}
    assert len(by_file) == len(files)
    for pin in files:
        raw = read(pin["file"])
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == pin["blob"], pin["path"]
    for n,meta in pins["prs"].items():
        items = [p for p in pins["sources"] if p["pr"] == int(n)]
        assert meta["number"] == int(n)
        assert {p["head"] for p in items} == {meta["head_sha"]}
        assert {p["path"] for p in items} == set(meta["selected_files"])
    receipts = json.loads(read(manifest["light_runs"]))
    assert set(map(int,receipts)) == WAVE
    for n,r in receipts.items():
        argv = r["argv"]
        assert len(argv) == 5 and argv[:4] == ["python3","-I","-S","-B"]
        assert by_file[argv[4]]["pr"] == int(n)
        out = read(f"receipts/{n}.stdout")
        assert r["exit_code"] == 0 and r["wall_seconds"] >= 0
        assert r["stdout_sha256"] == sha256(out).hexdigest()
        assert r["stderr_sha256"] == sha256(b"").hexdigest()
        if opts.replay_light:
            result = run(argv,cwd=ROOT,capture_output=True,timeout=30)
            assert result.returncode == 0 and not result.stderr and result.stdout == out, n

    results = manifest["results"]
    assert 4225*4224**results["895"]["extra_digits_at_most"] > 10**112
    marks = [list(map(int,line.split())) for line in read("receipts/897.stdout").decode().splitlines()[:-1]]
    ratio = sum(Fraction(n,d) for _,n,d in marks)
    assert ratio == Fraction(94178,53562339027)
    assert 9*ratio < Fraction(1,60000) and 155*ratio < Fraction(1,3600)
    roots = results["900"]["critical_centers_mod_5_to_6"]
    assert [r%125 for r in roots] == results["902"]["critical_centers_mod125"]
    assert all((1+r*r)%125 == 100 for r in roots)
    needed = {("q","a","m"), ("d","e"), ("ell","r")}
    sample = {}
    for node in parse(read("sources/899/check.py")).body:
        if isinstance(node, Assign) and isinstance(node.targets[0], Tuple):
            target = node.targets[0]
            if all(isinstance(x, Name) for x in target.elts):
                names = tuple(x.id for x in target.elts)
                if names in needed:
                    sample.update(zip(names,literal_eval(node.value)))
    m = sample["m"]
    product = sample["ell"]*sample["r"]
    actual = [tuple(map(int,line.split())) for line in read("receipts/899.stdout").decode().splitlines()]
    expected = []
    for f in (sample["d"],sample["e"]):
        modulus = m*f
        expected.append((modulus,product%modulus))
        lower = 1-Fraction(1,m-1)-Fraction(1,f-1)-Fraction(m,(m-1)*(f-1))
        assert lower > Fraction(999999,1000000)
    assert actual == expected
    print(f"WAVE11 PASS {len(files)} pinned blobs, {len(receipts)} light receipts; "
          f"light rerun={opts.replay_light}; #893 p16 pending")


if __name__ == "__main__":
    main()
