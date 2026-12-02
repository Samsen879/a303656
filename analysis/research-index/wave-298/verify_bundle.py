"""Validate the local Wave 298 seal and optionally rerun the proof controls."""
import argparse
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
FROZEN = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS = {
    2423: "4230fa302674d774816f3a0f7d2ad047c2fda462",
    2424: "c2762533a7616b9632acc134a6d2376b46fbc9e5",
    2425: "6bb9adf6bb4b002b22ddfeb7959193388e295b4a",
    2426: "50a287b71ecffef52020d9122a8ffcc5bffb0024",
}


def read(path):
    return (ROOT/path).read_bytes()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    parser.add_argument("--node", default="node")
    opts = parser.parse_args()
    manifest = json.loads(read("manifest.json"))
    assert set(manifest) == {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
                             if p.is_file() and p.name != "manifest.json"}
    for path, sha in manifest.items():
        assert sha256(read(path)).hexdigest() == sha, path

    index = json.loads(read("indices/heads.json"))
    assert {row["pr"]:row["head"] for row in index["primary"]} == HEADS
    deps = {row["pr"]:row["head"] for row in index["dependencies"]}
    assert all(row["base"] == FROZEN for rows in index.values() for row in rows)
    scope = json.loads(read("indices/scope.json"))
    assert scope["frozen_main"] == FROZEN and scope["remote_writes"] is False
    assert set(map(int,scope["dependency_edges"])) == set(HEADS)
    assert all(pr in deps for edges in scope["dependency_edges"].values() for pr in edges)

    pins = json.loads(read("indices/blob-pins.json"))
    evidence = json.loads(read("indices/dependency-blobs.json"))
    assert len(pins) == 12 and len(evidence) == 5
    for row in pins + evidence:
        pr = row["pr"]
        assert row["ref"] == (HEADS | deps)[pr], row
        path = row.get("local",f"sources/{pr}/{Path(row['path']).name}")
        raw = read(path)
        assert sha1(f"blob {len(raw)}".encode()+bytes(1)+raw).hexdigest() == row["sha"], path

    for n in (2423,2424,2425):
        assert read(f"receipts/{n}.txt") == read(f"sources/{n}/root-receipt.txt")
    sharp = read("receipts/2423.txt").splitlines()
    assert sharp[:2] == [b"73 3956 15824 100 1150 32", b"181 3956 15824 100 1150 32"]
    assert sharp[2:] == [b"native local 5 15", b"native local 13 48",
                         b"native local 17 64", b"native local 29 112"]
    assert b"741350529927283 725584069340994832 870192900079724050336190" in read("receipts/2425.txt")
    shell = {"out":[[16,8],[16,8],[0,0]],"matches":24}
    assert json.loads(read("receipts/2426.json")) == json.loads(read("sources/2426/root-receipt.json")) == shell
    independent = read("receipts/independent.txt")
    assert len(independent.splitlines()) == 4
    assert b"39158-prime panel, uncompressed group DP" in independent
    print(f"PASS {len(manifest)} content hashes, 17 Git blobs, dependency graph, and all recorded results", flush=True)

    if opts.full:
        for n in (2423,2424,2425):
            out = subprocess.check_output([sys.executable,"-IB",str(ROOT/f"sources/{n}/replay.py")])
            assert out == read(f"receipts/{n}.txt"), n
        out = subprocess.check_output([opts.node,str(ROOT/"sources/2426/replay.js")])
        assert json.loads(out) == shell
        out = subprocess.check_output([sys.executable,"-IB",str(ROOT/"independent.py")])
        assert out == independent
        print("PASS all four fresh pinned replays and the fresh independent checker", flush=True)


if __name__ == "__main__":
    main()
