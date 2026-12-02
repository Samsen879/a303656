from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import run
import sys

ROOT=Path(__file__).resolve().parent

def load(p):
    return loads((ROOT/p).read_text())

def digest(b):
    return sha256(b).hexdigest()

def main():
    p=ArgumentParser()
    p.add_argument("--full",action="store_true")
    opt=p.parse_args()
    for file,h in load("manifest.json").items():
        assert digest((ROOT/file).read_bytes())==h,file
    src=load("source-map.json")["sources"]
    for r in src:
        raw=(ROOT/r["local"]).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==r["git_blob"],r
    receipts=load("receipt-index.json")
    assert {r["id"] for r in receipts}=={"pr-1532","pr-1536","pr-1538","independent"}
    for rec in receipts:
        assert rec["exit_code"]==0 and rec["wall_seconds"]>0
        for stream in ("stdout","stderr"):
            meta=rec[stream]
            assert digest((ROOT/meta["path"]).read_bytes())==meta["sha256"],rec
        if opt.full:
            out=run([sys.executable,*rec["argv"][1:]],cwd=ROOT/rec["cwd"],
                    capture_output=True,check=True)
            for stream in ("stdout","stderr"):
                assert digest(getattr(out,stream))==rec[stream]["sha256"],rec

    ind=(ROOT/"receipts/independent.stdout").read_text().splitlines()
    assert ind[:2]==["TU 512 6","FANO_MINORS (0, 1, 3, 6) (0, 1, 2, 3) -2"]
    vals=load("native-valuations.json")
    pinned=(ROOT/"receipts/pr-1536.stdout").read_text().splitlines()
    assert pinned==[str(row["prime"])+" "+"".join(map(str,row["row"])) for row in vals]
    assert [s for s in ind if s.startswith("VALUATIONS ")]==[
        "VALUATIONS "+str(row["prime"])+" "+" ".join(map(str,row["row"])) for row in vals]
    flat=[a for row in vals for a in row["row"]]
    assert len(flat)==49 and flat.count(1)==28 and flat.count(0)==21
    assert ind[-1].startswith("CORRIDOR [1, 3, 5, 1, 11, 5, 2129, 33] 351285 50736 22197")
    h91=(ROOT/"receipts/pr-1538.stdout").read_text()
    assert "PASS: 9 integer identities +47 coprime negative blocks" in h91
    assert "PASS: protected 463 vetoes the entire fixed phase" in h91
    scope=load("scope.json")
    for number,r in scope["results"].items():
        assert {s["head"] for s in src if str(s["pr"])==number}=={r["head"]}
    inherited=ROOT/"../wave-113/scope.json"
    if inherited.is_file():
        prior=loads(inherited.read_text())["best"]
        assert all(scope["best"][k]==prior[k] for k in
                   ("pr","head","overall_numerator","fixed_mod216_numerator","denominator","worst_classes"))
    print(f"Wave 114 PASS: {len(src)} pinned blobs, {len(receipts)} receipts, {len(flat)} exact native valuations")

if __name__=="__main__":
    main()
