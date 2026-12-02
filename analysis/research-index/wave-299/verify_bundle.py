"""Validate Wave 299 and optionally rerun each archived or replacement check."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
BASE = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS = {
    2427:"78ba867c630aaf195350048cc93fc48190aba863",
    2428:"4062db1ad10a5d520a1b6e48742ab7612856236f",
    2429:"7020be76762446edcebbb89f5fc6b137a47caab0",
    2430:"9527dedc8145ec36298878aa70c53e868ff3ee45",
    2431:"8d2fb4952f9117a4e8eaffd88c176b708471ed5d",
    2432:"fb986492bbf6e5602969e9a3965c4e00d820f260",
}


def raw(path):
    return (ROOT/path).read_bytes()


def job(script, *args):
    return subprocess.check_output([sys.executable, "-IB", str(ROOT/script), *args])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--full",action="store_true")
    opts = p.parse_args()
    manifest = json.loads(raw("manifest.json"))
    inventory = {f.relative_to(ROOT).as_posix() for f in ROOT.rglob("*")
                 if f.is_file() and f.name != "manifest.json"}
    assert set(manifest)==inventory
    for path, expected in manifest.items():
        assert sha256(raw(path)).hexdigest()==expected,path
    index = json.loads(raw("indices/heads.json"))
    assert {p["pr"]:p["head"] for p in index["primary"]}==HEADS
    refs = HEADS|{p["pr"]:p["head"] for p in index["dependencies"]}
    assert all(p["base"]==BASE for rows in index.values() for p in rows)
    scope = json.loads(raw("indices/scope.json"))
    assert scope["frozen_main"]==BASE and scope["remote_writes"] is False
    assert set(map(int,scope["dependency_edges"]))==set(HEADS)
    assert all(n in refs for edges in scope["dependency_edges"].values() for n in edges)
    pins = json.loads(raw("indices/blob-pins.json")) + json.loads(raw("indices/dependency-blobs.json"))
    assert len(pins)==28
    for pin in pins:
        assert refs[pin["pr"]]==pin["ref"]
        path=Path("sources")/str(pin["pr"])/Path(pin["path"]).name
        data=raw(path)
        assert sha1(f"blob {len(data)}".encode()+bytes(1)+data).hexdigest()==pin["sha"],path
    script = b"".join(raw(f"sources/2427/replay-part-{i}.txt") for i in range(1,4))
    assert script==raw("replay-2427.py")
    assert sha256(script).hexdigest()=="585c3b6d1bec725e6226b3a4692c7b953098cb65ce4c3d30389b2a1dea1f9363"

    for n in (2427,2428,2429,2431,2432):
        assert raw(f"receipts/{n}.txt")==raw(f"sources/{n}/root-receipt.txt")
    first=raw("receipts/2427.txt")
    assert b"cover (29127, 361)" in first and b"lost-band mutation rejected" in first
    assert b"true order 19486 reflection 25734 rejected" in first
    assert b"true order 43789 reflection 1431 rejected" in first
    shell = {"out":{"73":2073600,"181":2073600},"goodPrimeBranchTerms":48,
             "goodPrimeGateHits":46,"dup":[[2,8],[11,5]]}
    assert shell==json.loads(raw("receipts/2430.json"))==json.loads(raw("sources/2430/root-receipt.json"))
    assert raw("receipts/2431.txt")==b"73 3 3 55\n181 0 3 55\n"
    assert raw("receipts/2432.txt")==b"[11, 0, 4, 0]\n"
    assert b"terminal anchor independent odd sieve 14146529784591100810" in raw("receipts/independent.txt")
    print(f"PASS {len(manifest)} content hashes, {len(pins)} Git blobs, dependencies, and receipts",flush=True)

    if opts.full:
        assert job("replay-2427.py")==raw("receipts/2427.txt")
        assert job("sources/2428/replay.py",str(ROOT/"sources/2419"))==raw("receipts/2428.txt")
        for n in (2429,2431,2432):
            assert job(f"sources/{n}/replay.py")==raw(f"receipts/{n}.txt"),n
        assert job("independent.py")==raw("receipts/independent.txt")
        node = shutil.which("node")
        if node:
            assert json.loads(subprocess.check_output([node,str(ROOT/"sources/2430/replay.js")]))==shell
            print("PASS all six fresh archived replays plus the independent Python checks",flush=True)
        else:
            print("PASS all fresh Python replays and independent checks; archived JavaScript replay skipped",flush=True)


if __name__=="__main__":
    main()
