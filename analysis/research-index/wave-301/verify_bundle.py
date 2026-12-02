"""Verify the local Wave 301 audit and optionally rerun Python and GMP."""
import argparse
import ast
from hashlib import sha1,sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent
BASE="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={
    2437:"c69cfc012bad8cfee2b176cc1f9437c464b22726",
    2438:"3e923bc7d785e3475c79b75a23926353aed23c5f",
    2439:"d344539e53e45a6f85c1c60ade37af9298662990",
}


def raw(f):
    return (ROOT/f).read_bytes()


def run(f,*args):
    return subprocess.check_output([sys.executable,"-IB",str(ROOT/f),*args])


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    parser.add_argument("--cxx",default="g++")
    options=parser.parse_args()
    manifest=json.loads(raw("manifest.json"))
    assert set(manifest)=={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
                           if p.is_file() and p.name!="manifest.json"}
    for f,d in manifest.items():
        assert sha256(raw(f)).hexdigest()==d,f
    assert manifest["sources/protected_h91.py"]=="5a1e64ef53410a871eaf9620fff63d2d1a570e44048910364d309854cf57fa70"

    index=json.loads(raw("indices/heads.json"))
    assert {p["pr"]:p["head"] for p in index["primary"]}==HEADS
    all_heads=HEADS|{p["pr"]:p["head"] for p in index["dependencies"]}
    assert all(p["base"]==BASE for rows in index.values() for p in rows)
    scope=json.loads(raw("indices/scope.json"))
    assert scope["frozen_main"]==BASE and scope["remote_writes"] is False
    assert set(map(int,scope["dependency_edges"]))==set(HEADS)
    assert all(n in all_heads for edges in scope["dependency_edges"].values() for n in edges)

    pins=json.loads(raw("indices/blob-pins.json"))+json.loads(raw("indices/dependency-blobs.json"))
    assert len(pins)==23
    for p in pins:
        assert all_heads[p["pr"]]==p["ref"]
        f=Path("sources")/str(p["pr"])/Path(p["path"]).name
        data=raw(f)
        assert sha1(f"blob {len(data)}".encode()+bytes(1)+data).hexdigest()==p["sha"],f

    prior=ast.parse(raw("sources/2420/changed_origin_control.py"))
    for node in prior.body[1:3]:
        assert isinstance(node,ast.Assign)
        which=node.targets[0].id
        assert which in ("E","S")
        assert int(raw(f"sources/2438/{which}.txt"))==ast.literal_eval(node.value)

    join=raw("receipts/2437.txt")
    assert join+b"PASS\n"==raw("sources/2437/root-receipt.txt")
    assert join.splitlines()[-2:]==[
        b"92608d50f00736b27341bd0920ba0df0ebff0ec9b2c235484f8efc57df1c8ebb",
        b"b13f567f050f46933ffe3766183809f60cb3279aed2dfcb5745d50b4d8331fc8"]
    assert raw("receipts/2438.txt")==raw("sources/2438/root-receipt.txt")==b"2589318 1\n"
    assert raw("receipts/independent-gmp.txt")==b"independent Pell/linear recurrence 2589318 1\n"
    assert raw("receipts/protected.txt").endswith(b"protected 9/47/e73 checked\n")
    assert raw("receipts/2439.txt")==raw("sources/2439/root-receipt.txt")
    assert b"1078 valid, 316 inert survivors, two tags" in raw("receipts/independent-join.txt")
    assert b"exact three-branch 189377 control" in raw("receipts/independent-h91.txt")
    assert b"local pole collision locus, full-depth shared fiber" in raw("receipts/independent-q4.txt")
    print(f"PASS {len(manifest)} content hashes, {len(pins)} Git blob pins and exact receipts",flush=True)

    if options.full:
        assert run("sources/2437/replay.py",str(ROOT/"sources/2419"))==join
        assert run("sources/2439/replay.py")==raw("receipts/2439.txt")
        assert run("sources/protected_h91.py")==raw("receipts/protected.txt")
        for key in ("join","h91","q4"):
            assert run("independent.py",key)==raw(f"receipts/independent-{key}.txt"),key
        args=[raw(f"sources/2438/{k}.txt").decode().strip() for k in ("E","S")]
        with TemporaryDirectory() as temp:
            for f,r in (("sources/2438/check.cpp","2438"),("independent_gmp.cpp","independent-gmp")):
                exe=Path(temp)/r
                subprocess.check_call([options.cxx,"-O2",str(ROOT/f),"-lgmpxx","-lgmp","-o",str(exe)])
                assert subprocess.check_output([str(exe),*args])==raw(f"receipts/{r}.txt"),f
        print("PASS all pinned Python and GMP replays, both independent implementations and protected controls",flush=True)


if __name__=="__main__":
    main()
