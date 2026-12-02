"""Verify immutable Wave 332 evidence and rerun it without the network."""
import argparse
from ast import literal_eval
from base64 import b64decode
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
from subprocess import check_call, check_output
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
PRIOR="a27052f0d9a45121a43f875513db3abd5ca96ab6"
HEADS={
  "2584":"790918fb93e40cd8e42f7fdbad2f5449f56daa8a",
  "2579":"3950c4be33fc185ce0783dd4af8f604df910d729",
  "2585":"415b33a42f4ae7d56278ee5a464d7fbfd4c790f7",
  "2577":"7029c9801df9c3a39e095af3d15313d963fb3e1e",
}
RELEASE={"pr":787,"head":"00a8345fcc541fa5a75bdc3f61f93bd2b9ed8c2f",
         "tree_reported_by_root":"9b2b9c2084f4bb6626641c8211d5b480da089c92"}
REPLAY_NAMES={
  "2579":"SEVERAL_COSETS_ROOT_REPLAY.txt",
  "2584":"ADAPTIVE_STEPANOV_ROOT_REPLAY.txt",
  "2577":"ROOT_REPLAY.txt",
  "2585":"ROOT_REPLAY.txt",
}
NUM={
  "2579":(327559218858420858,912391726969322,73877081099004615,73844963376365584),
  "2584-original":(303400698639514451,976914637920878,72217498159058219,72185380436419189),
  "2584-earlier":(303400698639514451,976914637920878,73289409317385532,73256942266275122),
}


def read(f):
    return (ROOT/f).read_bytes()


def load(f):
    return json.loads(read(f))


def sha(f):
    return sha256(read(f)).hexdigest()


def receipt(k):
    return read(f"receipts/{k}.txt")


def check_manifest():
    rows=load("manifest.json")
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()
           and p!=ROOT/"manifest.json" and not set(p.parts)&{".git","__pycache__"}}
    assert files==set(rows),(files-set(rows),set(rows)-files)
    for f,h in rows.items():
        assert sha(f)==h,f
    return len(rows)


def check_pins():
    meta=load("indices/readback.json")
    assert {str(m["number"]):m["head_sha"] for m in meta}==HEADS
    assert all(m["base_sha"]==MAIN and m["draft"] for m in meta)
    deps=load("index/followup-dependencies-332.json")
    assert (deps["heads"],deps["main"],deps["preceding_local_seal"],deps["release_side"])==(HEADS,MAIN,PRIOR,RELEASE)
    assert load("indices/release-readback.json")=={**RELEASE,"base":MAIN,"draft":True}
    w331=load("sources/wave-331/index/followup-dependencies-331.json")
    assert deps["priority_prs"]==w331["priority_prs"]
    assert deps["upstream_pins"]=={**w331["heads"],**w331["upstream_pins"]}
    assert deps["edges"][4:]==w331["edges"]
    assert [(a,b) for a,b,_ in deps["edges"][:4]]==[(2584,2579),(2579,2571),(2585,2577),(2577,2572)]
    upstream=deps["upstream_pins"]
    for name,n in (("blobs",23),("wave331-pins",22),("antecedent-pins",43)):
        rows=load(f"indices/{name}.json")
        assert len(rows)==n
        for row in rows:
            data=read(row["file"])
            assert sha256(data).hexdigest()==row["sha256"]
            if "size" in row:
                assert len(data)==row["size"]
            assert sha1(f"blob {len(data)}".encode()+b"\0"+data).hexdigest()==row.get("sha",row.get("blob"))
            assert {**upstream,**HEADS}[str(row["pr"])]==row["ref"]
    for pr in HEADS:
        mode=REPLAY_NAMES[pr].replace("ROOT_REPLAY.txt","SHA256SUMS")
        path=f"sources/{pr}/"
        for line in read(path+mode).decode().splitlines():
            h,fn=line.split()
            assert sha(path+fn)==h
    for f in (ROOT/"a303656-stage-L20-ranked").glob("*.py"):
        opt={"replay_L20_adaptive_stepanov.py":"2584","replay_L20_several_cosets.py":"2579",
             "replay_L20_cyclotomic_cofactor.py":"2571","replay_L20_cofactor_exclusion.py":"2565",
             "replay_L20_hexagon.py":"2560"}
        assert f.read_bytes()==read(f"sources/{opt.get(f.name,'2556')}/"+f.name)
    for own,prev,program in [
          ("2585","2577","verify_residual_classes.py"),("2577","2572","verify_inverse_square_axis.py"),
          ("2572","2564","verify_signed_height_phase.py"),("2564","2559","verify_weighted_complement.py")]:
        pin=load(f"sources/{own}/pinned-parent.json")
        p=f"sources/{own}/"+pin["filename"]
        assert sha(p)==pin["sha256"]
        assert read(p)==b64decode("".join(pin["base64"]),validate=True)
        with ZipFile(ROOT/p) as z:
            # Compare inherited mathematical bytes and the nested archive.
            math=["PROOF.md",program,*[f for f in z.namelist() if f.endswith(".zip")]]
            assert all(z.read(f)==read(f"sources/{prev}/{f}") for f in math),(own,prev,math)
    for base in ("a303656-codex-audit/updates/wave-309/","sources/wave-331/"):
        for f,h in load(base+"manifest.json").items():
            if (ROOT/(base+f)).is_file():
                assert sha(base+f)==h


def same_lines(a,b):
    # The GMP workers can finish in different orders.
    return Counter(a.splitlines())==Counter(b.splitlines())


def check_ledgers():
    old=load("sources/wave-331/index/certificates.json")
    new=load("index/certificates.json")
    row=new.pop("wave-332")
    assert new==old
    for key,expected in NUM.items():
        B,refund,*caps=expected
        txt=receipt(key).decode()
        lines=txt.splitlines()
        assert sum(literal_eval(lines[0].partition("rebates ")[2]))==refund
        gross=row[key[:4]]["gross"]
        diagonal,off,retained,pterm,total=literal_eval(next(l.split("tail ")[1] for l in lines if l.startswith("lower-order directed tail ")))
        assert (diagonal,retained,pterm)==(2801378708131500,6874886269932490,22402026693381137)
        assert total+2==B and gross-refund==off and B==off+diagonal+retained+pterm+1
        for line,cap in zip(lines[-2:],caps):
            _,_,tail,paid,_=line.split(" ",4)
            assert int(tail)==B and int(paid)+224201585006408+2==cap
            prev,last=line.rsplit(" ",1)
            assert int(last)==cap and len(literal_eval(prev[prev.index("["):]))==7
        d=row[key[:4]]
        assert d["integer_denominator"]=="floor(2X)-floor(X)" and d["moduli"]==["Q","Q_I"]
        assert d["physical_endpoints"]==["X-sigma","2X-sigma"]
        assert d["tail"]==B and d["credit"]==refund
        assert d["earlier" if key.endswith("earlier") else "original"]==caps
    assert "direct low 251/268435456 (56744262141173, 36581425812560)" in receipt("2584-earlier").decode()
    assert row["2584"]["earlier_exponent"]==251*2**22
    assert row["2584"]["previous_projection_credit_applied_earlier"] is False
    combined=b"Original onset\n"+receipt("2584-original")+b"\nEarlier onset\n"+receipt("2584-earlier")
    assert combined.strip()==read(f"sources/2584/{REPLAY_NAMES['2584']}").strip()
    for pr in ("2579","2577","2585"):
        expected=read(f"sources/{pr}/{REPLAY_NAMES[pr]}")
        assert same_lines(receipt(pr),expected) if pr=="2585" else receipt(pr)==expected
    assert b"EXACT_HIGH_PHASES 47355022 18866942 1034729" in receipt("2585")
    assert row["2585"]["j49_addresses"]==47355022
    prev=load("sources/wave-331/index/best-onsets.json")
    current=load("index/best-onsets.json")
    prev["targeted"].pop("1/1048576")
    for f,tag in (("1/1048576","original"),("251/268435456","earlier")):
        x=current["targeted"].pop(f)
        assert [x[k] for k in ("pr","safe","physical","frontier")]==[2584,*row["2584"][tag],True]
    assert current==prev


def run(stdlib):
    with TemporaryDirectory(prefix="wave332-") as d:
        c=ROOT/"sources/2585"
        binary=Path(d)/"phase-worker"
        optional=[]
        if not stdlib:
            check_call(["cc","-O3",str(c/"exact_progression.c"),"-lgmp","-o",str(binary)])
            optional=["--native",str(binary)]
        stage="a303656-stage-L20-ranked/"
        shared=[".","full","hex"]
        jobs=[
          ("independent",ROOT,["independent.py"]),
          ("2579",ROOT,[stage+"replay_L20_several_cosets.py",*shared]),
          ("2584-original",ROOT,[stage+"replay_L20_adaptive_stepanov.py",*shared]),
          ("2584-earlier",ROOT,[stage+"replay_L20_adaptive_stepanov.py",*shared,"early"]),
          ("2577",ROOT/"sources/2577",["verify_residual_classes.py","D13_fixed_U_inverse_square_axis.zip"]),
          ("2585",c,["verify_mixed_and_phase49.py","D13_fixed_U_residual_classes.zip",*optional])
        ]
        def replay(case):
            key,cwd,args=case
            actual=check_output([sys.executable,"-IB",*args],cwd=cwd)
            expected=receipt(key)
            assert same_lines(actual,expected) if key=="2585" else actual==expected,key
            return key
        with ThreadPoolExecutor(max_workers=4) as pool:
            for key in pool.map(replay,jobs):
                print("exact replay",key,flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--run",action="store_true")
    p.add_argument("--stdlib",action="store_true")
    arg=p.parse_args()
    count=check_manifest()
    check_pins()
    check_ledgers()
    print("Wave 332 manifest and pinned receipts verified",count,flush=True)
    if arg.run:
        run(arg.stdlib)
