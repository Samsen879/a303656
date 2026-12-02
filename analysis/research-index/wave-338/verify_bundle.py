"""Validate Wave 338 hashes, receipts, and optional complete offline runs."""
from argparse import ArgumentParser
from ast import literal_eval
from fractions import Fraction
from hashlib import sha1, sha256
import json
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import os
import re
import sys

ROOT=Path(__file__).resolve().parent
OLD="sources/wave-337/"
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={
    "2685":"6d340eb41fcb9b970efa89df73203bbc35acbc58",
    "2694":"a74a038a02ad03d3c5680544ce689cd680c47123",
    "2692":"ace07147cf8b5ac45e723258b5c1a48510b466ef",
}
RELEASE={
    "pr":787,"head":"f505819d208c35133f47b5d5f2896afbdce1c54e",
    "tree_reported_by_root":"27266527a181fcbf8b706a292e91ac27308fb62e",
    "exact_paths_reported_by_root":723,"checked_readme_blob":"2657f70ecb49191cbd5de666e4200633b8deb1b4",
}
WINDOWS={
    "2694":(79000000,577943593787326107,577833367327244328,"JOINT_RETAINED_ROOT_REPLAY.txt"),
    "2690":(79000000,665815743233922120,665705516773840341,"RANK_PREFIX_ROOT_REPLAY.txt"),
    "2676":(79000000,938276768130129418,938166541670047639,"PROGRESSION_79_ROOT_REPLAY.txt"),
    "2672":(98000000,703694128365136640,703596432182653272,"HEAT_AP_98_ROOT_REPLAY.txt"),
    "2664":(125000000,516158409832937872,516073153102527455,"FIRST_CYCLE_ROOT_REPLAY.txt"),
}
ARCHIVES={
    "D13_fixed_U_qp2_low_prime_split.zip":"28b1531ace15a163ca8397391399d2b0db9757a4156af555df8cd1aa7cbd8bac",
    "D13_fixed_U_qp2_periodic_mask_product.zip":"eaa5c23e112b79eba5f5fd30c860d4efe21d62bb55980b7f435cb5603a84c1c6",
    "D13_fixed_U_qp2_stride_saturation.zip":"0b6147be7a918606ff1a67396cb55fc1ac285f8abe243a54bccd77ec60836461",
}
D13_SHA="1479e613caa58fcd800f8269276aef754c143d3f8cdaafff19489cbc28a47e07"
PRODUCT_SHA="b2aed4744de6e8e567acc3a33ba738ce504619c76645b8f046f5acbd9ad58d2c"


def read(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(read(path))


def sha(path):
    return sha256(read(path)).hexdigest()


def receipt(key):
    return read(f"receipts/{key}.txt")


def manifest():
    m=load("manifest.json")
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
           if p.is_file() and p!=ROOT/"manifest.json" and ".git" not in p.parts}
    assert files==set(m)
    for f,h in m.items():
        assert sha(f)==h,f
    for f,h in load(OLD+"manifest.json").items():
        if (ROOT/(OLD+f)).is_file():
            assert sha(OLD+f)==h,f
        if f.startswith(("sources/","a303656-stage-L20-ranked/","a303656-codex-audit/")):
            assert sha(f)==h,f
    return len(files)


def verify_pins():
    d=load("index/followup-dependencies-338.json")
    old=load(OLD+"index/followup-dependencies-337.json")
    rows=load("indices/readback.json")
    antecedents=load("indices/antecedent-readback-338.json")
    assert {str(x["number"]):x["head_sha"] for x in rows}==HEADS
    assert all(x["base_sha"]==MAIN and x["draft"] for x in rows+antecedents)
    assert d["upstream_pins"]=={**old["upstream_pins"],**old["heads"],
        **{str(x["number"]):x["head_sha"] for x in antecedents}}
    assert d["main"]==MAIN and d["heads"]==HEADS
    assert d["preceding_local_seal"]=="a205d1ef232c43bc6440be5a5168d922d97eae61"
    assert d["release_side"]==load("indices/wave338-release-readback.json")==RELEASE
    assert d["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert d["edges"][15:]==old["edges"]
    assert [(a,b) for a,b,_ in d["edges"][:15]]==[
        (2685,2661),(2685,2665),(2685,2669),(2685,2674),(2685,2677),(2685,2681),
        (2694,2690),(2690,2676),(2676,2672),(2672,2664),(2664,2646),
        (2692,2671),(2692,2684),(2684,2675),(2692,2656),
    ]
    pins={**d["upstream_pins"],**HEADS}
    for name,n in (("blobs",35),("new-antecedent-pins",34),("wave337-pins",36),
                   ("wave337-antecedent-pins",37),("wave336-pins",48),("wave335-pins",45),
                   ("wave334-pins",31),("wave333-pins",23),("wave332-pins",23),("wave331-pins",22),
                   ("antecedent-pins",43),("phase-antecedent-pins",18)):
        rows=load(f"indices/{name}.json")
        assert len(rows)==n,name
        for r in rows:
            data=read(r["file"])
            assert pins[str(r["pr"])]==r["ref"]
            assert sha256(data).hexdigest()==r["sha256"]
            assert sha1(f"blob {len(data)}".encode()+b"\0"+data).hexdigest()==r.get("sha",r.get("blob"))
            if "size" in r:
                assert len(data)==r["size"]
    for pr in ("2685","2694","2692","2690","2676","2672","2664"):
        for line in read(f"sources/{pr}/SHA256SUMS").decode().splitlines():
            h,name=line.split()
            assert sha(f"sources/{pr}/{name}")==h
    for p,mods in (("2684",("ClockLift","ClockTower","PeriodicCounts","RootFiberTruncation","ValuationShells")),
                   ("2656",("Inert","OddValuation","LocalObstruction","H91","MovingOffset","ClockPower",
                            "QuadraticClockLift","NativeH91"))):
        for m in mods:
            assert read(f"sources/{p}/{m}.lean")==read(f"sources/2692/{m}.lean")
    files=(("2694","replay_joint_retained_prefix.py"),("2690","replay_rank_prefix_reprice.py"),
           ("2676","replay_progression_79.py"),("2672","replay_heat_ap_98.py"),
           ("2664","replay_first_cycle.py"),("2646","replay_signed_bonferroni.py"))
    for (p,f),(q,g) in zip(files,files[1:]):
        assert read(f"a303656-stage-L20-ranked/{f}")==read(f"sources/{p}/{f}")
        assert sha(f"sources/{q}/{g}").encode() in read(f"sources/{p}/{f}")
    assert sha("sources/2664/replay_first_cycle.py")==sha("a303656-stage-L20-ranked/replay_first_cycle.py")
    for name,h in ARCHIVES.items():
        inp=ROOT/"sources/2685"/name
        assert h==sha(f"sources/2685/{name}")==sha(f"sources/2661/{name}")
        with ZipFile(inp) as z:
            assert z.testzip() is None


def stable_d13(z):
    windows,other={},[]
    for line in z.splitlines():
        if line.startswith(b"B3117_WINDOW "):
            key=literal_eval(line.decode().split(" ",1)[1].split(")",1)[0]+")")
            line,elapsed=line.rsplit(maxsplit=1)
            assert re.fullmatch(rb"[0-9]+(?:\.[0-9]+)?",elapsed)
            assert key not in windows
            windows[key]=line
        elif line.startswith(b"B3117_PRODUCT "):
            other.append(line.rsplit(maxsplit=1)[0])
        elif not line.startswith(b"B3117_RECEIPT "):
            other.append(line)
    assert len(windows)==48
    return other,windows


def lean_proofs(z):
    return [line for line in z.splitlines() if not line.endswith(b": OK")]


def verify_status():
    old=load(OLD+"index/certificates.json")
    current=load("index/certificates.json")
    new=current.pop("wave-338")
    assert current==old
    front=load("index/best-onsets.json")
    old_front=load(OLD+"index/best-onsets.json")
    for pr,(ell,sa,ph,name) in WINDOWS.items():
        row=new[pr]
        assert [row[k] for k in ("exponent","safe","physical")]==[ell,sa,ph]
        assert row["integer_denominator"]=="floor(2X)-floor(X)"
        assert row["endpoints"]==["X-sigma","2X-sigma"]
        assert row["status"]==("wave-338 full replay" if pr=="2694" else "pinned antecedent receipt")
        if pr in ("2664","2694"):
            r=front["targeted"].pop(str(Fraction(ell,2**50)))
            assert [r[k] for k in ("pr","safe","physical","frontier")]==[int(pr),sa,ph,True]
        else:
            assert not row["frontier"]
        text=read(f"sources/{pr}/{name}")
        if pr=="2694":
            assert text==receipt("2694")
        lines=[s for s in text.decode().splitlines() if s.startswith("caps_")]
        assert len(lines)==2
        for l,n in zip(lines,(sa,ph)):
            a,b=l.rsplit(" ",1)
            assert int(b)==n
            tail,payment=map(int,a.split()[2:4])
            assert tail==row["tail"]==375913635795596043
            assert payment+224201585006408+2==n
            assert len(literal_eval(a[a.index("["):]))==7
    assert front==old_front
    assert new["2694"]["overlap_floor_gain"]==300810500494
    assert new["2694"]["countercontrol_excess_floor"]==8345678551
    assert sha("sources/2685/block31_17_receipts.json")==D13_SHA
    assert stable_d13(receipt("2685-d13"))==stable_d13(read("sources/2685/ROOT_REPLAY.txt"))
    assert f"B3117_RECEIPT {D13_SHA}".encode() in receipt("2685-d13")
    assert f"B3117_PRODUCT 4067910 4067910 1319760274 {PRODUCT_SHA}".encode() in receipt("2685-d13")
    assert b"B3117_CLOSED (17, 31) 48 4067910 722071857395 0" in receipt("2685-d13")
    assert receipt("2685-ledger")==read("sources/2685/LEDGER_REPLAY.txt")
    wave337_open={tuple(q) for q in old["wave-337"]["2661"]["open_pairs"]}
    counts={}
    for l in receipt("2685-d13").decode().splitlines():
        if l.startswith("EXACT_OUTSIDE_STRIDE "):
            _,s,i,_,values=l.split(maxsplit=4)
            counts[int(s),int(i)]=literal_eval(values)[2]
    total=sum(counts[q] for q in wave337_open)
    running=[total]
    pairs=((769,35),(289,31),(769,30),(769,29),(193,30),(17,31))
    assert set(pairs)==wave337_open
    for pr,pair,l in zip((2665,2669,2674,2677,2681,None),pairs,receipt("2685-ledger").decode().splitlines()):
        cut=counts[pair]
        if pr is not None:
            assert str(cut).encode() in read(f"sources/{pr}/PROOF.md")
        total-=cut
        running.append(total)
        assert l==f"{pr} {pair} {total}"
    assert running==new["2685"]["running_ledger"] and total==0
    z=receipt("2692-lean")
    assert lean_proofs(z)==lean_proofs(read("sources/2692/ROOT_REPLAY.txt"))
    checks={l.split()[1]+b": OK" for l in read("sources/2692/SHA256SUMS").splitlines()}
    assert checks=={l for l in z.splitlines() if l.endswith(b": OK")}
    ax=re.findall(rb" depends on axioms: \[([^]]+)\]",z)
    assert len(ax)+z.count(b"does not depend on any axioms")==23
    assert all(set(re.sub(rb"\s+",b"",x).split(b","))<={b"propext",b"Classical.choice",b"Quot.sound"} for x in ax)
    assert new["2692"]["digits"]==[21,169] and new["2692"]["counts"]==[527802,726,1]
    assert new["2692"]["cap_native_n"]==67628200768709


def run_python():
    z=check_output([sys.executable,"-IB","independent.py"],cwd=ROOT)
    assert z==receipt("independent")
    print("Independent arithmetic controls replayed",flush=True)
    args=[sys.executable,"-IB","a303656-stage-L20-ranked/replay_joint_retained_prefix.py",".","full","hex"]
    assert check_output(args,cwd=ROOT)==receipt("2694")
    print("Exact #2694 strict scalers replayed",flush=True)


def run_lean(path):
    env={**os.environ,"LEAN":str(path.resolve())}
    z=check_output(["bash",str(ROOT/"sources/2692/replay.sh")],env=env)
    assert lean_proofs(z)==lean_proofs(receipt("2692-lean"))
    print("Exact #2692 Lean kernel replayed",flush=True)


def run_d13():
    coarse="D13_fixed_U_qp2_low_prime_split.zip"
    periodic="D13_fixed_U_qp2_periodic_mask_product.zip"
    with TemporaryDirectory(prefix="a303656-wave338-d13-") as tmp:
        base=Path(tmp)
        for name in ARCHIVES:
            (base/name).write_bytes(read(f"sources/2685/{name}"))
        for exe,arch,member in (("legacy",coarse,"fast_progression.cpp"),
                                ("periodic",periodic,"periodic_product.cpp"),
                                ("dual",None,"paired_crt_wide_product.cpp")):
            if arch:
                with ZipFile(base/arch) as z:
                    src=z.read(member)
            else:
                src=read(f"sources/2685/{member}")
            run(["c++","-x","c++","-std=c++17","-O3","-","-lgmpxx","-lgmp","-o",str(base/exe)],
                input=src,check=True)
        work=ROOT/"sources/2685"
        args=[sys.executable,"-IB",str(work/"verify_qp2_block31_17.py"),periodic,coarse,
              *(str(base/i) for i in ("legacy","periodic","dual")),"--jobs","5",
              "--expect",str(work/"block31_17_receipts.json"),"--receipt",str(base/"fresh.json")]
        z=check_output(args,cwd=base)
        assert (base/"fresh.json").read_bytes()==read("sources/2685/block31_17_receipts.json")
        assert stable_d13(z)==stable_d13(receipt("2685-d13"))
        assert check_output([sys.executable,"-IB",str(work/"verify_ledger_chain.py")])==receipt("2685-ledger")
        print("Exact #2685 both product paths over 48 original windows replayed",flush=True)


if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("--run",action="store_true")
    p.add_argument("--lean",type=Path)
    p.add_argument("--d13",action="store_true")
    a=p.parse_args()
    n=manifest()
    verify_pins()
    verify_status()
    print("Wave 338 manifest and exact receipts verified",n,flush=True)
    if a.run:
        run_python()
    if a.lean:
        run_lean(a.lean)
    if a.d13:
        run_d13()
