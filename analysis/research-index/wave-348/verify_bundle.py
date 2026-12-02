"""Verify compact Wave 348 evidence; optionally cold-build Lean and the native j10 batch."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1,sha256
from pathlib import Path
from subprocess import check_output,run
from tempfile import TemporaryDirectory
import json
import os
import shutil
import sys

HERE=Path(__file__).resolve().parent
OLD=HERE/"sources/wave-347"
RANK=HERE/"sources/2785"
NATIVE=HERE/"sources/native/2757"
BUDGET=HERE/"sources/native/2764"
BATCH=HERE/"sources/2787/j10_batch.py"
EVIDENCE=BATCH.parent/"evidence"
SEALED=OLD/"sources/2781/merged.json"
REFS={"2787":"3358cbd9d9f83ba3ce8cd6b39e9a634c09c1719f",
      "2788":"9f65ef1cf94edd0835b197f8437d0322f8406419",
      "2789":"f22440bef4fc1e7b7ff5ce081f65f4f4475b5de0"}
ANTE={"2784":"22fa31a1606c3303b36bd6314a504888d1668b92",
      "2785":"ddecf297e474751b93560f7aebbfab7305feca23"}


def bytes_(p):
    return (HERE/p).read_bytes()


def read(p):
    return json.loads(bytes_(p))


def sha(b):
    return sha256(b).hexdigest()


def blob(b):
    return sha1(f"blob {len(b)}".encode()+b"\0"+b).hexdigest()


def checked(pins,refs,n):
    rows=read(pins)
    assert len(rows)==n
    for r in rows:
        src=bytes_(r["file"])
        assert (blob(src),sha(src),len(src))==(r["blob"],r["sha256"],r["size"])
        assert refs[str(r["pr"])]==r["ref"]
        assert r["file"]==f"sources/{r['pr']}/"+r["path"].split("/",2)[2]


def check():
    m=read("manifest.json")
    files={p.relative_to(HERE).as_posix() for p in HERE.rglob("*")
           if p.is_file() and p!=HERE/"manifest.json"}
    assert files==set(m)
    for p,h in m.items():
        assert sha(bytes_(p))==h,p
    checked("indices/immutable-pins.json",{**REFS,**ANTE},46)
    checked("indices/individual-pins.json",ANTE,5)
    n=read("indices/native-pins.json")
    assert len(n)==9
    for r in n:
        b=bytes_(r["file"])
        assert (blob(b),sha(b))==(r["blob"],r["sha256"])
    for pr in (*REFS,*ANTE):
        for line in bytes_(f"sources/{pr}/SHA256SUMS").decode().splitlines():
            h,p=line.split()
            assert sha(bytes_(f"sources/{pr}/{p}"))==h
    assert bytes_("sources/2788/INDIVIDUAL_INPUT.md")==bytes_("sources/2784/PROOF.md")
    assert bytes_("sources/2788/allocation_input.py")==bytes_(OLD/"sources/2780/verify.py")
    assert sha(bytes_("sources/2788/order_input.py"))=="e7219ccc5bca61795926c2e64ab731e3dc147340b194d6c5272ebe4840addf80"
    rel=read("indices/release-readback.json")
    assert (rel["head"],rel["tree"],rel["subtree"],rel["tree_path_count"])==(
       "cd52f883b0eb0d2d2975a95561e215500252e635","5725227e77e90c0446e8d049826b775dca649756",
       "8e4f5d367c376f2e1959bd054add7b8942e949a2",47)
    old_manifest=read(OLD/"manifest.json")
    assert blob(bytes_(OLD/"manifest.json"))=="738b690c040035097dc721f5541d89313c375a02"
    assert len(rel["covered_paths"])==8
    for p,h in rel["covered_paths"].items():
        b=bytes_(OLD/p)
        assert blob(b)==h
        if p!="manifest.json":
            assert sha(b)==old_manifest[p]
    old=read(OLD/"index/followup-dependencies-347.json")
    g=read("index/followup-dependencies-348.json")
    assert g["heads"]==REFS and g["main"]==old["main"]=="21ca85cc4eb2058ea165ceedabeb60425532a54d"
    assert g["release_side"]==rel and g["preceding_local_seal"]=="96b647cc10daadaa5e586ee9f4f35208004e8d4d"
    assert g["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert g["public_definition"]==old["public_definition"]
    assert g["upstream_pins"]=={**old["upstream_pins"],**old["heads"],**ANTE}
    exact=[(2787,2785),(2787,2757),(2787,2764),(2787,2781),(2788,2784),(2788,2743),
           (2788,2776),(2788,2780),(2789,2784)]
    assert [tuple(r[:2]) for r in g["edges"][:len(exact)]]==exact and g["edges"][len(exact):]==old["edges"]
    for p in ("best-onsets.md","best-onsets.json"):
        assert bytes_(f"index/{p}")==bytes_(OLD/f"index/{p}")
    c=read("index/certificates.json");new=c.pop("wave-348")
    assert c==read(OLD/"index/certificates.json") and set(new)==set(REFS)
    assert new["2787"]["excluded_nonempty_with_2785"]==9 and new["2787"]["remaining_nonempty"]==60
    assert new["2788"]["explicit_onset"] is None and not new["2788"]["pointwise"]
    assert new["2789"]["filtered_native"]==[80,16,0]
    cold=read("receipts/j10-cold.json")
    assert cold["packed_mask_controls"]==28 and len(cold["regenerated"])==16
    assert all(sha(bytes_(EVIDENCE/n))==h for n,h in cold["regenerated"].items())
    lean=bytes_("receipts/2789-lean.txt").decode().splitlines()
    assert sum(" depends on axioms:" in l or l.endswith("does not depend on any axioms") for l in lean)==37
    assert "PASS native filtered fibers 80, 16, 0" in lean
    print("Wave 348 immutable manifest and frozen frontier verified",len(m),flush=True)


def batch(verb,out,*args):
    return [sys.executable,"-IB",str(BATCH),verb,"--archive",str(RANK),"--budget",str(BUDGET),
            "--out",str(out),*args]


def omit():
    expected=read("receipts/j10-omission.json")
    with TemporaryDirectory(prefix="wave348-omit-") as t:
        out=Path(t)
        for name in ("plan.json","stocks.json"):
            shutil.copyfile(EVIDENCE/name,out/name)
        (out/"spool").mkdir()
        for p in (EVIDENCE/"spool").glob("*.json"):
            if p.name!=expected["omitted"]:
                shutil.copyfile(p,out/"spool"/p.name)
        check_output(batch("fold",out))
        got=read(out/"result.json")
        assert got["whole_excluded"]==expected["whole_excluded"]
        assert next(w for w in got["whole_windows"] if w["key"]==[149873,17])==expected["row"]


def run_tests():
    specs=[("sources/2784/verify.py","-B","sources/2784/ROOT_REPLAY.txt"),
           ("sources/2788/verify.py","-B","sources/2788/ROOT_REPLAY.txt"),
           ("independent_math.py","-IB","receipts/mod15-independent.txt"),
           ("independent_j10.py","-IB","receipts/j10-independent.txt")]
    def replay(s):
        p,flags,expect=s
        path=HERE/p
        assert check_output([sys.executable,flags,path.name],cwd=path.parent)==bytes_(expect)
    with ThreadPoolExecutor(max_workers=4) as t:
        list(t.map(replay,specs))
    omit()
    print("Directed mod-15 and finite CRT arithmetic, independent j10 and omission controls passed",flush=True)


def run_lean(lean):
    p=HERE/"sources/2789"
    b=check_output(["sh","replay.sh"],cwd=p,env={**os.environ,"LEAN":str(lean.resolve())})
    line,_,rest=b.partition(b"\n")
    assert b"version 4.28.0," in line and b"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b" in line
    assert rest==bytes_("receipts/2789-lean.txt").partition(b"\n")[2]
    print("Cold Lean 2789 source, 37 axiom checks and all executable controls passed",flush=True)


def run_native():
    with TemporaryDirectory(prefix="wave348-native-") as t:
        p=Path(t)
        for name,src in (("legacy",NATIVE/"fast_progression.cpp"),("packed",NATIVE/"packed_binary.cpp"),
                         ("bands",RANK/"band_worker.cpp")):
            run(["c++","-O3","-std=c++17",str(src),"-lgmpxx","-lgmp","-o",name],cwd=p,check=True)
        out=p/"out"
        run(batch("freeze",out),cwd=p,check=True,timeout=120)
        args=["--native-source",str(NATIVE),"--packed-source",str(NATIVE/"packed_binary.cpp"),
              "--band-source",str(RANK/"band_worker.cpp"),"--antecedent",str(SEALED),
              "--legacy",str(p/"legacy"),"--packed",str(p/"packed"),"--bands",str(p/"bands")]
        run(batch("run",out,*args),cwd=p,check=True,timeout=240,stdout=None)
        assert all(sha(bytes_(out/n))==h for n,h in read("receipts/j10-cold.json")["regenerated"].items())
    print("Cold native j10 regenerated eight windows, 13 receipts and 28 scalar controls",flush=True)


if __name__=="__main__":
    assert __debug__
    a=ArgumentParser()
    a.add_argument("--run",action="store_true")
    a.add_argument("--lean",type=Path)
    a.add_argument("--native",action="store_true")
    p=a.parse_args()
    check()
    if p.run:
        run_tests()
    if p.lean:
        run_lean(p.lean)
    if p.native:
        run_native()
