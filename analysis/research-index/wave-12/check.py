"""Verify wave-12 sources, receipts, and the #911 ledger without a dense run."""
import argparse
from ast import literal_eval
from hashlib import sha1, sha256
from itertools import product
import json
from pathlib import Path
import re
from subprocess import run

ROOT = Path(__file__).resolve().parent
WAVE = set(range(903,913))


def read(path):
    return (ROOT/path).read_bytes()


def git_blob(raw):
    return sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()


def digest(value):
    return sha256((json.dumps(value,separators=(",",":"))+"\n").encode()).hexdigest()


def check_family(m):
    raw = read("sources/911/family16_j9.out")
    assert sha256(raw).hexdigest() == m["dense_stdout_sha256"]
    lines = raw.decode().splitlines()
    rows = []
    for line in lines:
        if line.startswith("FAMILY16 "):
            s, join, coeff, gates, count = re.fullmatch(
                r"FAMILY16 (\d+) (\([^()]+\)) ([a-f0-9]{64}) ([a-f0-9]{64}) (\d+)",line
            ).groups()
            rows.append((int(s),literal_eval(join),coeff,gates,int(count)))
    p = 11
    assert [s for s,*_ in rows] == list(range(m["charts_covered"]))
    assert len(rows)*p**2 == m["lower_blocks"]
    live = 0
    for s,join,_,_,count in rows:
        forms = [
            (a,b,(a+b+3+8*s*(s+1))%p,(a+4*b+8+s*s+2*s)%p)
            for a,b in product(range(p),repeat=2)
        ]
        assert [(a,b) for a,b,u,v in forms if u==v==0] == [join]
        nonintersection = sum((u==0)!=(v==0) for _,_,u,v in forms)
        assert nonintersection == 20
        live += nonintersection+1
        assert count == nonintersection*p**39+p**40
    assert live == m["active_lift_blocks"]
    assert sum(row[-1] for row in rows) == int(m["total_roots"])
    assert lines[-1] == f'LEDGER16 {digest(rows)}'
    assert digest(rows) == m["dense_rows_sha256"]
    for n,name,want in (
        (833,"replay9_p16.py","da53c4567ef892a5ebc60900695c69b80ac405b01d8377c5f8c049d6f23f8158"),
        (823,"replay9_p15.py","3185bc88d1d852e8daa880a48f6e56a2c58be12055be41ca49b244a608aa06a5"),
        (911,"family16_child.py","beae55b6b964dcfced1e5f9278f90c7e6e3c15dfc03d73abc1b5402f05972ac5"),
    ):
        assert sha256(read(f"sources/{n}/{name}")).hexdigest() == want
    controls = []
    for line in lines:
        if line.startswith("RAW16 "):
            _,h,head,coords = re.fullmatch(
                r"RAW16 (\(.*?\)) ([a-f0-9]{64}) (\{.*?\}) (\(.*\))",line
            ).groups()
            assert digest(literal_eval(coords)) == h
            controls.append(literal_eval(head))
    assert controls == [{14:5,15:10,28:2},{},{}]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light", action="store_true",
                        help="Run all light controls; #903 requires SymPy")
    parser.add_argument("--stack",type=Path)
    opts = parser.parse_args()
    manifest = json.loads(read("manifest.json"))
    pins = json.loads(read(manifest["source_map"]))
    assert pins["baseline"]["head"] == manifest["baseline_head"]
    assert set(map(int,pins["prs"])) == WAVE | {787}
    assert set(map(int,manifest["results"])) == WAVE
    files = pins["sources"] + pins["upstream"]
    by_file = {p["file"]:p for p in files}
    assert len(by_file) == len(files)
    for pin in files:
        assert git_blob(read(pin["file"])) == pin["blob"], pin["path"]
    for n,meta in pins["prs"].items():
        rows = [p for p in pins["sources"] if p["pr"] == int(n)]
        assert meta["number"] == int(n)
        assert {p["head"] for p in rows} == {meta["head_sha"]}
        assert {p["path"] for p in rows} == set(meta["selected_files"])
    if opts.stack:
        for pin in pins["stack"]:
            assert git_blob((opts.stack/pin["stack_file"]).read_bytes()) == pin["git_blob"]

    receipts = json.loads(read(manifest["light_runs"]))
    assert set(map(int,receipts)) == WAVE
    for n,r in receipts.items():
        argv = ["python3","-I","-S","-B",f"sources/{n}/verify.py"]
        if n == "903":
            argv = ["python3","-I","-B","sources/903/replay.py"]
        if n == "911":
            argv[-1:] = ["sources/911/raw_verify.py","sources/911/family16_j9.out"]
        assert r["argv"] == argv
        out = read(f"receipts/{n}.stdout")
        assert r["exit_code"] == 0 and r["wall_seconds"] >= 0
        assert r["stdout_sha256"] == sha256(out).hexdigest()
        assert r["stderr_sha256"] == sha256(b"").hexdigest()
        if opts.replay_light:
            result = run(argv,cwd=ROOT,capture_output=True,timeout=120 if n=="903" else 30)
            assert result.returncode == 0 and not result.stderr and result.stdout == out,n
    for n in (906,909,910):
        assert manifest["results"][str(n)]["rank7"] == "UNKNOWN"
        assert b"UNKNOWN" in read(f"receipts/{n}.stdout")
    check_family(manifest["results"]["911"])
    print(f"WAVE12 PASS {len(files)} pinned blobs, {len(receipts)} light receipts, "
          f"11-chart ledger reconstruction and 3 raw pins; light rerun={opts.replay_light}")


if __name__ == "__main__":
    main()
