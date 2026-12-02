"""Verify the Wave 351 sealed delta and optional Lean and receipt replays."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import os
import sys

HERE = Path(__file__).resolve().parent
PRED = "sources/wave-350"
HEADS = {
    "2796": "f45ca5acd5bd3ec276a54e52b1c3d2211480c2f7",
    "2797": "f0c940c529166d2423a35159e66d8c49906afb24",
    "2798": "05cf2474faef88fefd358a819270b27b7b23d96b",
    "2799": "a72653c2f996b7db8ff61b849a556d103fc5d0b7",
}
ARCHIVE = "07b91c2cbefa8d90756b886a1fb039f7ed1630a5c2331f3e9580949f59d003df"
RESULT = "f1439d42b76c82c2f22eb404f3cff4f531cca31e4510add277bfa2ffa21aea7d"
CHECKPOINT = "ca2da12fd8685ae24ffc024db8f76d8edd4a3dfb1d6dff35e1251a1d44cf0450"
PYTHON = [sys.executable, "-IB"]


def raw(p):
    return (HERE / p).read_bytes()


def load(p):
    return loads(raw(p))


def sha(b):
    return sha256(b).hexdigest()


def blob(b):
    return sha1(f"blob {len(b)}".encode() + b"\0" + b).hexdigest()


def check_sources():
    manifest = load("manifest.json")
    paths = {p.relative_to(HERE).as_posix() for p in HERE.rglob("*")
             if p.is_file() and p != HERE / "manifest.json"}
    assert set(manifest) == paths
    assert not any("whole-" in p or p.endswith(".zip") for p in paths)
    for p, h in manifest.items():
        assert sha(raw(p)) == h, p
    pins = load("indices/immutable-pins.json")
    assert len(pins) == len({r["file"] for r in pins}) == 49
    for r in pins:
        b = raw(r["file"])
        assert (len(b), sha(b), blob(b)) == (r["size"], r["sha256"], r["blob"])
        assert r["ref"] == HEADS[str(r["pr"])]
        assert r["file"] == f"sources/{r['pr']}/" + r["path"].split("/", 2)[-1]
    for n in HEADS:
        for l in raw(f"sources/{n}/SHA256SUMS").decode().splitlines():
            h, p = l.split()
            assert sha(raw(Path(f"sources/{n}") / p)) == h, (n,p)
    reused = load("indices/reused-2789.json")
    assert {r["file"] for r in reused} == {"sources/2796/MatrixCRT.lean", "sources/2796/ProductCount.lean"}
    for r in reused:
        b = raw(r["file"])
        assert (len(b), sha(b), blob(b)) == (r["size"], r["sha256"], r["blob"])
        assert r["pr"] == 2789 and r["ref"] == "f22440bef4fc1e7b7ff5ce081f65f4f4475b5de0"


def check_index():
    release = load("indices/release-readback.json")
    assert (release["head"], release["tree"], release["subtree"], release["tree_path_count"]) == (
        "d239be68bd380757e1b1af5999a56ffaf17ccbbd", "ac8c4af33db41c72b5c4562d68359d44d490be53",
        "9e7bbc41ab736d3ffa8e239dc5f6008aef4a6e19",61)
    predecessor = load(f"{PRED}/manifest.json")
    assert len(release["covered_paths"]) == 11
    for p, h in release["covered_paths"].items():
        b = raw(f"{PRED}/{p}")
        assert blob(b) == h and (p == "manifest.json" or sha(b) == predecessor[p])
    assert blob(raw(f"{PRED}/manifest.json")) == "67f4080f7cc6a89aea202936ad0d64120f90c6ef"
    old = load(f"{PRED}/index/followup-dependencies-350.json")
    g = load("index/followup-dependencies-351.json")
    assert g["main"] == old["main"] == "21ca85cc4eb2058ea165ceedabeb60425532a54d"
    assert g["release_side"] == release and g["heads"] == HEADS
    assert g["preceding_local_seal"] == "9ed1aa26c7c051f0faf7aa0b773e82d60fe50025"
    assert g["priority_prs"] == old["priority_prs"] == [356,367,693,*range(765,775)]
    assert g["public_definition"] == old["public_definition"]
    assert g["upstream_pins"] == {**old["upstream_pins"], **old["heads"]}
    delta = [(2796,2790),(2796,2789),(2797,2794),(2798,2794),(2799,2785),(2799,2787),
             (2799,2795),(2799,2764),(2799,2757),(2799,2781)]
    assert [tuple(r[:2]) for r in g["edges"][:len(delta)]] == delta and g["edges"][len(delta):] == old["edges"]
    for n in ("best-onsets.md","best-onsets.json"):
        assert raw(f"index/{n}") == raw(f"{PRED}/index/{n}")
    cert = load("index/certificates.json")
    new = cert.pop("wave-351")
    assert cert == load(f"{PRED}/index/certificates.json") and set(new) == set(HEADS)
    for pr, ax in ((2796,42),(2798,51)):
        log=raw(f"receipts/{pr}-lean.txt").decode().splitlines()
        assert sum(" depends on axioms:" in s or s.endswith("does not depend on any axioms") for s in log) == ax
        assert new[str(pr)]["lean_axioms_checked"] == ax and not new[str(pr)]["analytic_bound"]
    assert new["2797"]["native_band_counts"] == [3936,104,3]
    assert not new["2797"]["generic_discrepancy"] and not new["2797"]["averaged_third_moment"]
    j = new["2799"]
    assert j["result_sha256"] == RESULT and j["archive_sha256"] == ARCHIVE
    assert [j[k] for k in ("nonempty_excluded","rank_empty","nonempty_open","signed_windows")] == [64,5,5,74]
    assert not j["full_native_regeneration"] and j["independently_refolded"]


def check_native_pins():
    base = "sources/2799"
    result = f"{base}/evidence/fold/result.json"
    assert sha(raw(result)) == RESULT and sha(raw(f"{base}/evidence/ab/result.json")) == CHECKPOINT
    rows = load(result)["whole_windows"]
    assert [w["key"] for w in rows] == [[769,1],[97,1],[97,17]]
    assert [w["clips"] for w in rows] == [266,395,395]
    assert all(w["status"]=="excluded" and w["gcd"]=="1" and not w["missing"] for w in rows)
    assert sum(w["terminal"] for w in rows) == 202373495
    assert [w["gcd"] for w in load(f"{base}/evidence/ab/result.json")["whole_windows"]] == ["1",None,None]
    pins = load("indices/native-receipts.json")
    assert (pins["archive_sha256"],pins["result_sha256"]) == (ARCHIVE,RESULT)
    expected = {f"evidence/worker-{lane}/whole-{row['key'][0]}-{row['key'][1]}-{i:05d}.json"
                for lane,row in enumerate(rows) for i in range(row["clips"])}
    assert set(pins["members"]) == expected and len(expected) == 1056
    assert all(len(bytes.fromhex(v))==32 for v in pins["members"].values())


def run_controls():
    assert check_output([*PYTHON,"independent.py"],cwd=HERE) == raw("receipts/independent.txt")
    assert check_output([sys.executable,"-B","verify.py"],cwd=HERE/"sources/2797") == raw("sources/2797/ROOT_REPLAY.txt")
    print("Independent arithmetic and the published quadratic-chart replay passed.",flush=True)


def run_lean(lean):
    for pr, count in ((2796,42),(2798,51)):
        r = check_output(["sh","replay.sh"],cwd=HERE/f"sources/{pr}",env={**os.environ,"LEAN":str(lean.resolve())})
        first,_,rest = r.partition(b"\n")
        assert b"version 4.28.0," in first and b"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b" in first
        assert rest == raw(f"receipts/{pr}-lean.txt").partition(b"\n")[2]
        print(f"Cold Lean #{pr} passed all {count} declarations and the native controls.",flush=True)


def run_native(archive):
    archive = archive.resolve()
    assert sha(archive.read_bytes()) == ARCHIVE
    folded = check_output([*PYTHON,"independent_native.py",str(archive)],cwd=HERE)
    assert folded == raw("receipts/2799-independent.txt")
    old = f"{PRED}/sources"
    with TemporaryDirectory(prefix="a303656-wave-351-") as tmp, ZipFile(archive) as z:
        members = load("indices/native-receipts.json")["members"]
        for n in (*members, "evidence/plan.json", "evidence/fold/result.json", "evidence/fold/stocks.json",
                  *(f"evidence/worker-{i}/stocks.json" for i in range(3))):
            z.extract(n,tmp)
        evidence = Path(tmp)/"evidence"
        audit = check_output([*PYTHON,"sources/2799/audit.py","--rank",f"{old}/wave-348/sources/2785",
                              "--initial",f"{old}/wave-348/sources/2787/evidence/result.json",
                              "--advance",f"{old}/2795/evidence/result.json",
                              "--spools",str(evidence),"--fold",str(evidence/"fold")],cwd=HERE)
        assert audit == raw("sources/2799/compact.json")
    print("Both #2799 offline audits passed, with exact checkpoint and omission controls.",flush=True)


if __name__=="__main__":
    assert __debug__
    p = ArgumentParser(description=__doc__)
    p.add_argument("--run",action="store_true")
    p.add_argument("--lean",type=Path)
    p.add_argument("--raw-archive",type=Path)
    args=p.parse_args()
    check_sources()
    check_index()
    check_native_pins()
    print("Wave 351 manifest, dependency graph, unchanged frontier and 1,056 external pins verified.",flush=True)
    if args.run:
        run_controls()
    if args.lean:
        run_lean(args.lean)
    if args.raw_archive:
        run_native(args.raw_archive)
