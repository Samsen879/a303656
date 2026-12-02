"""Verify immutable Wave 354 sources and cold controls."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import check_output
import os
import sys

HERE=Path(__file__).resolve().parent
PRED="sources/wave-353"
HEADS={
    "2806":"67861c01b5cf59cfb12cb123d0db297d52b8ad2e",
    "2807":"4771effde64ae49a03a3bcbb9d678ddffb816d3a",
    "2809":"917e1fa0d3abe76ac3ce64e3b8bd1bab1d77ed88",
}
COMPARISON="e22d96e20ee7a24acca77ec97621f44e2de02126"


def raw(p):
    return (HERE/p).read_bytes()


def load(p):
    return loads(raw(p))


def sha(b):
    return sha256(b).hexdigest()


def blob(b):
    return sha1(f"blob {len(b)}".encode()+b"\0"+b).hexdigest()


def pin_bytes(r):
    b=raw(r["file"])
    assert (len(b),sha(b),blob(b))==(r["size"],r["sha256"],r["blob"])


def check_inputs():
    manifest=load("manifest.json")
    paths={p.relative_to(HERE).as_posix() for p in HERE.rglob("*")
           if p.is_file() and p!=HERE/"manifest.json"}
    assert paths==set(manifest)
    for p,h in manifest.items():
        assert sha(raw(p))==h,p
    pins=load("indices/immutable-pins.json")
    assert len(pins)==len({r["file"] for r in pins})==24
    for r in pins:
        pin_bytes(r)
        assert r["ref"]==HEADS[str(r["pr"])]
        assert r["file"]==f"sources/{r['pr']}/"+r["path"].split("/",2)[-1]
    for pr in HEADS:
        root=Path(f"sources/{pr}")
        for line in raw(root/"SHA256SUMS").decode().splitlines():
            h,p=line.split()
            assert sha(raw(root/p))==h
    for line in raw("sources/2806/REUSED-2782.sha256").decode().splitlines():
        h,p=line.split()
        assert sha(raw(f"sources/2806/{p}"))==h
    compare=load("indices/comparison-2813.json")
    assert len(compare)==2 and {Path(r["file"]).name for r in compare}=={"PROOF.md","ROOT_REPLAY.txt"}
    for r in compare:
        pin_bytes(r)
        assert r["pr"]==2813 and r["ref"]==COMPARISON
    assert b"89.7361223691" in raw("sources/comparison/2813/PROOF.md")
    assert b"Direct support certificate: [0.897361223691, 0.897361223692]" in raw("sources/comparison/2813/ROOT_REPLAY.txt")


def check_scope():
    release=load("indices/release-readback.json")
    assert (release["head"],release["tree"],release["subtree"],release["tree_path_count"])==(
        "70801a4c2de869ffec3eb5bd1c307ba0578c2e0d","22f1e377f33fc1495a4c21ffaf397af45efb1d41",
        "66b928aaa73b3053be8a2ead6ef10abd161b10a9",70)
    old_manifest=load(f"{PRED}/manifest.json")
    assert len(release["covered_paths"])==6
    for p,h in release["covered_paths"].items():
        b=raw(f"{PRED}/{p}")
        assert blob(b)==h and (p=="manifest.json" or sha(b)==old_manifest[p])
    assert blob(raw(f"{PRED}/manifest.json"))=="c2276bffdb21e2553f42a5e016e42f93f24ca49c"
    old=load(f"{PRED}/index/followup-dependencies-353.json")
    graph=load("index/followup-dependencies-354.json")
    assert graph["main"]==old["main"]=="21ca85cc4eb2058ea165ceedabeb60425532a54d"
    assert graph["heads"]==HEADS and graph["release_side"]==release
    assert graph["preceding_local_seal"]=="d6879875688d1085be99cbe3dc010fc4446c9fb3"
    assert graph["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert graph["public_definition"]==old["public_definition"]
    assert graph["upstream_pins"]=={**old["upstream_pins"],**old["heads"]}
    delta=[(2806,2802),(2806,2782),(2807,2802),(2809,2780),(2809,2792),(2809,2788),(2809,2760),
           (2809,2778),(2809,2776),(2809,2759),(2809,2802),(2809,2805),(2809,2807)]
    assert [tuple(r[:2]) for r in graph["edges"][:len(delta)]]==delta and graph["edges"][len(delta):]==old["edges"]
    for name in ("best-onsets.md","best-onsets.json"):
        assert raw(f"index/{name}")==raw(f"{PRED}/index/{name}")
    caps=load("indices/cap-inputs.json")
    reuse=load("indices/reused-inputs.json")
    assert len(caps)==6 and {r["pr"] for r in caps}=={2759,2760,2776,2778,2788,2792}
    assert len(reuse)==4 and {r["pr"] for r in reuse}=={2782,2780,2802}
    for r in caps+reuse:
        pin_bytes(r)
        assert r["ref"]==graph["upstream_pins"][str(r["pr"])]
    relation=dict(newer_pr=2813,newer_head=COMPARISON,reported_support_percent="89.7361223691",
                  replaces_for_route=2809,comparison_only=True)
    assert graph["historical_estimator_supersession"]==relation
    cert=load("index/certificates.json")
    new=cert.pop("wave-354")
    assert cert==load(f"{PRED}/index/certificates.json") and set(new)==set(HEADS)
    log=raw("receipts/2806-lean.txt").decode().splitlines()
    assert sum(" depends on axioms:" in l or l.endswith("does not depend on any axioms") for l in log)==new["2806"]["lean_axioms_checked"]==46
    assert new["2806"]["ordered_cube_parts"]==[[70,468,252],[333,2460,2166]]
    assert new["2807"]["sieve_log_powers"]==[7,3,2,1,0]
    assert new["2807"]["henriot"]=="10.1017/S0305004114000280" and new["2807"]["henriot_result"]=="New Theorem 5"
    n=new["2809"]
    assert n["support_floor_percent"]=="89.7087968368"
    assert n["full_third_threshold"]==["0.092171949322","0.092171949323"]
    assert n["superseded_by"]==relation and not n["global_strongest"] and n["explicit_onset"] is None
    assert n["lower_third_input_required"] and not n["lower_third_threshold_proved_for_actual_sequence"]


def controls():
    assert check_output([sys.executable,"-IB","independent.py"],cwd=HERE)==raw("receipts/independent.txt")
    for pr in (2807,2809):
        assert check_output([sys.executable,"-B","verify.py"],cwd=HERE/f"sources/{pr}")==raw(f"sources/{pr}/ROOT_REPLAY.txt")
    print("Independent cap, breakpoint, clipping, and Euler arithmetic plus both published replays passed.",flush=True)


def cold_lean(lean):
    b=check_output(["sh","replay.sh"],cwd=HERE/"sources/2806",env={**os.environ,"LEAN":str(lean.resolve())})
    version,_,rest=b.partition(b"\n")
    assert b"version 4.28.0," in version and b"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b" in version
    assert rest==raw("receipts/2806-lean.txt").partition(b"\n")[2]
    print("Cold Lean #2806 passed all 46 declarations and both exact cuts.",flush=True)


if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument("--run",action="store_true")
    p.add_argument("--lean",type=Path)
    args=p.parse_args()
    check_inputs()
    check_scope()
    print("Wave 354 manifest, exact inherited caps, historical scope and unchanged frontier verified.",flush=True)
    if args.run:
        controls()
    if args.lean:
        cold_lean(args.lean)
