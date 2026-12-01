"""Verify the immutable Wave 304 evidence, optionally rerunning GMP and Python."""
import argparse
from hashlib import sha1,sha256
import json
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent
BASE="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={2445:"e9b35bbfda673d9c722c7a28a0c292e5795b37f7",
       2446:"2f939fcd3199ab70bc28166ea890984c895c93ea"}


def raw(path):
    return (ROOT/path).read_bytes()


def run(path):
    return subprocess.check_output([sys.executable,"-IB",str(ROOT/path)])


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--full",action="store_true")
    p.add_argument("--cxx",default="g++")
    opts=p.parse_args()
    manifest=json.loads(raw("manifest.json"))
    assert set(manifest)=={f.relative_to(ROOT).as_posix() for f in ROOT.rglob("*")
                           if f.is_file() and f.name!="manifest.json"}
    for f,d in manifest.items():
        assert sha256(raw(f)).hexdigest()==d,f
    assert manifest["sources/protected_h91.py"]=="5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"
    idx=json.loads(raw("indices/heads.json"))
    assert {r["pr"]:r["head"] for r in idx["primary"]}==HEADS
    refs=HEADS|{r["pr"]:r["head"] for r in idx["dependencies"]}
    assert all(r["base"]==BASE for rows in idx.values() for r in rows)
    scope=json.loads(raw("indices/scope.json"))
    assert scope["frozen_main"]==BASE and scope["remote_writes"] is False
    assert set(map(int,scope["dependencies"]))==set(HEADS)
    assert all(q in refs for ps in scope["dependencies"].values() for q in ps)

    pins=json.loads(raw("indices/blob-pins.json"))+json.loads(raw("indices/dependency-blobs.json"))
    assert len(pins)==13
    for r in pins:
        assert refs[r["pr"]]==r["ref"]
        f=Path("sources")/str(r["pr"])/Path(r["path"]).name
        b=raw(f)
        assert sha1(f"blob {len(b)}".encode()+bytes(1)+b).hexdigest()==r["sha"],f

    cpp=raw("sources/2445/replay.cpp")
    for label in (b"E",b"S"):
        v=re.search(rb'const Z '+label+rb'\("(\d+)"\);',cpp)[1]
        assert v==raw(f"sources/2438/{label.decode()}.txt").strip()
    for n in HEADS:
        assert raw(f"receipts/{n}.txt")==raw(f"sources/{n}/root-receipt.txt")
    assert raw("receipts/2445.txt")==b"20 labels, signed join and saturated 163^2 passed\n"
    assert raw("receipts/protected.txt").endswith(b"protected 9/47/e73 checked\n")
    d13=raw("receipts/2446.txt")
    assert d13.startswith(b"[(1346, 880), (0, 0), (428, 283), (2, 0)]")
    assert b"(25, 42)" in d13
    independent=raw("receipts/independent.txt").splitlines()
    assert len(independent)==4
    assert d13[d13.index(b"]")+2:].rstrip()==independent[3].removeprefix(b"sole-witness counts ")
    assert independent[2]==b"1776 to 1163 by direct bounded composite tests; 18 disjoint sole-witness test sets"
    print(f"PASS {len(manifest)} content seals, {len(pins)} Git blob pins, and exact arithmetic receipts",flush=True)

    if opts.full:
        for f,r in (("independent.py","independent"),("sources/2446/replay.py","2446"),
                    ("sources/protected_h91.py","protected")):
            assert run(f)==raw(f"receipts/{r}.txt"),f
            print("PASS "+f,flush=True)
        with TemporaryDirectory() as temp:
            dest=Path(temp)/"replay"
            subprocess.check_call([opts.cxx,"-std=c++17","-O2",str(ROOT/"sources/2445/replay.cpp"),
                                   "-lgmpxx","-lgmp","-o",str(dest)])
            assert subprocess.check_output([str(dest)])==raw("receipts/2445.txt")
        print("PASS full pinned GMP and Python plus independent and protected controls",flush=True)


if __name__=="__main__":
    main()
