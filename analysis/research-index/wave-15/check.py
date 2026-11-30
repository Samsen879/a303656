"""Check wave-15 freezes, local receipts and the exact fixed-key partition."""
import argparse
from ast import literal_eval
from collections import Counter
from hashlib import sha1, sha256
import json
from pathlib import Path
import re
from subprocess import run

ROOT = Path(__file__).resolve().parent
WAVE = set(range(939,952))


def read(path):
    return (ROOT/path).read_bytes()


def blob(raw):
    return sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()


def digest(rows):
    return sha256((json.dumps(rows,separators=(",",":"))+"\n").encode()).hexdigest()


def lines(path):
    return read(path).decode().splitlines()


def check_951(r):
    receipt = lines("sources/951/row29_receipt.out")
    rows = []
    for line in receipt:
        if line.startswith("ROW29 "):
            chart, counts, blocks, coeff = re.fullmatch(
                r"ROW29 ([a-f0-9]{64}) (\([^()]+\)) (\d+) ([a-f0-9]{64})",line
            ).groups()
            counts = literal_eval(counts)
            assert len(counts) == 12 and sum(counts) == int(blocks) == 121
            assert counts[0] == counts[-1] == 0
            rows.append((chart,counts,coeff))
    assert len(receipt)==203 and sum(l.startswith("RAW29 ") for l in receipt)==2
    old = {literal_eval(l[4:])[0] for l in lines("sources/928/partition14_all.out") if l.startswith("C14 ")}
    four = {literal_eval(l[6:].split(" Counter(",1)[0])[0]
            for l in lines("sources/934/lift15_four.out") if l.startswith("ROW15 ")}
    assert len(rows) == len(old) == r["all_complement_charts"]
    assert set(x[0] for x in rows) == old and len(four) == 4 and four <= old
    new = sorted(x for x in rows if x[0] not in four)
    assert len(new) == r["charts_new"]
    digits = Counter()
    for _,counts,_ in new:
        digit, = [j for j,n in enumerate(counts) if n]
        digits[str(digit)] += 1
    assert digits == r["new_chart_veto_digits"]
    assert sum(sum(x[1]) for x in new) == r["new_veto_blocks"]
    assert digest(new) == r["new_coeff_and_count_sha256"]
    assert digest([x[:2] for x in new]) == r["new_count_sha256"]
    assert receipt[-1].split()[-1] == r["new_coeff_and_count_sha256"]
    p17 = [l for l in lines("sources/937/family17_all.out") if l.startswith("CARRY17 ")]
    assert len(p17)==231 and Counter(int(l.split()[-1]) for l in p17)=={0:220,10*11**18:11}


def check_947(r, full):
    for mode in ("thick","thin"):
        got = read(f"receipts/947-{mode}.out")
        record = full[mode]
        assert record["exit_code"]==0 and record["matches_fixed_stdout"]
        assert record["stdout_sha256"]==sha256(got).hexdigest()
        assert record["stderr_sha256"]==sha256(b"").hexdigest()
        assert got==read(f"sources/947/new_keys13_{mode}.out")
    thick = lines("sources/947/new_keys13_thick.out")
    s, _, candidates, active, n12, n13, h = re.fullmatch(
        r"TOTAL (\([^()]+\)) (\([^()]+\)) (\d+) (\d+) (\d+) (\d+) ([a-f0-9]{64})",
        next(l for l in thick if l.startswith("TOTAL "))
    ).groups()
    assert literal_eval(s)==tuple(r["thick_key"])
    assert (int(candidates),int(active))==(r["thick_candidate_charts"],r["thick_live_charts"])
    assert (int(n12),int(n13))==(21*11**33,21*11**36)
    assert thick[-1]==f"LEDGER 1221 {h}"
    assert sum(l.startswith("LIVE ") for l in thick)==11

    thin = lines("sources/947/new_keys13_thin.out")
    expected={(i,-i%11,(3-4*i)%11,(5-3*i)%11,5) for i in range(11)}
    keys=[]
    for line in thin:
        if line.startswith("TOTAL "):
            key, _, charts, live, roots12, roots13, _ = re.fullmatch(
                r"TOTAL (\([^()]+\)) (\([^()]+\)) (\d+) (\d+) (\d+) (\d+) ([a-f0-9]{64})",line
            ).groups()
            keys.append(literal_eval(key))
            assert tuple(map(int,(charts,live,roots12,roots13)))==(1,0,11**30,0)
    assert len(keys)==r["thin_keys_extinct"] and set(keys)==expected
    assert "LAW (0, 0, 0, 1, 0, 0) 8" in thin
    assert sum(l.startswith("RAW ") for l in thick+thin)==3
    assert sum(l.startswith("SHIFT15 ") for l in thin)==2  # one shares a RAW coordinate digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--replay-light",action="store_true")
    parser.add_argument("--stack",type=Path)
    opts=parser.parse_args()
    manifest=json.loads(read("manifest.json"))
    pins=json.loads(read(manifest["source_map"]))
    assert pins["baseline"]["head"]==manifest["baseline_head"]
    assert set(map(int,pins["prs"]))==WAVE|{787}
    assert set(map(int,manifest["results"]))==WAVE
    files=pins["sources"]+pins["upstream"]
    by_file={x["file"]:x for x in files}
    assert len(by_file)==len(files)
    for pin in files:
        assert blob(read(pin["file"]))==pin["blob"],pin["path"]
    for n,m in pins["prs"].items():
        chosen=[x for x in pins["sources"] if x["pr"]==int(n)]
        assert m["number"]==int(n)
        assert {x["head"] for x in chosen}=={m["head_sha"]}
        assert {x["path"] for x in chosen}==set(m["selected_files"])
    if opts.stack:
        for pin in pins["stack"]:
            assert blob((opts.stack/pin["stack_file"]).read_bytes())==pin["git_blob"]

    receipts=json.loads(read(manifest["light_runs"]))
    assert set(receipts)=={str(n) for n in WAVE-{951}}|{"951-compact","951-raw"}
    for key,r in receipts.items():
        n=r["pr"]
        assert n==int(key.split("-")[0])
        argv=r["argv"]
        expected=["node",f"sources/{n}/verify.js"] if n in (940,942,945,948) else [
            "python3","-I","-S","-B",f"sources/{n}/verify.py"]
        if n==947:
            expected[-1:]=["sources/947/raw_newkeys13.py","sources/947/new_keys13_thick.out",
                           "sources/947/new_keys13_thin.out"]
        if n==951:
            name="compact29" if key=="951-compact" else "raw29_verify"
            expected[-1:]=[f"sources/951/{name}.py","sources/951/row29_receipt.out"]
        assert argv==expected
        assert by_file[argv[1] if argv[0]=="node" else argv[4]]["pr"]==n
        out=read(f"receipts/{key}.stdout")
        assert r["exit_code"]==0 and r["wall_seconds"]>=0
        assert r["stdout_sha256"]==sha256(out).hexdigest()
        assert r["stderr_sha256"]==sha256(b"").hexdigest()
        if opts.replay_light:
            done=run(argv,cwd=ROOT,capture_output=True,timeout=45)
            assert done.returncode==0 and not done.stderr and done.stdout==out,key
    check_947(manifest["results"]["947"],json.loads(read(manifest["independent_947_runs"])))
    check_951(manifest["results"]["951"])
    print(f"WAVE15 PASS {len(files)} pinned blobs, {len(receipts)} light receipts, "
          f"#947 both matched full runs, #951 exact 200-chart partition; light rerun={opts.replay_light}")


if __name__=="__main__":
    main()
