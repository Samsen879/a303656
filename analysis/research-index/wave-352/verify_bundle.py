"""Cold verification entry point for the Wave 352 theorem delta."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import check_output
import os
import sys

HERE = Path(__file__).resolve().parent
PRED = "sources/wave-351"
HEADS = {
    "2800": "27c937566034284bffa652f5e557b0f19eab4a38",
    "2801": "c12cc329815f1f8e89dd8158813fb521c175497e",
    "2802": "e4c61bab55977dc17265de6605c2e5bc82a7168a",
}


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
    assert paths == set(manifest)
    for p,h in manifest.items():
        assert sha(raw(p)) == h, p
    pins = load("indices/immutable-pins.json")
    assert len(pins) == len({r["file"] for r in pins}) == 23
    for r in pins:
        b = raw(r["file"])
        assert (len(b),sha(b),blob(b)) == (r["size"],r["sha256"],r["blob"])
        assert r["ref"] == HEADS[str(r["pr"])]
        assert r["file"] == f"sources/{r['pr']}/" + r["path"].split("/",2)[-1]
    for pr in HEADS:
        root = Path(f"sources/{pr}")
        for l in raw(root/"SHA256SUMS").decode().splitlines():
            h,p = l.split()
            assert sha(raw(root/p)) == h, (pr,p)
    reused = load("indices/reused-2798.json")
    assert len(reused)==3 and {Path(r["path"]).name for r in reused} == {"Geometry.lean","RankOne.lean","Filtered.lean"}
    for r in reused:
        b=raw(r["file"])
        assert (len(b),sha(b),blob(b)) == (r["size"],r["sha256"],r["blob"])
        assert r["pr"] == 2798 and r["ref"] == "05cf2474faef88fefd358a819270b27b7b23d96b"
    for l in raw("sources/2801/REUSED-2794.sha256").decode().splitlines():
        h,p=l.split()
        assert sha(raw(f"sources/2801/{p}"))==h


def check_index():
    release = load("indices/release-readback.json")
    assert (release["head"], release["tree"], release["subtree"], release["tree_path_count"]) == (
        "cacb5109dd1793f35f957f5b64000adbde0c5704","d7c0c6aaf5082d70eb9e922a355e99fcb1a9e2fd",
        "fc9b00913ea8554871be55c0b4f045d806a47e89",78)
    prior_manifest = load(f"{PRED}/manifest.json")
    assert len(release["covered_paths"]) == 6
    for p,h in release["covered_paths"].items():
        b = raw(f"{PRED}/{p}")
        assert blob(b)==h and (p=="manifest.json" or sha(b)==prior_manifest[p])
    assert blob(raw(f"{PRED}/manifest.json")) == "a5fffb801802e2e3e2c58b32f03a45f1016f9dfe"
    old = load(f"{PRED}/index/followup-dependencies-351.json")
    g = load("index/followup-dependencies-352.json")
    assert g["main"] == old["main"] == "21ca85cc4eb2058ea165ceedabeb60425532a54d"
    assert g["heads"] == HEADS and g["release_side"] == release
    assert g["preceding_local_seal"]=="c9977a253a3ccfdf2e539fee96cf7649b55f2601"
    assert g["priority_prs"] == old["priority_prs"] == [356,367,693,*range(765,775)]
    assert g["public_definition"] == old["public_definition"]
    assert g["upstream_pins"] == {**old["upstream_pins"],**old["heads"]}
    delta=[(2800,2797),(2801,2797),(2801,2798),(2802,2794)]
    assert [tuple(r[:2]) for r in g["edges"][:len(delta)]] == delta and g["edges"][len(delta):] == old["edges"]
    for n in ("best-onsets.md","best-onsets.json"):
        assert raw(f"index/{n}")==raw(f"{PRED}/index/{n}")
    certs = load("index/certificates.json")
    new = certs.pop("wave-352")
    assert certs == load(f"{PRED}/index/certificates.json") and set(new) == set(HEADS)
    p = new["2800"]
    assert [p[k] for k in ("signed_circle","pivot_lattice","base_ordinates","third_norm_candidates")] == [24,12,1,2]
    assert not p["bulk_asymptotic"] and not p["short_interval_discrepancy"]
    p = new["2801"]
    log = raw("receipts/2801-lean.txt").decode().splitlines()
    assert sum(" depends on axioms:" in s or s.endswith("does not depend on any axioms") for s in log) == p["lean_axioms_checked"] == 53
    assert p["native_b"] == -2 and p["accepted_signed_quotient"] == -1 and not p["analytic_bound"]
    p = new["2802"]
    assert p["henriot"] == "10.1017/S0305004114000280" and p["henriot_result"].startswith("New Theorem 5")
    assert p["native_cube_parts"] == [[70,468,252],[333,2460,2166]] and p["zero_atom_orientations"] == [12,6]
    assert p["explicit_onset"] is None and not p["all_distinct"] and not p["mixed_lower_bound"]


def run_python():
    assert check_output([sys.executable,"-IB","independent.py"],cwd=HERE) == raw("receipts/independent.txt")
    for pr in (2800,2802):
        assert check_output([sys.executable,"-B","verify.py"],cwd=HERE/f"sources/{pr}") == raw(f"sources/{pr}/ROOT_REPLAY.txt")
    print("Both published Python replays and independent arithmetic, including 400 corrected prime densities, passed.",flush=True)


def run_lean(lean):
    b = check_output(["sh","replay.sh"],cwd=HERE/"sources/2801",env={**os.environ,"LEAN":str(lean.resolve())})
    first,_,rest = b.partition(b"\n")
    assert b"version 4.28.0," in first and b"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b" in first
    assert rest == raw("receipts/2801-lean.txt").partition(b"\n")[2]
    print("Cold Lean #2801 passed all 53 declarations, negative determinant and the literal parity veto.",flush=True)


if __name__=="__main__":
    assert __debug__
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--run",action="store_true")
    parser.add_argument("--lean",type=Path)
    args=parser.parse_args()
    check_sources()
    check_index()
    print("Wave 352 manifest, exact inputs, dependency graph and unchanged explicit-onset frontier verified.",flush=True)
    if args.run:
        run_python()
    if args.lean:
        run_lean(args.lean)
