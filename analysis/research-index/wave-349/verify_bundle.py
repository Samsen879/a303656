"""Offline verifier of the Wave 349 compact audit and cold Lean option."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from pathlib import Path
from subprocess import check_output
import json
import os
import re
import sys

HERE=Path(__file__).resolve().parent
OLD=HERE/"sources/wave-348"
HEADS={
    "2790":"910235b00ee22e5b9322266679ee0b4531e167ae",
    "2791":"6fe0a069a3c1f804ee857b997fc5055f9de842dd",
    "2792":"26832d368733bf1a9aab811764879591a6e2efd5",
}


def bytes_(p):
    return (HERE/p).read_bytes()


def read(p):
    return json.loads(bytes_(p))


def sha(raw):
    return sha256(raw).hexdigest()


def blob(raw):
    return sha1(f"blob {len(raw)}".encode()+b"\0"+raw).hexdigest()


def check():
    m=read("manifest.json")
    all_paths={p.relative_to(HERE).as_posix() for p in HERE.rglob("*")
               if p.is_file() and p!=HERE/"manifest.json"}
    assert set(m)==all_paths
    for p,h in m.items():
        assert sha(bytes_(p))==h,p
    pins=read("indices/immutable-pins.json")
    assert len(pins)==24
    for r in pins:
        b=bytes_(r["file"])
        assert (sha(b),blob(b),len(b))==(r["sha256"],r["blob"],r["size"])
        assert HEADS[str(r["pr"])]==r["ref"]
        assert r["file"]==f"sources/{r['pr']}/{Path(r['path']).name}"
    for n in HEADS:
        for l in bytes_(f"sources/{n}/SHA256SUMS").decode().splitlines():
            h,p=l.split()
            assert sha(bytes_(f"sources/{n}/{p}"))==h
    for p1,p2 in [
        ("2790/ODD_INPUT.md","wave-348/sources/2788/INDIVIDUAL_INPUT.md"),
        ("2790/chart_controls.py","wave-348/sources/2784/chart_controls.py"),
        ("2792/PAIR_INPUT.md","2790/PROOF.md"),("2792/ODD_INPUT.md","2790/ODD_INPUT.md"),
        ("2792/order_input.py","wave-348/sources/2788/order_input.py"),
        ("2792/allocation_input.py","wave-348/sources/2788/allocation_input.py"),
    ]:
        assert bytes_("sources/"+p1)==bytes_("sources/"+p2)
    rel=read("indices/release-readback.json")
    assert (rel["head"],rel["tree"],rel["subtree"],rel["tree_path_count"])==(
        "b9c161b0c123e0873f01b462f4d247d68f3c307c","fc018a1ccb558e0940b0c65eea25839bc55ee761",
        "c7f0bf32fbfc87961a2b1c69ff2ddab43c764a01",86)
    old_manifest=read(OLD/"manifest.json")
    assert blob(bytes_(OLD/"manifest.json"))=="fea27c16c1f9efd7b7d29237933698794a515acb"
    assert len(rel["covered_paths"])==12
    for p,h in rel["covered_paths"].items():
        b=bytes_(OLD/p)
        assert blob(b)==h
        if p!="manifest.json":
            assert sha(b)==old_manifest[p]
    old=read(OLD/"index/followup-dependencies-348.json")
    g=read("index/followup-dependencies-349.json")
    assert g["heads"]==HEADS and g["main"]==old["main"]=="21ca85cc4eb2058ea165ceedabeb60425532a54d"
    assert g["preceding_local_seal"]=="4896245af7cfcd599124623dfb2f92af610a5103" and g["release_side"]==rel
    assert g["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert g["public_definition"]==old["public_definition"]
    assert g["upstream_pins"]=={**old["upstream_pins"],**old["heads"]}
    pairs=[(2790,2784),(2790,2778),(2791,2788),(2792,2790),(2792,2788),(2792,2776),
           (2792,2778),(2792,2780),(2792,2743)]
    assert [tuple(e[:2]) for e in g["edges"][:len(pairs)]]==pairs and g["edges"][len(pairs):]==old["edges"]
    for f in ("best-onsets.md","best-onsets.json"):
        assert bytes_(f"index/{f}")==bytes_(OLD/f"index/{f}")
    c=read("index/certificates.json");new=c.pop("wave-349")
    assert c==read(OLD/"index/certificates.json") and set(new)==set(HEADS)
    assert new["2792"]["support_liminf_percent"]=="89.58281042" and new["2792"]["explicit_onset"] is None
    assert not new["2792"]["pointwise"]
    lean=bytes_("receipts/2791-lean.txt").decode().splitlines()
    assert sum(" depends on axioms:" in x or x.endswith("does not depend on any axioms") for x in lean)==39
    assert "PASS direct divisor sum, grouped divisor sum and ordered expansion equal 871/121500" in lean
    r=bytes_("sources/2792/ROOT_REPLAY.txt").decode()
    allcaps=re.findall(r"mod-60 class +(\d+): \[0\.(\d{9}), 0\.(\d{9})\]",r)
    assert [int(j) for j,_,_ in allcaps]==list(range(60))
    assert new["2792"]["moments_scale"]==10**9
    assert new["2792"]["moments_brackets"]==[[int(a),int(b)] for _,a,b in allcaps]
    print("Wave 349 immutable manifest and frozen frontier verified",len(m),flush=True)


def replay():
    checks=(("sources/2790/verify.py","-B","sources/2790/ROOT_REPLAY.txt"),
            ("sources/2792/verify.py","-B","sources/2792/ROOT_REPLAY.txt"),
            ("independent.py","-IB","receipts/independent.txt"))
    def run(job):
        p,flag,out=job
        f=HERE/p
        assert check_output([sys.executable,flag,f.name],cwd=f.parent)==bytes_(out),p
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(run,checks))
    print("Fixed-pair controls, all 60 directed intervals, ordered fixture and support replay passed",flush=True)


def cold(lean):
    b=check_output(["sh","replay.sh"],cwd=HERE/"sources/2791",env={**os.environ,"LEAN":str(lean.resolve())})
    first,_,rest=b.partition(b"\n")
    assert b"version 4.28.0," in first and b"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b" in first
    assert rest==bytes_("receipts/2791-lean.txt").partition(b"\n")[2]
    print("Cold Lean 2791 passed all 39 axiom checks and the 871/121500 fixture",flush=True)


if __name__=="__main__":
    assert __debug__
    p=ArgumentParser()
    p.add_argument("--run",action="store_true")
    p.add_argument("--lean",type=Path)
    a=p.parse_args()
    check()
    if a.run:
        replay()
    if a.lean:
        cold(a.lean)
