"""Check exact Wave 335 source pins, receipts and optional offline replays."""
import argparse
from ast import literal_eval
from fractions import Fraction
from hashlib import sha1,sha256
import json
import os
from pathlib import Path
from subprocess import check_output
import sys

ROOT=Path(__file__).resolve().parent
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
PRIOR="1a8e7cb3c8d4518c82b3060acdeeed68eabf2aa6"
RELEASE={"pr":787,"head":"528a4007bfea1d4ff3dbcb77eb038ecfc2e9f482",
         "tree_reported_by_root":"a055122eae0e711212a2497fbd836620057f5c6f",
         "exact_paths_reported_by_root":425}
HEADS={"2623":"6158cb21dc90a036e1ca2f34ae3afcf9071a33d4",
       "2625":"cff04cb66b33f498c675644a082c10a63cb4b800",
       "2627":"f3fd00fff029b3b4785a31c2983141f63e13ba79"}
ANCESTORS={"2614":"41e497556caf81b8e26b2140f234f1ab5981fb3b",
           "2619":"5d71669b8f167aa55280aee3e49d715f471b3a87",
           "2613":"6ffb5474d89ae9382619792ad2ca43eea3d95543"}
MODES={"2623":"EXTRA_BASE3_","2625":"LATTICE_CONDUCTOR_","2627":"",
       "2614":"RETAINED_SATURATION_","2619":"","2613":""}
NUM={
 "2625":(640000000,375913635795596043,101171328983524011,101137466861830714),
 "2623":(769856518,375913635795596043,87961927757742130,87931423271211275),
 "2614":(837533784,363352844221111871,81892391673049866,81863289781211298),
}
RECEIPTS={"2625":"2625","2623":"2623-construction-and-scalers","2614":"2614","2627":"2627-lean"}
RUNTIME={"2625":"replay_lattice_split.py","2623":"replay_extra_band.py","2614":"replay_retained_saturation.py"}


def read(f):
    return (ROOT/f).read_bytes()


def load(f):
    return json.loads(read(f))


def sha(f):
    return sha256(read(f)).hexdigest()


def receipt(k):
    return read(f"receipts/{RECEIPTS.get(k,k)}.txt")


def expected(k):
    return read(f"sources/{k}/{MODES[k]}ROOT_REPLAY.txt")


def manifest():
    data=load("manifest.json")
    files={f.relative_to(ROOT).as_posix() for f in ROOT.rglob("*")
           if f.is_file() and f!=ROOT/"manifest.json" and ".git" not in f.parts}
    assert files==set(data)
    for f,h in data.items():
        assert sha(f)==h,f
    return len(files)


def sources():
    meta=load("indices/readback.json")
    assert {str(m["number"]):m["head_sha"] for m in meta}=={**HEADS,**ANCESTORS,"787":RELEASE["head"]}
    assert all(m["base_sha"]==MAIN and m["draft"] for m in meta)
    d=load("index/followup-dependencies-335.json")
    prev=load("sources/wave-334/index/followup-dependencies-334.json")
    assert [d[k] for k in ("main","heads","release_side","preceding_local_seal")]==[MAIN,HEADS,RELEASE,PRIOR]
    assert d["upstream_pins"]=={**ANCESTORS,**prev["heads"],**prev["upstream_pins"]}
    assert d["priority_prs"]==prev["priority_prs"]==[356,367,693,*range(765,775)]
    assert [(a,b) for a,b,_ in d["edges"][:6]]==[
        (2623,2614),(2625,2623),(2625,2214),(2627,2619),(2627,2613),(2614,2609)]
    assert d["edges"][6:]==prev["edges"]
    for group,n in (("blobs",45),("wave334-pins",31),("wave333-pins",23),("wave332-pins",23),
                    ("wave331-pins",22),("antecedent-pins",43)):
        rows=load(f"indices/{group}.json")
        assert len(rows)==n,(group,n,len(rows))
        for p in rows:
            x=read(p["file"])
            assert {**d["upstream_pins"],**HEADS}[str(p["pr"])]==p["ref"]
            if "size" in p:
                assert p["size"]==len(x)
            assert p["sha256"]==sha256(x).hexdigest()
            assert p.get("sha",p.get("blob"))==sha1(f"blob {len(x)}".encode()+b"\0"+x).hexdigest()
    for pr,prefix in MODES.items():
        for line in read(f"sources/{pr}/{prefix}SHA256SUMS").decode().splitlines():
            h,name=line.split()
            assert sha(f"sources/{pr}/"+name)==h
    for f in ("MovingOffset.lean","LocalObstruction.lean","Inert.lean","H91.lean"):
        assert read(f"sources/2627/{f}")==read(f"sources/2619/{f}")
    assert d["shaped_source_sha256"]==sha("sources/shaped-antecedent/SHAPED_LATTICE_PROOF.md")
    runtime={**{v:k for k,v in RUNTIME.items()},"replay_L20_weighted_ap.py":"2609","replay_L20_two_reservoirs.py":"2606",
             "replay_L20_exact_full_q.py":"2591","replay_L20_thinned_q.py":"2597","replay_L20_adaptive_stepanov.py":"2584",
             "replay_L20_several_cosets.py":"2579","replay_L20_cyclotomic_cofactor.py":"2571",
             "replay_L20_cofactor_exclusion.py":"2565","replay_L20_hexagon.py":"2560"}
    for f in (ROOT/"a303656-stage-L20-ranked").glob("*.py"):
        assert f.read_bytes()==read(f"sources/{runtime.get(f.name,'2556')}/"+f.name)
    past="sources/wave-334/"
    for f,h in load(past+"manifest.json").items():
        if (ROOT/(past+f)).is_file():
            assert sha(past+f)==h


def proof_lines(x):
    return [s for s in x.splitlines() if not s.endswith(b": OK")]


def ledgers():
    old=load("sources/wave-334/index/certificates.json")
    full=load("index/certificates.json")
    new=full.pop("wave-335")
    assert full==old
    frontier=load("index/best-onsets.json")
    prev=load("sources/wave-334/index/best-onsets.json")
    for pr,(ell,tail,*caps) in NUM.items():
        v=new[pr]
        assert [v[k] for k in ("exponent","tail","safe","physical")]==[ell,tail,*caps]
        assert v["endpoints"]==["X-sigma","2X-sigma"]
        assert v["integer_denominator"]=="floor(2X)-floor(X)"
        assert v["probability_scale"]==10**18 and v["tail_scale"]==10**24
        L=str(Fraction(ell,2**50))
        z=frontier["targeted"].pop(L)
        if pr=="2614":
            assert prev["targeted"].pop(L)["pr"]==2609
        assert [z[k] for k in ("pr","safe","physical","frontier")]==[int(pr),*caps,True]
        seen=receipt(pr)
        assert seen==expected(pr),pr
        lines=seen.decode().splitlines()
        assert any(x.startswith("direct low "+L+" ") for x in lines)
        for s,cap in zip(lines[-2:],caps):
            _,_,t,paid,_=s.split(" ",4)
            assert int(t)==tail and int(paid)+224201585006408+2==cap
            head,last=s.rsplit(" ",1)
            assert int(last)==cap and len(literal_eval(head[head.index("["):]))==7
    original=str(Fraction(849346562,2**50))
    changed=frontier["targeted"][original]
    assert changed["pr"]==2606 and changed["frontier"] is False
    prev["targeted"][original]["frontier"]=False
    assert frontier==prev
    assert new["2623"]["tail"]==new["2614"]["tail"]+new["2623"]["supplement"]
    assert new["2625"]["tail"]==new["2623"]["tail"] and new["2625"]["signed_period_log2_upper"]==292119629
    rc=load("indices/replay-commands.json")
    assert rc=={"2623":{"flag":"--verify-band","exit_code":0},"2614":{"flag":"--verify-near","exit_code":0},
                "2625":{"flag":None,"exit_code":0},"2627":{"clean_kernel_build":True,"exit_code":0}}
    lean=receipt("2627")
    assert proof_lines(lean)==proof_lines(expected("2627"))
    checks={line.split()[1].encode()+b": OK" for line in read("sources/2627/SHA256SUMS").decode().splitlines()}
    assert {s for s in lean.splitlines() if s.endswith(b": OK")}==checks
    axioms=[s for s in lean.splitlines() if b"depends on axioms" in s]
    assert len(axioms)==10 and all(s.endswith(b"[propext, Classical.choice, Quot.sound]") for s in axioms)
    assert b"false = true" in lean and b"is false" in lean
    assert new["2627"]["first_lift_class"]==165 and new["2627"]["even_valuation"]==2


def run(heavy):
    assert check_output([sys.executable,"-IB","independent.py"],cwd=ROOT)==receipt("independent")
    print("exact replay independent",flush=True)
    for pr in ("2614","2623","2625"):
        args=[sys.executable,"-IB","a303656-stage-L20-ranked/"+RUNTIME[pr],".","full","hex"]
        if heavy and pr in ("2614","2623"):
            args+=["--verify-near" if pr=="2614" else "--verify-band"]
        assert check_output(args,cwd=ROOT)==receipt(pr),pr
        print("exact replay",pr,flush=True)


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--run",action="store_true")
    p.add_argument("--heavy",action="store_true")
    p.add_argument("--lean",type=Path)
    a=p.parse_args()
    n=manifest()
    sources()
    ledgers()
    print("Wave 335 manifest and pinned receipts verified",n,flush=True)
    if a.lean:
        o=check_output(["bash",str(ROOT/"sources/2627/replay.sh")],
                       env={**os.environ,"LEAN":str(a.lean.resolve())})
        assert proof_lines(o)==proof_lines(receipt("2627"))
        print("exact replay 2627 kernel and negative mutation",flush=True)
    if a.run or a.heavy:
        run(a.heavy)
