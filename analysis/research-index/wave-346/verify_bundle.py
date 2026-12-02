"""Verify Wave 346 offline and optionally cold-build both Lean certificates."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from pathlib import Path
from subprocess import check_output
import json
import os
import sys

ROOT=Path(__file__).resolve().parent
OLD=ROOT/"sources/wave-345"
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={"2776":"c93b4a5ab82d6ca38f82d427d6554d19de0cef3e",
       "2774":"7d6934035f9f2d2683dc3d47ac9b501bf982dd71",
       "2777":"e3d98995fe5b6dfcab2a4d6dd5d5cc23e9e3fb43"}
ANT={"2743":"6f5aad1815b826f6b96ba0c25ba2a1d3d728b1b4",
     "2756":"e43bb6bc8115d115b83d3fcafde35556eb500bfc",
     "2760":"4f0ba3c3a107296766860b8f52beadbfa458cf14"}
LEAN_PIN="7e01a1bf5c70fc6167d49c345d3bf80596e9a79b"


def read(p):
    return (ROOT/p).read_bytes()


def data(p):
    return json.loads(read(p))


def sha(raw):
    return sha256(raw).hexdigest()


def blob(raw):
    return sha1(f"blob {len(raw)}".encode()+b"\0"+raw).hexdigest()


def verify_rows(p,refs,count):
    records=data(p)
    assert len(records)==count
    for row in records:
        raw=read(row["file"])
        assert (blob(raw),sha(raw),len(raw))==(row["blob"],row["sha256"],row["size"])
        assert row["file"]==f"sources/{row['pr']}/{Path(row['path']).name}"
        assert row["ref"]==refs[str(row["pr"])]


def check():
    manifest=data("manifest.json")
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()
            and p!=ROOT/"manifest.json"}
    assert actual==set(manifest)
    for p,h in manifest.items():
        assert sha(read(p))==h,p
    verify_rows("indices/immutable-pins.json",HEADS,28)
    verify_rows("indices/fetched-antecedents.json",ANT,8)
    for n in [*HEADS,"2743"]:
        for line in read(f"sources/{n}/SHA256SUMS").decode().splitlines():
            h,p=line.split()
            assert sha(read(f"sources/{n}/{p}"))==h
    assert read("sources/2776/order_input.py")==read("sources/2756/certify_moment_upper.py")
    assert b"exceeds 86.476316661%" in read("sources/2760/ROOT_REPLAY.txt")
    for formal,parent,h in (
        (2774,2768,"0b9037f6078d25efd3dceb8ac95dec092549d55be0a7f3673df5c0878e27bb9d"),
        (2777,2773,"c1143ff0a031ecbf0a8d77bb4bca9354761153721130e8fbd2e4f5746560c3a1"),
    ):
        assert h.encode() in read(f"sources/{formal}/README.md")
        assert sha(read(f"sources/wave-345/sources/{parent}/PROOF.md"))==h
    rel=data("indices/release-readback.json")
    assert (rel["head"],rel["tree"],rel["subtree"],rel["tree_path_count"])==(
        "b6f161a5d4c43beca00ef8656e5adddc70c2dcd8","e5d601757fb108959fd73fe80d913afad720a96d",
        "e4c797386e362defd006b24e462576971f611110",73)
    assert len(rel["covered_paths"])==11
    old_manifest=data(OLD/"manifest.json")
    for p,h in rel["covered_paths"].items():
        raw=read(OLD/p)
        assert blob(raw)==h
        if p!="manifest.json":
            assert sha(raw)==old_manifest[p]
    assert blob(read(OLD/"manifest.json"))=="f346a49d1cc9e4d3d3a7e1e3d246495554bbc7c5"
    old=data(OLD/"index/followup-dependencies-345.json")
    g=data("index/followup-dependencies-346.json")
    assert g["main"]==old["main"]==MAIN and g["heads"]==HEADS
    assert g["release_side"]==rel and g["preceding_local_seal"]=="9c5516f539dde1ac6591e5f43e0fdb039fb6fce8"
    assert g["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert g["public_definition"]==old["public_definition"]
    assert g["upstream_pins"]=={**old["upstream_pins"],**old["heads"],"2760":ANT["2760"]}
    edges=[(2776,2765),(2776,2768),(2776,2770),(2776,2773),(2776,2743),(2776,2756),(2776,2760),
           (2774,2768),(2777,2773)]
    assert [tuple(e[:2]) for e in g["edges"][:len(edges)]]==edges and g["edges"][len(edges):]==old["edges"]
    for n in ("best-onsets.json","best-onsets.md"):
        assert read(f"index/{n}")==read(OLD/f"index/{n}")
    certificates=data("index/certificates.json")
    this=certificates.pop("wave-346")
    assert certificates==data(OLD/"index/certificates.json")
    assert set(this)==set(HEADS) and this["2776"]["explicit_onset"] is None
    for n,total in ((2774,36),(2777,39)):
        logs=read(f"receipts/{n}-lean.txt").decode()
        assert LEAN_PIN in logs.splitlines()[0]
        assert sum(" depends on axioms: [" in line or line.endswith(" does not depend on any axioms")
                   for line in logs.splitlines())==total==this[str(n)]["lean_axiom_checks"]
    print("Wave 346 immutable manifest and frozen dependency frontier verified",len(manifest),flush=True)


def run_arithmetic():
    def replay(job):
        source,flags,expected=job
        b=check_output([sys.executable,*flags,source.name],cwd=source.parent)
        if expected is None:
            assert b,b
        else:
            assert b==read(expected),source
    jobs=[(ROOT/"sources/2776/verify.py",["-B"],"sources/2776/ROOT_REPLAY.txt"),
          (ROOT/"independent.py",["-IB"],"receipts/independent.txt"),
          (ROOT/"sources/2774/oracle.py",["-IB"],None)]
    with ThreadPoolExecutor(max_workers=3) as workers:
        list(workers.map(replay,jobs))
    print("Directed mod-3 moments, exact support fit and independent chart and lift controls passed",flush=True)


def run_lean(lean):
    lean=str(lean.resolve())
    def replay(n):
        directory=ROOT/f"sources/{n}"
        env={**os.environ,"LEAN":lean}
        b=check_output(["sh","replay.sh"],cwd=directory,env=env)
        first,_,rest=b.partition(b"\n")
        assert b"version 4.28.0," in first and LEAN_PIN.encode() in first
        assert rest==read(f"receipts/{n}-lean.txt").partition(b"\n")[2],n
        return n
    with ThreadPoolExecutor(max_workers=2) as workers:
        for n in workers.map(replay,(2774,2777)):
            print(f"Cold Lean {n} source, axioms and executable checks passed",flush=True)


if __name__=="__main__":
    assert __debug__
    parser=ArgumentParser()
    parser.add_argument("--run",action="store_true")
    parser.add_argument("--lean",type=Path)
    args=parser.parse_args()
    check()
    if args.run:
        run_arithmetic()
    if args.lean:
        run_lean(args.lean)
