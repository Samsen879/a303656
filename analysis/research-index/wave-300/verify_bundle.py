"""Verify the Wave 300 seal, optionally rerunning every source and control."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
BASE = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS = {
    2433:"b8a7486d7c28cebf72665eb708f4b8621ba61e7d",
    2434:"b2852387ddf900fea27db3a20647af1c517be889",
    2435:"cd8a941aed095418d28662068ef50228d78f61c9",
    2436:"49801bc335ad0f670d84814a701dca9aea44ee13",
}


def read(path):
    return (ROOT/path).read_bytes()


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--full",action="store_true")
    opts=p.parse_args()
    manifest=json.loads(read("manifest.json"))
    inventory={f.relative_to(ROOT).as_posix() for f in ROOT.rglob("*")
               if f.is_file() and f.name!="manifest.json"}
    assert set(manifest)==inventory
    for name,h in manifest.items():
        assert sha256(read(name)).hexdigest()==h,name

    index=json.loads(read("indices/heads.json"))
    assert {p["pr"]:p["head"] for p in index["primary"]}==HEADS
    deps={p["pr"]:p["head"] for p in index["dependencies"]}
    assert all(p["base"]==BASE for rows in index.values() for p in rows)
    scope=json.loads(read("indices/scope.json"))
    assert scope["frozen_main"]==BASE and scope["remote_writes"] is False
    assert set(map(int,scope["dependency_edges"]))==set(HEADS)
    assert all(pr in deps or pr in HEADS for ps in scope["dependency_edges"].values() for pr in ps)

    pins=json.loads(read("indices/blob-pins.json"))+json.loads(read("indices/dependency-blobs.json"))
    assert len(pins)==19
    for row in pins:
        assert (HEADS|deps)[row["pr"]]==row["ref"]
        name=Path("sources")/str(row["pr"])/Path(row["path"]).name
        data=read(name)
        assert sha1(f"blob {len(data)}".encode()+bytes(1)+data).hexdigest()==row["sha"],name

    assert read("receipts/2433.txt")==read("sources/2433/root-receipt.txt")
    assert read("receipts/2433-norm.txt").count(b"1 True 3\n")==2
    wide=read("receipts/2434.txt").splitlines()
    assert wide==[b"73 local CRT gate [64, 36, 15, 48] product 1658880",
                  b"181 local CRT gate [64, 36, 15, 48] product 1658880",
                  b"73 live original large lift 7438",b"181 live original large lift 7438"]
    assert read("receipts/2435.txt")==b"native split double-pole phases, shared modulus 25, and all power budgets verified\n"
    assert read("receipts/2436.txt")==b"native finite residue and exact primitive/panel-only identities verified\n"
    separate=read("receipts/independent.txt")
    assert len(separate.splitlines())==3
    assert b"literal phase lengths from directed logs, exact nonzero residue" in separate
    print(f"PASS {len(manifest)} exact content seals, {len(pins)} Git blobs, dependencies, and receipts",flush=True)
    if opts.full:
        jobs=[(f"sources/{n}/replay.py",f"receipts/{n}.txt") for n in HEADS]
        jobs+=[("sources/2433/independent_norm.py","receipts/2433-norm.txt"),
               ("independent.py","receipts/independent.txt")]
        for script,receipt in jobs:
            out=subprocess.check_output([sys.executable,"-IB",str(ROOT/script)])
            assert out==read(receipt),script
        print("PASS four primary replays, companion H91 norm, and all independent checks",flush=True)


if __name__=="__main__":
    main()
