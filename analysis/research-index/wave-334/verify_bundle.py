"""Verify sealed Wave 334 evidence, with separate native replay modes."""
import argparse
from ast import literal_eval
from base64 import b64decode
from collections import Counter
from fractions import Fraction
from hashlib import sha1,sha256
import json
from pathlib import Path
from subprocess import check_call,check_output
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
PRIOR="76d81d451e26130d1f021ab89f5a4c69745f2efa"
RELEASE={"pr":787,"head":"2bd30f104b2409db9baf5863c3e077d7bac72270",
         "tree_reported_by_root":"c0ab2821f7bd4675bf3a53716ad752a2840e0320",
         "exact_files_reported_by_root":353}
HEADS={"2609":"89e5fd2e6ff40f471ceafa8ba2a8b3cbec1731f9",
       "2610":"ccaf7da9141cbcf4eda09a0a6a26b4d51d6f6b35",
       "2612":"825afd3ff6a694d90c60331a2d0895161dcc7d59"}
DIRECT_ANCESTORS={"2606":"244af2fae57375acdca1f14cd390a8af69e0ded8",
                  "2605":"9424aa427fd11efaf9a12e03e1082d667c40597c"}
MODES={"2609":"WEIGHTED_AP_ONSET_","2606":"TWO_RESERVOIRS_","2605":"","2610":"","2612":""}
NUM={"2609":(837533784,374263035073463325,92029142686391517,91992319437238274),
     "2606":(849346562,374263035073463325,91079074594042704,91042531058236638)}


def read(f):
    return (ROOT/f).read_bytes()


def load(f):
    return json.loads(read(f))


def receipt(f):
    return read(f"receipts/{f}.txt")


def checked_output(pr):
    return read(f"sources/{pr}/{MODES[pr]}ROOT_REPLAY.txt")


def check_manifest():
    want=load("manifest.json")
    got={f.relative_to(ROOT).as_posix() for f in ROOT.rglob("*")
         if f.is_file() and f!=ROOT/"manifest.json" and ".git" not in f.parts}
    assert got==set(want)
    for n,h in want.items():
        assert sha256(read(n)).hexdigest()==h,n
    return len(got)


def check_sources():
    meta=load("indices/readback.json")
    assert {str(m["number"]):m["head_sha"] for m in meta}=={**HEADS,**DIRECT_ANCESTORS,"787":RELEASE["head"]}
    assert all(m["base_sha"]==MAIN and m["draft"] for m in meta)
    d=load("index/followup-dependencies-334.json")
    prev=load("sources/wave-333/index/followup-dependencies-333.json")
    assert (d["heads"],d["main"],d["release_side"],d["preceding_local_seal"])==(HEADS,MAIN,RELEASE,PRIOR)
    historical={str(v["number"]):v["head_sha"] for v in load("indices/historical-readback.json")}
    assert d["upstream_pins"]=={**DIRECT_ANCESTORS,**historical,**prev["heads"],**prev["upstream_pins"]}
    assert d["priority_prs"]==prev["priority_prs"]
    assert d["priority_prs"]==[356,367,693,*range(765,775)]
    assert [(a,b) for a,b,_ in d["edges"][:8]]==[
        (2609,2606),(2609,2214),(2214,1548),(2606,2591),
        (2610,2605),(2605,2602),(2602,2598),(2612,2594)]
    assert d["edges"][8:]==prev["edges"]
    for group,size in (("blobs",31),("wave333-pins",23),("wave332-pins",23),("wave331-pins",22),("antecedent-pins",43)):
        rows=load(f"indices/{group}.json")
        assert len(rows)==size
        for r in rows:
            x=read(r["file"])
            assert {**d["upstream_pins"],**HEADS}[str(r["pr"])]==r["ref"]
            if "size" in r:
                assert len(x)==r["size"]
            assert sha1(f"blob {len(x)}".encode()+b"\0"+x).hexdigest()==r.get("sha",r.get("blob"))
            assert sha256(x).hexdigest()==r["sha256"]
    for pr,mode in MODES.items():
        root=f"sources/{pr}/"
        for line in read(root+mode+"SHA256SUMS").decode().splitlines():
            h,name=line.split()
            assert sha256(read(root+name)).hexdigest()==h
    for name,h in d["ap_antecedent_sha256"].items():
        assert sha256(read(f"sources/weighted-ap-antecedent/{name}")).hexdigest()==h

    archive=load("sources/2612/pinned-parent.json")
    local=f"sources/2612/{archive['filename']}"
    raw=read(local)
    assert sha256(raw).hexdigest()==archive["sha256"]
    assert b64decode("".join(archive["base64"]),validate=True)==raw
    with ZipFile(ROOT/local) as z:
        for f in z.namelist():
            if f in ("README.md","SHA256SUMS","fast_progression.cpp"):
                continue
            assert z.read(f)==read(f"sources/2594/{f}"),f
    assert read("sources/2612/fast_progression.cpp")==read("sources/2596/fast_progression.cpp")
    for f in ("offset_check.py","dual_check.py","check.py","prior_check.py"):
        assert read(f"sources/2610/{f}")==read(f"sources/2605/{f}")

    runtime={"weighted_ap":"2609","two_reservoirs":"2606","exact_full_q":"2591","thinned_q":"2597",
             "adaptive_stepanov":"2584","several_cosets":"2579","cyclotomic_cofactor":"2571",
             "cofactor_exclusion":"2565","hexagon":"2560"}
    for f in (ROOT/"a303656-stage-L20-ranked").glob("*.py"):
        owner=runtime.get(f.stem.removeprefix("replay_L20_"),"2556")
        assert f.read_bytes()==read(f"sources/{owner}/"+f.name)
    past="sources/wave-333/"
    for f,h in load(past+"manifest.json").items():
        if (ROOT/(past+f)).is_file():
            assert sha256(read(past+f)).hexdigest()==h


def same_lines(a,b):
    return Counter(a.splitlines())==Counter(b.splitlines())


def check_results():
    old=load("sources/wave-333/index/certificates.json")
    data=load("index/certificates.json")
    new=data.pop("wave-334")
    assert old==data
    frontier=load("index/best-onsets.json")
    prior=load("sources/wave-333/index/best-onsets.json")
    for pr,(ell,tail,*caps) in NUM.items():
        v=new[pr]
        assert [v[k] for k in ("exponent","tail","safe","physical")]==[ell,tail,*caps]
        assert v["endpoints"]==["X-sigma","2X-sigma"] and v["integer_denominator"]=="floor(2X)-floor(X)"
        assert v["probability_scale"]==10**18 and v["tail_scale"]==10**24
        L=str(Fraction(ell,2**50))
        row=frontier["targeted"].pop(L)
        assert [row[k] for k in ("pr","safe","physical","frontier")]==[int(pr),*caps,True]
        assert receipt(pr)==checked_output(pr)
        lines=receipt(pr).decode().splitlines()
        assert any(s.startswith("direct low "+L+" ") for s in lines)
        for s,cap in zip(lines[-2:],caps):
            _,_,t,p,_=s.split(" ",4)
            assert int(t)==tail and int(p)+224201585006408+2==cap
            head,last=s.rsplit(" ",1)
            assert int(last)==cap and len(literal_eval(head[head.index("["):]))==7
    assert prior==frontier
    for pr in ("2605","2610"):
        assert receipt(pr)==checked_output(pr)
    assert new["2610"]["native_grid_fraction"]=="2245/6912"
    assert new["2610"]["fraction_scope"]=="native exponent grid"
    roots=checked_output("2612").splitlines()
    r=receipt("2612-controls").splitlines()
    assert r[:10]==roots[:10] and r[-1]==b"J47_CONTROL_AND_PARTITION_READY 14"
    p=receipt("2612-parallel-partial").splitlines()
    products={x for x in p if x.startswith(b"J47_MODULAR_PRODUCT ")}
    assert len(products)==10 and products<=set(roots)
    assert b"SIGKILL: 9" in receipt("2612-parallel-error")
    status=new["2612"]["local_full_replay"]
    if status=="PASS_SERIAL":
        assert same_lines(receipt("2612-serial"),checked_output("2612"))
    else:
        assert status=="NOT_COMPLETED"
        partial=receipt("2612-serial").splitlines()
        assert set(partial)<=set(roots)
        assert b"EXCLUDED_J47_POINTS 3835756796" not in partial
    assert new["2612"]["reported_predecessor_full_addresses"]==3835756796
    assert new["2612"]["local_controls"]=="PASS"
    assert receipt("2609-with-modulus")==receipt("2609")


def run(heavy):
    with TemporaryDirectory(prefix="wave334-") as d:
        worker=Path(d)/"phase47-worker"
        check_call(["c++","-O3",str(ROOT/"sources/2612/fast_progression.cpp"),"-lgmpxx","-lgmp","-o",str(worker)])
        py=[sys.executable,"-IB"]
        ap="a303656-stage-L20-ranked/replay_L20_weighted_ap.py"
        phase_args=["sources/2612/verify_phase47.py","sources/2612/D13_fixed_U_mixed_p2p3_low_complete.zip",str(worker)]
        jobs=[
          ("independent",ROOT,py+["independent.py"]),
          ("2605",ROOT/"sources/2605",py+["offset_check.py"]),
          ("2610",ROOT/"sources/2610",py+["check_new.py"]),
          ("2606",ROOT,py+["replay_2606_scalar.py"]),
          ("2609-with-modulus" if heavy else "2609",ROOT,py+[ap,".","full","hex"]+(["--verify-modulus"] if heavy else [])),
          ("2612-controls",ROOT,py+phase_args+["--check-controls-only"]),
        ]
        for k,cwd,cmd in jobs:
            assert check_output(cmd,cwd=cwd)==receipt(k),k
            print("exact replay",k,flush=True)
        if heavy:
            output=check_output(py+phase_args+["--serial"],cwd=ROOT)
            assert same_lines(output,checked_output("2612"))
            print("exact replay 2612 full serial",flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--run",action="store_true")
    p.add_argument("--heavy",action="store_true")
    a=p.parse_args()
    count=check_manifest()
    check_sources()
    check_results()
    print("Wave 334 manifest and pinned receipts verified",count,flush=True)
    if a.run or a.heavy:
        run(a.heavy)
