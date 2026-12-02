"""Verify wave-13 pinned sources and optionally replay all nine light controls."""
import argparse
from ast import literal_eval
from hashlib import sha1, sha256
import json
import re
from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parent
WAVE = set(range(913,924))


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
        expected = ["node", f"sources/{n}/verify.js"] if n in {"918","921","923"} else [
            "python3","-I","-S","-B",f"sources/{n}/verify.py"
        ]
        assert argv == expected
        assert by_file[argv[-1]]["pr"] == int(n)
        out = read(f"receipts/{n}.stdout")
        assert r["exit_code"] == 0 and r["wall_seconds"] >= 0
        assert r["stdout_sha256"] == sha256(out).hexdigest()
        assert r["stderr_sha256"] == sha256(b"").hexdigest()
        if opts.replay_light:
            result = run(argv,cwd=ROOT,capture_output=True,timeout=30)
            assert result.returncode == 0 and not result.stderr and result.stdout == out, n

    results = manifest["results"]
    for n in (913,916,919,922):
        assert results[str(n)]["rank7"] == "UNKNOWN"
        assert b"UNKNOWN" in read(f"receipts/{n}.stdout")
    pivots = [int(line.split()[0]) for line in read("receipts/919.stdout").decode().splitlines()[:-1]]
    assert pivots == results["919"]["first_pivots"] and sum(pivots) == 245
    samples = [list(map(int,line.split())) for line in read("receipts/923.stdout").decode().splitlines()]
    assert [line[4] for line in samples] == [547,1913,1]
    assert 6*139-5*167 == -1
    center = "3113314"
    assert f"{{(-18, -87): {center}}}" in read("receipts/920.stdout").decode()

    family = manifest["preserved"]["911"]
    rows = []
    lines = read("sources/911/family16_j9.out").decode().splitlines()
    for line in lines:
        if line.startswith("FAMILY16 "):
            s,join,coeff,gates,count = re.fullmatch(
                r"FAMILY16 (\d+) (\([^()]+\)) ([a-f0-9]{64}) ([a-f0-9]{64}) (\d+)",line
            ).groups()
            rows.append((int(s),literal_eval(join),coeff,gates,int(count)))
    assert [row[0] for row in rows] == list(range(family["charts_covered"]))
    assert all(row[-1] == 31*11**39 for row in rows)
    packed = (json.dumps(rows,separators=(",",":"))+"\n").encode()
    assert lines[-1] == "LEDGER16 "+sha256(packed).hexdigest()
    assert sha256(packed).hexdigest() == family["ledger_sha256"]
    print(f"WAVE13 PASS {len(files)} pinned blobs, {len(receipts)} light receipts; "
          f"#911 p16 readback; light rerun={opts.replay_light}")


if __name__ == "__main__":
    main()
