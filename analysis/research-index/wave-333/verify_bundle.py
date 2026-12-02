"""Verify or replay sealed Wave 333 without network access."""
import argparse
from ast import literal_eval
from base64 import b64decode
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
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
PRIOR="dbeee3e326f75556263113011e46e15911c2d144"
RELEASE={"pr":787,"head":"5ee297184643b84b510efcf3246d41db7d120af3",
         "tree_reported_by_root":"52f44eac5f4c6b783a8152e63d3fda6f36dc3018"}
HEADS={"2591":"4b9b3c246f5b4b3e413cc25006a74cd57d37baf7",
       "2597":"648a38209f34440024a3b74fd08f4af945a9e8f6",
       "2596":"d064260d7602b2f48067bf65a894e5630a738826",
       "2594":"4e5a99771d7a782c6bed7683ef6dba7b910a1f7d"}
MODES={"2591":"EXACT_FULL_Q_","2597":"THINNED_Q_","2596":"","2594":""}
NUM={"2591":(1047990034,303400698639514451,73532908954712705,73500360690373099),
     "2597":(1021199368,312419952151476666,75564593819597235,75531578997952331)}


def read(f):
    return (ROOT/f).read_bytes()


def load(f):
    return json.loads(read(f))


def receipt(k):
    return read(f"receipts/{k}.txt")


def check_manifest():
    registry=load("manifest.json")
    actual={f.relative_to(ROOT).as_posix() for f in ROOT.rglob("*")
            if f.is_file() and f!=ROOT/"manifest.json" and ".git" not in f.parts}
    assert actual==set(registry),(actual-set(registry),set(registry)-actual)
    for f,h in registry.items():
        assert sha256(read(f)).hexdigest()==h,f
    return len(actual)


def check_sources():
    meta=load("indices/readback.json")
    assert {str(m["number"]):m["head_sha"] for m in meta}=={**HEADS,"787":RELEASE["head"]}
    assert all(m["base_sha"]==MAIN and m["draft"] for m in meta)
    d=load("index/followup-dependencies-333.json")
    prior=load("sources/wave-332/index/followup-dependencies-332.json")
    assert d["main"]==MAIN and d["heads"]==HEADS
    assert (d["release_side"],d["preceding_local_seal"])==(RELEASE,PRIOR)
    assert d["priority_prs"]==prior["priority_prs"]
    assert d["upstream_pins"]=={**prior["heads"],**prior["upstream_pins"]}
    assert [(a,b) for a,b,_ in d["edges"][:4]]==[(2591,2584),(2597,2591),(2596,2585),(2594,2596)]
    assert d["edges"][4:]==prior["edges"]
    for s,size in (("blobs",23),("wave332-pins",23),("wave331-pins",22),("antecedent-pins",43)):
        rows=load(f"indices/{s}.json")
        assert len(rows)==size
        for p in rows:
            a=read(p["file"])
            assert {**d["upstream_pins"],**HEADS}[str(p["pr"])]==p["ref"]
            if "size" in p:
                assert len(a)==p["size"]
            assert sha1(f"blob {len(a)}".encode()+b"\0"+a).hexdigest()==p.get("sha",p.get("blob"))
            assert sha256(a).hexdigest()==p["sha256"]
    for pr,mode in MODES.items():
        base=f"sources/{pr}/"
        for line in read(base+mode+"SHA256SUMS").decode().splitlines():
            h,name=line.split()
            assert sha256(read(base+name)).hexdigest()==h,(pr,name)
    inputs={"exact_full_q":"2591","thinned_q":"2597","adaptive_stepanov":"2584","several_cosets":"2579",
            "cyclotomic_cofactor":"2571","cofactor_exclusion":"2565","hexagon":"2560"}
    for f in (ROOT/"a303656-stage-L20-ranked").glob("*.py"):
        owner=inputs.get(f.stem.removeprefix("replay_L20_"),"2556")
        assert f.read_bytes()==read(f"sources/{owner}/"+f.name)
    for pr,antecedent in (("2594","2596"),("2596","2585")):
        base=f"sources/{pr}/"
        pin=load(base+"pinned-parent.json")
        raw=read(base+pin["filename"])
        assert sha256(raw).hexdigest()==pin["sha256"]
        assert b64decode("".join(pin["base64"]),validate=True)==raw
        with ZipFile(ROOT/base/pin["filename"]) as z:
            for f in z.namelist():
                if f not in ("README.md","SHA256SUMS"):
                    assert z.read(f)==read(f"sources/{antecedent}/"+f)
    past="sources/wave-332/"
    for f,h in load(past+"manifest.json").items():
        if (ROOT/(past+f)).is_file():
            assert sha256(read(past+f)).hexdigest()==h


def lines_equal(a,b):
    return Counter(a.splitlines())==Counter(b.splitlines())


def check_results():
    c=load("index/certificates.json")
    fresh=c.pop("wave-333")
    assert c==load("sources/wave-332/index/certificates.json")
    previous=load("sources/wave-332/index/best-onsets.json")
    next_=load("index/best-onsets.json")
    assert fresh["2597"]["tail"]==fresh["2597"]["supplement"]+fresh["2591"]["tail"]
    assert fresh["2597"]["supplement"]==9019253511962215
    for pr in HEADS:
        known=read(f"sources/{pr}/"+MODES[pr]+"ROOT_REPLAY.txt")
        seen=receipt(pr)
        assert lines_equal(known,seen) if pr=="2596" else known==seen,pr
    for pr,(ell,tail,*caps) in NUM.items():
        v=fresh[pr]
        assert [v[k] for k in ("exponent","tail","safe","physical")]==[ell,tail,*caps]
        L=str(Fraction(ell,2**50))
        row=next_["targeted"].pop(L)
        assert [row[k] for k in ("pr","safe","physical","frontier")]==[int(pr),*caps,True]
        assert v["integer_denominator"]=="floor(2X)-floor(X)" and v["endpoints"]==["X-sigma","2X-sigma"]
        assert v["tail_scale"]==10**24 and v["probability_scale"]==10**18
        lines=receipt(pr).decode().splitlines()
        assert any(x.startswith("direct low "+L+" ") for x in lines)
        for x,cap in zip(lines[-2:],caps):
            _,_,paid_tail,paid,_=x.split(" ",4)
            assert (int(paid_tail),int(paid)+224201585006408+2)==(tail,cap)
            head,last=x.rsplit(" ",1)
            assert int(last)==cap and len(literal_eval(head[head.index("["):]))==7
    assert next_==previous
    assert b"COMPLETE_PHASES 426195200 150935554 605924" in receipt("2596")
    assert b"COMPLETE_MIXED_P2_P3_LOWER_PHASES 295 176288660" in receipt("2594")
    assert all(fresh[pr]["phase47"]=="OPEN" for pr in ("2594","2596"))
    m=receipt("modulus").decode().splitlines()
    assert m[0]=="exact bit lengths qz qt r3 r5 q3 Q: 96817986 387272489 357097712 70580784 453562528 523994786"
    assert m[1].startswith("exact stripping band removed Qprime: 13411390 13395334 ")
    assert int(m[1].split()[-1])==fresh["2597"]["independent_qprime_bit_length"]==510599452


def run():
    with TemporaryDirectory(prefix="wave333-") as d:
        temp=Path(d)
        mod=temp/"modulus"
        worker=temp/"phase-worker"
        for src,dest in ((ROOT/"check_modulus.cpp",mod),(ROOT/"sources/2596/fast_progression.cpp",worker)):
            check_call(["c++","-O3",str(src),"-lgmpxx","-lgmp","-o",str(dest)])
        cmd=[sys.executable,"-IB"]
        s="a303656-stage-L20-ranked/"
        jobs={
          "independent":cmd+["independent.py"],
          "2591":cmd+[s+"replay_L20_exact_full_q.py",".","full","hex"],
          "2597":cmd+[s+"replay_L20_thinned_q.py",".","full","hex","--mobius"],
          "2596":cmd+["sources/2596/verify_fast_phases.py","sources/2596/D13_fixed_U_mixed_and_phase49.zip",str(worker)],
          "2594":cmd+["sources/2594/verify_low_complements.py","sources/2594/D13_fixed_U_interpolated_phases.zip",str(worker)],
          "modulus":[str(mod)]}
        def replay(k):
            output=check_output(jobs[k],cwd=ROOT)
            assert lines_equal(output,receipt(k)) if k=="2596" else output==receipt(k),k
            print("exact replay",k,flush=True)
        # Limit simultaneous large GMP reconstructions.
        with ThreadPoolExecutor(max_workers=3) as pool:
            list(pool.map(replay,jobs))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--run",action="store_true")
    args=p.parse_args()
    n=check_manifest()
    check_sources()
    check_results()
    print("Wave 333 manifest and pinned receipts verified",n,flush=True)
    if args.run:
        run()
