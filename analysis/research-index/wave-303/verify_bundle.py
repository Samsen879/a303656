"""Verify the immutable Wave 303 inputs and replay exact controls."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
BASE="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={2443:"86ad93170c2bc79e5696dd59cea9077197d1d6de",
       2444:"1c8a93834c4f9e07e62276311122bf0cacac336f"}


def raw(f):
    return (ROOT/f).read_bytes()


def run(f):
    return subprocess.check_output([sys.executable,"-IB",str(ROOT/f)])


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--full",action="store_true")
    opts=parser.parse_args()
    manifest=json.loads(raw("manifest.json"))
    assert set(manifest)=={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
                           if p.is_file() and p.name!="manifest.json"}
    for path,digest in manifest.items():
        assert sha256(raw(path)).hexdigest()==digest,path
    idx=json.loads(raw("indices/heads.json"))
    assert {p["pr"]:p["head"] for p in idx["primary"]}==HEADS
    assert all(r["base"]==BASE for rows in idx.values() for r in rows)
    refs=HEADS|{p["pr"]:p["head"] for p in idx["dependencies"]}
    scope=json.loads(raw("indices/scope.json"))
    assert scope["frozen_main"]==BASE and scope["remote_writes"] is False
    assert set(map(int,scope["dependencies"]))==set(HEADS)
    assert all(p in refs for ps in scope["dependencies"].values() for p in ps)

    pins=json.loads(raw("indices/blob-pins.json"))+json.loads(raw("indices/dependency-blobs.json"))
    assert len(pins)==16
    for p in pins:
        assert refs[p["pr"]]==p["ref"]
        f=Path("sources")/str(p["pr"])/Path(p["path"]).name
        b=raw(f)
        assert sha1(f"blob {len(b)}".encode()+bytes(1)+b).hexdigest()==p["sha"],f

    for n in HEADS:
        assert raw(f"receipts/{n}.txt")==raw(f"sources/{n}/root-receipt.txt")
    assert raw("receipts/2443.txt")==b"Both native phases and both sharp endpoint conventions\n"
    assert raw("receipts/2444.txt")==2*b"[[12, 0, 7, 0], [11, 0, 2, 0]]\n"
    assert raw("receipts/independent-q4.txt").splitlines()==[
        b"exact signed transfer, shared cofactor, and 677 complete mean plus every additive transform",
        b"both sharp angular intervals by binary search, physical atoms, and exact exponent margins"]
    assert raw("receipts/independent-d13.txt").splitlines()[-3:]==[
        b"crossed CRT control [19486] [0]",
        b"both native signs recover the original exact allocation from both limbs",
        b"independent 23 negative and 9 positive gcd probes; no remaining cofactor divisions"]
    print(f"PASS {len(manifest)} content seals, {len(pins)} Git blob pins, and all receipts",flush=True)

    if opts.full:
        jobs={"sources/2443/replay.py":"2443","sources/2444/replay.py":"2444",
              "independent_q4.py":"independent-q4","independent_d13.py":"independent-d13"}
        with ThreadPoolExecutor(max_workers=4) as pool:
            runs={script:pool.submit(run,script) for script in jobs}
            for script,job in runs.items():
                assert job.result()==raw(f"receipts/{jobs[script]}.txt"),script
                print("PASS "+script,flush=True)
        print("PASS both pinned and both independent replays",flush=True)


if __name__=="__main__":
    main()
