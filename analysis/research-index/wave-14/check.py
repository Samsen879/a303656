"""Verify wave-14 pinned sources and optionally replay all fifteen light controls."""
import argparse
from ast import literal_eval
from collections import Counter
from hashlib import sha1, sha256
import json
import re
from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parent
WAVE = set(range(924,939))


def read(path):
    return (ROOT / path).read_bytes()


def git_blob(raw):
    return sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light", action="store_true")
    parser.add_argument("--stack", type=Path)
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
        assert git_blob(raw) == pin["blob"], pin["path"]
    for n,meta in pins["prs"].items():
        items = [p for p in pins["sources"] if p["pr"] == int(n)]
        assert meta["number"] == int(n)
        assert {p["head"] for p in items} == {meta["head_sha"]}
        assert {p["path"] for p in items} == set(meta["selected_files"])
    if opts.stack:
        for pin in pins["stack"]:
            assert git_blob((opts.stack/pin["stack_file"]).read_bytes()) == pin["git_blob"]
    receipts = json.loads(read(manifest["light_runs"]))
    assert set(map(int,receipts)) == WAVE
    for n,r in receipts.items():
        argv = r["argv"]
        expected = ["node", f"sources/{n}/verify.js"] if n in {"926","929","932","936"} else [
            "python3","-I","-S","-B",f"sources/{n}/verify.py"
        ]
        raw_inputs = {
            "928": ("raw14_verify.py","partition14_all.out"),
            "934": ("raw15_verify.py","lift15_four.out","--complete"),
            "937": ("raw17_verify.py","family17_all.out"),
        }
        if n in raw_inputs:
            expected[-1:] = [f"sources/{n}/{x}" if not x.startswith("--") else x
                             for x in raw_inputs[n]]
        assert argv == expected
        assert by_file[argv[1] if argv[0] == "node" else argv[4]]["pr"] == int(n)
        out = read(f"receipts/{n}.stdout")
        assert r["exit_code"] == 0 and r["wall_seconds"] >= 0
        assert r["stdout_sha256"] == sha256(out).hexdigest()
        assert r["stderr_sha256"] == sha256(b"").hexdigest()
        if opts.replay_light:
            result = run(argv,cwd=ROOT,capture_output=True,timeout=30)
            assert result.returncode == 0 and not result.stderr and result.stdout == out, n

    check_ledgers(manifest["results"])
    print(f"WAVE14 PASS {len(files)} pinned blobs, {len(receipts)} light receipts, "
          f"three ledger readbacks; light rerun={opts.replay_light}")


def digest(rows):
    return sha256((json.dumps(rows,separators=(",",":"))+"\n").encode()).hexdigest()


def verified_lines(pr, name, result):
    raw = read(f"sources/{pr}/{name}")
    assert sha256(raw).hexdigest() == result["stdout_sha256"]
    return raw.decode().splitlines()


def check_ledgers(results):
    p = 11
    r = results["928"]
    lines = verified_lines(928,"partition14_all.out",r)
    rows = [literal_eval(l[4:]) for l in lines if l.startswith("C14 ")]
    assert len(rows) == len({x[0] for x in rows}) == r["charts"]
    assert Counter((sig[-1],n) for _,sig,_,n,_ in rows) == {
        (121,p**12):165,(11,p**12):33,(1331,p**13):2
    }
    assert sum(sum(v for _,v in stats) for _,_,stats,_,_ in rows) == r["old_blocks"]
    assert sum(sum(v for sig,v in stats if sig[-1]) for _,_,stats,_,_ in rows) == r["live_blocks"]
    assert str(sum(x[-2] for x in rows)*p**23) == r["total_roots"]
    assert digest(sorted(rows)) == r["dense_digest"] == lines[-1].split()[-1]
    assert digest(sorted(x[:4] for x in rows)) == r["count_digest"]
    assert sum(l.startswith("RAW14 ") for l in lines) == r["raw_controls"]
    by_chart = {x[0]:x for x in rows}

    r = results["934"]
    lines = verified_lines(934,"lift15_four.out",r)
    rows = []
    for line in lines:
        if line.startswith("ROW15 "):
            chart, stats = line[6:].split(" Counter(",1)
            x = literal_eval(chart)
            assert literal_eval(stats[:-1]) == {
                (False,(1,0,-1,-1),(None,r["raw_row29"][x[0][:8]],None,None)):121
            }
            assert x[0] in by_chart and x[-2] == 0
            rows.append(x)
    assert len(rows) == r["charts"] and sum(x[2] for x in rows) == r["blocks"]
    assert digest(sorted(rows)) == r["dense_digest"]
    assert lines[-1].split() == ["TOTAL15","4",r["dense_digest"],"0"]
    assert sum(l.startswith("RAW15 ") for l in lines) == r["raw_controls"]

    r = results["937"]
    lines = verified_lines(937,"family17_all.out",r)
    rows = []
    for line in lines:
        if line.startswith("CARRY17 "):
            s,ab,carry,n = re.fullmatch(
                r"CARRY17 (\d+) (\([^()]+\)) (\([^()]+\)) (\d+)",line
            ).groups()
            s = int(s)
            a,b = literal_eval(ab)
            u = (a+b+3+8*s*(s+1))%p
            v = (a+4*b+8+s*s+2*s)%p
            assert u*v == 0
            c,d = (6,7) if s==4 else (7,6)
            f = (c*u*u+d*v*v)%p
            assert literal_eval(carry) == (f,0,0)
            assert int(n) == (0 if f else 10*p**18)
            rows.append((s,a,b,f,int(n)*p**23))
    assert len(rows) == len({x[:3] for x in rows}) == r["blocks"]
    assert len({x[0] for x in rows}) == r["charts"]
    assert sum(x[-1]==0 for x in rows)==r["extinct_blocks"]
    assert sum(x[-1]>0 for x in rows)==r["live_blocks"]
    assert str(sum(x[-1] for x in rows)) == r["total_roots"]
    assert digest(sorted(rows)) == r["count_digest"]
    assert f'LEDGER17 {r["dense_digest"]} {r["count_digest"]}' in lines
    assert sum(l.startswith("RAW17 ") for l in lines) == r["raw_controls"]["negative"]
    assert sum(l.startswith("POS17 ") for l in lines) == r["raw_controls"]["positive"]


if __name__ == "__main__":
    main()
