"""Check the sealed Wave 302 sources, and optionally rerun all exact replays."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parent
BASE="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={
    2440:"33f1e064a71ffc790e3e97b6de8ddcf5e19eb978",
    2441:"87f0e8f67a4c337e6bd06c71c7d8d096cf6ab11b",
    2442:"9ddf4ab5b76575419e38788ed7a1ca7a4870e541",
    2437:"9ac5fb49aebcc9765a95f7dbe0d57edcf4813da5",
}
SIGNED_HEAD="c69cfc012bad8cfee2b176cc1f9437c464b22726"


def raw(p):
    return (ROOT/p).read_bytes()


def run(script,*args):
    return subprocess.check_output([sys.executable,"-IB",str(ROOT/script),*args])


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--full",action="store_true")
    options=p.parse_args()
    manifest=json.loads(raw("manifest.json"))
    assert set(manifest)=={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
                           if p.is_file() and p.name!="manifest.json"}
    for path,d in manifest.items():
        assert sha256(raw(path)).hexdigest()==d,path
    idx=json.loads(raw("indices/heads.json"))
    assert {r["pr"]:r["head"] for r in idx["primary"]}==HEADS
    all_heads=HEADS|{p["pr"]:p["head"] for p in idx["dependencies"]}
    assert all(r["base"]==BASE for slot in ("primary","dependencies") for r in idx[slot])
    assert idx["wave_301_signed_prefix"]=={"pr":2437,"head":SIGNED_HEAD,"base":BASE}
    scope=json.loads(raw("indices/scope.json"))
    assert scope["frozen_main"]==BASE and scope["remote_writes"] is False
    assert all(n in all_heads for edges in scope["dependencies"].values() for n in edges)

    primary=json.loads(raw("indices/blob-pins.json"))
    dependencies=json.loads(raw("indices/dependency-blobs.json"))
    prior=json.loads(raw("indices/prior-2437-blobs.json"))
    assert len(primary)==13 and len(dependencies)==10 and len(prior)==3
    for r in primary+dependencies+prior:
        expected=SIGNED_HEAD if r in prior else all_heads[r["pr"]]
        assert r["ref"]==expected
        b=raw(Path("sources")/str(r["pr"])/Path(r["path"]).name)
        assert sha1(f"blob {len(b)}".encode()+bytes(1)+b).hexdigest()==r["sha"],r
    assert {r["path"]:r["sha"] for r in prior}=={
        r["path"]:r["sha"] for r in primary if r["pr"]==2437 and "sparse" not in r["path"].lower()}

    signed=raw("receipts/2437-signed-wave301.txt")
    sparse=raw("receipts/2437-sparse.txt")
    assert sparse.replace(b"sparse exact equal addresses 58176 1273 191 6 2 1078\n",b"",1)==signed
    assert signed+b"PASS\n"==raw("sources/2437/root-receipt.txt")
    rank=raw("receipts/2440-rank.txt")
    assert rank==b"[[12, 0, 7, 0], [11, 0, 2, 0]]\n"
    assert 2*rank==raw("sources/2440/root-receipt.txt")
    assert b"55,28 -> 23,9; all 32 divisions fail" in raw("receipts/independent.txt")
    assert b"twist point counts 23,13" in raw("receipts/independent.txt")
    assert b"2113204309140394 24401435809777028 110588325840801657" in raw("receipts/terminal.txt")
    assert raw("receipts/2441.txt")==b"PASS pinned primitive-completion ledger\n"
    assert raw("receipts/2442.txt")==b"PASS pinned literal block-lift controls\n"
    print(f"PASS {len(manifest)} content hashes, 26 immutable Git blob reads and preserved Wave 301 head",flush=True)

    if options.full:
        jobs={
            "sources/2440/rank_replay.py": (rank,()),
            "sources/2440/same_limb.py": (b"",()),
            "sources/2441/replay.py": (b"",()),
            "sources/2442/replay.py": (b"",()),
            "sources/2437/replay_sparse.py": (sparse,(str(ROOT/"sources/2419"),)),
            "independent.py": (raw("receipts/independent.txt"),()),
            "terminal.py": (raw("receipts/terminal.txt"),()),
        }
        with ThreadPoolExecutor(max_workers=4) as pool:
            queued={k:pool.submit(run,k,*a) for k,(e,a) in jobs.items()}
            for k,job in queued.items():
                assert job.result()==jobs[k][0],k
                print("PASS "+k,flush=True)
        print("PASS all seven pinned or independent exact replays",flush=True)


if __name__=="__main__":
    main()
