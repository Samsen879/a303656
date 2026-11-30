"""Check wave-10 pins and finite arithmetic without running either dense batch."""
import argparse
from ast import literal_eval
from collections import Counter
from hashlib import sha1, sha256
from itertools import product
import json
from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parent
WAVE = set(range(888, 894))


def read(path):
    return (ROOT / path).read_bytes()


def blob(raw):
    return sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest()


def ledger_digest(rows):
    return sha256((json.dumps(rows, separators=(",", ":")) + "\n").encode()).hexdigest()


def rank(rows, p):
    rows = [list(row) for row in rows]
    pivot = 0
    for column in range(len(rows[0])):
        candidate = next((i for i in range(pivot, len(rows)) if rows[i][column]), None)
        if candidate is None:
            continue
        rows[pivot], rows[candidate] = rows[candidate], rows[pivot]
        gain = pow(rows[pivot][column], -1, p)
        for i in range(pivot+1, len(rows)):
            scale = rows[i][column] * gain
            rows[i] = [(a-scale*b) % p for a,b in zip(rows[i],rows[pivot])]
        pivot += 1
    return pivot


def check_coverage(c):
    p = c["scope"]["p"]
    rows = []
    for i,j,e in product(range(p), repeat=3):
        key = (i,j,(3*j-i+2*e+4)%p,(7-5*i-2*j+4*e)%p,e)
        total = {(5,7):p**33,(9,5):21*p**33}.get((e,(i+j)%p))
        if total is None:
            total = p**30 if e == 5 and (i+j)%p != 4 else 0
        rows.append((key,total))
    assert len({key for key,_ in rows}) == c["p12_candidate_keys"]
    assert Counter(n for _,n in rows) == {0:1210,p**33:11,p**30:99,21*p**33:11}
    assert sum(n > 0 for _,n in rows) == c["p12_active_keys"]
    assert sum(n for _,n in rows) == int(c["p12_root_count"])
    assert ledger_digest(sorted(rows)) == c["p12_ledger_sha256"]
    assert dict(rows)[tuple(c["named_first_key"])] == p**33
    assert 176+33+2 == c["p13_nonempty_charts_at_named_key"]
    assert (176+33)*p**33 + 2*p**34 == 231*p**33

    new = c["new_chart"]
    pairs = [(a,b,(a+b+8)*(a+4*b)%p) for a,b in product(range(p),repeat=2)]
    assert ledger_digest(pairs) == new["p15_field_pairs_sha256"]
    assert sum(not d for _,_,d in pairs) == new["p15_surviving_blocks"]
    assert [(a,b) for a,b,_ in pairs if (a+b+8)%p == (a+4*b)%p == 0] == [
        tuple(new["p15_intersection"])
    ]
    lines = read("sources/893/replay-output.txt").decode().splitlines()
    assert next(line for line in lines if line.startswith("COVER12 ")).split()[1] == c["p12_ledger_sha256"]
    census = next(line for line in lines if line.startswith("CENSUS13 "))
    assert census.split()[-2:] == [str(231*p**33),c["p13_dense_ledger_sha256"]]
    assert next(line for line in lines if line.startswith("PAIR15 ")).split()[1] == new["p15_field_pairs_sha256"]
    chart = next(line for line in lines if line.startswith("NEW-CHART15 "))
    assert chart.split()[1::2] == [new["p15_coefficient_sha256"],str(21*p**37)]
    assert sha256(read("sources/823/replay9_p15.py")).hexdigest() == (
        "3185bc88d1d852e8daa880a48f6e56a2c58be12055be41ca49b244a608aa06a5"
    )

    namespace = {}
    definitions = read("sources/893/verify_raw.py").split(b"from ast import literal_eval",1)[0]
    exec(definitions, namespace)
    original = namespace["original"]
    step, mod = p**14,p**15
    for expected,line in zip(("positive","negative"),[l for l in lines if l.startswith("CONTROL15 ")]):
        coords = literal_eval(line[line.rfind("("):])
        f = original(coords,mod)
        columns = []
        for j in range(32):
            y = coords[:j]+(coords[j]+step,)+coords[j+1:]
            columns.append([((a-b)%mod)//step for a,b in zip(original(y,mod),f)])
        derivative = list(zip(*columns))
        augmented = [row+(v//step,) for row,v in zip(derivative,f)]
        assert [rank(derivative,p),rank(augmented,p)] == new["p15_raw_ranks"][expected]
    return len(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light", action="store_true")
    parser.add_argument("--stack", type=Path)
    opts = parser.parse_args()
    manifest = json.loads(read("manifest.json"))
    pins = json.loads(read(manifest["source_map"]))
    assert pins["baseline"]["head"] == manifest["baseline_head"]
    assert set(map(int,pins["prs"])) == WAVE | {787,837,880}
    files = pins["sources"] + pins["upstream"]
    by_file = {p["file"]:p for p in files}
    assert len(by_file) == len(files)
    for pin in files:
        assert blob(read(pin["file"])) == pin["blob"], pin["path"]
    for number,meta in pins["prs"].items():
        rows = [r for r in pins["sources"] if r["pr"] == int(number)]
        assert meta["number"] == int(number)
        assert {r["head"] for r in rows} == {meta["head_sha"]}
        assert {r["path"] for r in rows} == set(meta["selected_files"])
    if opts.stack:
        for pin in pins["stack"]:
            assert blob((opts.stack / pin["stack_file"]).read_bytes()) == pin["git_blob"]
        assert sha256((opts.stack/"thirteenth.py").read_bytes()).hexdigest() == (
            "f80d1282da8164e0d910abbdc9f848d76318236eef9ae2f8edab30407a6e8916"
        )
    receipts = json.loads(read(manifest["light_runs"]))
    assert set(map(int,receipts)) == WAVE
    for number,receipt in receipts.items():
        argv = receipt["argv"]
        assert len(argv) == 5 and argv[:4] == ["python3","-I","-S","-B"]
        assert by_file[argv[4]]["pr"] == int(number)
        out = read(f"receipts/{number}.stdout")
        assert receipt["exit_code"] == 0 and receipt["wall_seconds"] >= 0
        assert receipt["stdout_sha256"] == sha256(out).hexdigest()
        assert receipt["stderr_sha256"] == sha256(b"").hexdigest()
        if opts.replay_light:
            result = run(argv,cwd=ROOT,capture_output=True,timeout=45)
            assert result.returncode == 0 and not result.stderr and result.stdout == out, number
    keys = check_coverage(manifest["coverage"])
    print(f"WAVE10 PASS {len(files)} pinned blobs, {len(receipts)} light receipts, "
          f"{keys} p12 key counts, p15 field digest and both raw ranks; light rerun={opts.replay_light}")


if __name__ == "__main__":
    main()
