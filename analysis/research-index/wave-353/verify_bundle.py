"""Verify Wave 353 pins, sources, exact controls and optional raw receipts."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import os
import sys

HERE = Path(__file__).resolve().parent
PRED = "sources/wave-352"
HEADS = {
    "2803":"ea760acc6f671072820b3b48566453d5ec1e4f53",
    "2804":"dc9a55b956a439f38ebbc5abba07ee4af39cbcaf",
    "2805":"98b7f098c3633b2495cda0ef1e2f619ee7a96c34",
}
ARCHIVE = "0dafb2091010bdea0876bfe6e71a32cc95b515e8fc03f2eb0c4657e4ade3da4d"
RESULT = "6e300cbd144a01a8bc6991086776aaac6d9b2fd3aea394760436f7d4273da6bf"
OMISSION = "cc5478f8e4e8ac50385cc6721cdc4dc11d8e630f6985f70c52e56f3475a9a2c4"
PYTHON=[sys.executable,"-IB"]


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


def check_sources():
    manifest=load("manifest.json")
    paths={p.relative_to(HERE).as_posix() for p in HERE.rglob("*")
           if p.is_file() and p!=HERE/"manifest.json"}
    assert paths==set(manifest) and not any("whole-" in p or p.endswith(".zip") for p in paths)
    for p,h in manifest.items():
        assert sha(raw(p))==h,p
    pins=load("indices/immutable-pins.json")
    assert len(pins)==len({r["file"] for r in pins})==40
    for r in pins:
        pin_bytes(r)
        assert r["ref"]==HEADS[str(r["pr"])]
        assert r["file"]==f"sources/{r['pr']}/"+r["path"].split("/",2)[-1]
    for pr in HEADS:
        root=Path(f"sources/{pr}")
        for line in raw(root/"SHA256SUMS").decode().splitlines():
            h,p=line.split()
            assert sha(raw(root/p))==h
    reused=load("indices/reused-2801-2802.json")
    assert len(reused)==8
    heads={2801:"c12cc329815f1f8e89dd8158813fb521c175497e",2802:"e4c61bab55977dc17265de6605c2e5bc82a7168a"}
    assert {r["file"] for r in reused if r["pr"]==2801}=={f"sources/2803/{n}.lean" for n in
        ("Geometry","RankOne","Filtered","Basis","Pivot","Chart")}
    assert {r["file"] for r in reused if r["pr"]==2802}=={"sources/2805/REPEAT_INPUT.md","sources/2805/repeat_input.py"}
    for r in reused:
        pin_bytes(r)
        assert r["ref"]==heads[r["pr"]]
    for line in raw("sources/2803/REUSED-2797.sha256").decode().splitlines():
        h,p=line.split()
        assert sha(raw(f"sources/2803/{p}"))==h
    pre_native="sources/inherited/wave-351-manifest.json"
    assert blob(raw(pre_native))=="a5fffb801802e2e3e2c58b32f03a45f1016f9dfe"
    old_native=load(pre_native)
    n=load("indices/inherited-inputs.json")
    assert len(n)==6
    for r in n:
        pin_bytes(r)
        assert r["sha256"]==old_native[r["file"].removeprefix("sources/inherited/")]
        assert r["ref"]=="20b14e489a35a312410edb2b304f4feae36d5afc"


def check_index():
    release=load("indices/release-readback.json")
    assert (release["head"],release["tree"],release["subtree"],release["tree_path_count"])==(
        "20b14e489a35a312410edb2b304f4feae36d5afc","6ac7af0a65333829068ed390171e11e9ce901cc3",
        "42a6087b071ae8542a5baa4cadf623000545ba24",42)
    previous_manifest=load(f"{PRED}/manifest.json")
    assert len(release["covered_paths"])==6
    for p,h in release["covered_paths"].items():
        b=raw(f"{PRED}/{p}")
        assert blob(b)==h and (p=="manifest.json" or sha(b)==previous_manifest[p])
    assert blob(raw(f"{PRED}/manifest.json"))=="87b2cc99e3b2386394e551c9b016e1af6519baa1"
    old=load(f"{PRED}/index/followup-dependencies-352.json")
    graph=load("index/followup-dependencies-353.json")
    assert graph["main"]==old["main"]=="21ca85cc4eb2058ea165ceedabeb60425532a54d"
    assert graph["release_side"]==release and graph["heads"]==HEADS
    assert graph["preceding_local_seal"]=="3da3ae897e49293db106b1e802daf5b142025f91"
    assert graph["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert graph["public_definition"]==old["public_definition"]
    assert graph["upstream_pins"]=={**old["upstream_pins"],**old["heads"]}
    edges=[(2803,2800),(2803,2801),(2804,2785),(2804,2787),(2804,2795),(2804,2799),
           (2804,2764),(2804,2757),(2804,2781),(2805,2802)]
    assert [tuple(r[:2]) for r in graph["edges"][:len(edges)]]==edges and graph["edges"][len(edges):]==old["edges"]
    for p in ("best-onsets.md","best-onsets.json"):
        assert raw(f"index/{p}")==raw(f"{PRED}/index/{p}")
    cert=load("index/certificates.json")
    new=cert.pop("wave-353")
    assert cert==load(f"{PRED}/index/certificates.json") and set(new)==set(HEADS)
    log=raw("receipts/2803-lean.txt").decode().splitlines()
    assert sum(" depends on axioms:" in l or l.endswith("does not depend on any axioms") for l in log)==new["2803"]["lean_axioms_checked"]==55
    assert new["2803"]["accepted"]==[30,50] and new["2803"]["rejected"]==[30,-50]
    assert not new["2803"]["bulk_asymptotic"]
    n=new["2804"]
    assert n["archive_sha256"]==ARCHIVE and n["result_sha256"]==RESULT and n["receipts"]==1059
    assert [n[k] for k in ("nonempty_excluded","rank_empty","nonempty_open","signed_windows")]==[65,5,4,74]
    assert not n["full_native_regeneration"] and n["independently_refolded"]
    m=new["2805"]
    assert m["total_order"]==m["distinct_order"]=="Theta(W N^3)"
    assert m["mod9_phase_counts"]==[36,24,24,36,24,24,36,24,24]
    assert not m["limiting_coefficient"] and not m["mod9_matching_lower"] and m["explicit_onset"] is None
    assert m["henriot_result"]=="New Theorem 5" and m["henriot"]=="10.1017/S0305004114000280"


def check_native_pins():
    base="sources/2804"
    res=f"{base}/evidence/fold/result.json"
    omit=f"{base}/evidence/omission530/result.json"
    assert (sha(raw(res)),sha(raw(omit)))==(RESULT,OMISSION)
    row,=load(res)["whole_windows"]
    assert [row[k] for k in ("key","status","gcd","clips","terminal","missing")]==[[193,1],"excluded","1",1059,202953843,[]]
    short,=load(omit)["whole_windows"]
    assert short==dict(key=[193,1],clips=1058,expected_clips=1059,missing=[530],gcd=None,status="open")
    assert [r["interval_gcd"] for r in load(f"{base}/evidence/omission530/compact.json")["intervals"]]==["1",None]
    pins=load("indices/native-receipts.json")
    assert (pins["archive_sha256"],pins["result_sha256"])==(ARCHIVE,RESULT)
    expected={f"evidence/worker-{i}/whole-193-1-{j:05d}.json" for i,(a,b) in
              enumerate(((0,530),(530,1059))) for j in range(a,b)}
    assert set(pins["members"])==expected and len(expected)==1059
    assert all(len(bytes.fromhex(h))==32 for h in pins["members"].values())


def run_controls():
    assert check_output([*PYTHON,"independent.py"],cwd=HERE)==raw("receipts/independent.txt")
    assert check_output([sys.executable,"-B","verify.py"],cwd=HERE/"sources/2805")==raw("sources/2805/ROOT_REPLAY.txt")
    print("Independent projection, local densities, mod-9 arithmetic and published moment replay passed.",flush=True)


def run_lean(lean):
    b=check_output(["sh","replay.sh"],cwd=HERE/"sources/2803",env={**os.environ,"LEAN":str(lean.resolve())})
    first,_,rest=b.partition(b"\n")
    assert b"version 4.28.0," in first and b"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b" in first
    assert rest==raw("receipts/2803-lean.txt").partition(b"\n")[2]
    print("Cold Lean #2803 passed all 55 declarations and both native point controls.",flush=True)


def run_native(archive):
    archive=archive.resolve()
    assert sha(archive.read_bytes())==ARCHIVE
    b=check_output([*PYTHON,"independent_native.py",str(archive)],cwd=HERE)
    assert b==raw("receipts/2804-independent.txt")

    parent="sources/inherited/sources"
    old=f"{parent}/wave-350/sources"
    with TemporaryDirectory(prefix="a303656-wave-353-") as tmp, ZipFile(archive) as z:
        pins=load("indices/native-receipts.json")["members"]
        extras=("evidence/plan.json","evidence/fold/result.json","evidence/fold/stocks.json",
                "evidence/omission530/result.json","evidence/worker-0/stocks.json","evidence/worker-1/stocks.json")
        for n in (*pins,*extras):
            z.extract(n,tmp)
        evidence=Path(tmp)/"evidence"
        partial=evidence/"omission530"
        (partial/"stocks.json").write_bytes((evidence/"fold/stocks.json").read_bytes())
        args=[*PYTHON,"sources/2804/audit193.py","--rank",f"{old}/wave-348/sources/2785",
              "--initial",f"{old}/wave-348/sources/2787/evidence/result.json","--advance",f"{old}/2795/evidence/result.json",
              "--three",f"{parent}/2799/evidence/fold/result.json","--spools",str(evidence),"--fold"]
        assert check_output([*args,str(evidence/"fold")],cwd=HERE)==raw("sources/2804/compact.json")
        (evidence/"worker-1/whole-193-1-00530.json").unlink()
        assert check_output([*args,str(partial)],cwd=HERE)==raw("sources/2804/evidence/omission530/compact.json")
    print("Both #2804 offline auditors passed the 1,059-clip fold and the split-530 omission.",flush=True)


if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument("--run",action="store_true")
    p.add_argument("--lean",type=Path)
    p.add_argument("--raw-archive",type=Path)
    a=p.parse_args()
    check_sources()
    check_index()
    check_native_pins()
    print("Wave 353 manifest, dependency graph, unchanged frontier and 1,059 external pins verified.",flush=True)
    if a.run:
        run_controls()
    if a.lean:
        run_lean(a.lean)
    if a.raw_archive:
        run_native(a.raw_archive)
