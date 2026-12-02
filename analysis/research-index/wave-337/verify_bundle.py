"""Verify Wave 337 evidence and optionally run its three frozen replays."""
from argparse import ArgumentParser
from ast import literal_eval
from base64 import b64decode
from fractions import Fraction
from hashlib import sha1, sha256
from pathlib import Path
from subprocess import check_output, run, STDOUT
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import os
import re
import sys

ROOT = Path(__file__).resolve().parent
OLD = "sources/wave-336/"
MAIN = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS = {
    "2658": "9010a66cb5956d2286cd872dc76d79b64fa88b98",
    "2656": "950f431734c420dc5680647f21675e8593e74a05",
    "2661": "18b5f97427a4cb0548f3a7394600efd14fd3c070",
}
WINDOWS = {
    "2658": (158000000,390237074019459976,390162281443674266),
    "2653": (207800000,287432894434745035,287368832835741250),
    "2646": (290000000,203858810181591795,203805795756262130),
}
D13 = {
    32: (15,3278208909,12278905244,1125170414385,
         "0fa80df21f445821f0fa83e19cfc5db9bc1e8fc72a62572cb21cdc3f34442963"),
    33: (16,2933134275,5311113767,1137449319629,
         "d45695bcc90499d1326495b315490335e93ae125bdc8cdbf187c11e8866fe218"),
}
OPEN = {(17,31),(193,30),(289,31),(769,29),(769,30),(769,35)}
RELEASE = {
    "pr": 787,
    "head": "0b75a7b75db4bb3affa2078c46dd8b21589e4452",
    "tree_reported_by_root": "eb41e982378b3d09669dcc368bac7c8e8a346291",
    "exact_paths_reported_by_root": 608,
    "checked_readme_blob": "8d32b215880937ceae81abf121ddbd4d240100cb",
}
ARCHIVES = {
    "D13_fixed_U_qp2_low_prime_split.zip": "28b1531ace15a163ca8397391399d2b0db9757a4156af555df8cd1aa7cbd8bac",
    "D13_fixed_U_qp2_periodic_mask_product.zip": "eaa5c23e112b79eba5f5fd30c860d4efe21d62bb55980b7f435cb5603a84c1c6",
    "D13_fixed_U_qp2_stride_saturation.zip": "0b6147be7a918606ff1a67396cb55fc1ac285f8abe243a54bccd77ec60836461",
}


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
    assert set(m)==files
    for f,h in m.items():
        assert sha(f)==h,f
    for f,h in load(OLD+"manifest.json").items():
        if (ROOT/(OLD+f)).is_file():
            assert sha(OLD+f)==h,f
        if f.startswith(("sources/","a303656-stage-L20-ranked/","a303656-codex-audit/")):
            assert sha(f)==h,f
    return len(files)


def verify_pins():
    d=load("index/followup-dependencies-337.json")
    old=load(OLD+"index/followup-dependencies-336.json")
    rows=load("indices/readback.json")
    assert {str(x["number"]):x["head_sha"] for x in rows if str(x["number"]) in HEADS}==HEADS
    assert all(x["base_sha"]==MAIN and x["draft"] for x in rows)
    assert d["upstream_pins"]=={**old["upstream_pins"],**old["heads"],
        **{str(x["number"]):x["head_sha"] for x in rows if str(x["number"]) not in HEADS}}
    assert d["main"]==MAIN and d["heads"]==HEADS
    assert d["preceding_local_seal"]=="0f921b2b3c8d7a6e9b10bc50cee36d5d5d8cc93c"
    assert d["release_side"]==load("indices/wave337-release-readback.json")==RELEASE
    assert d["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert d["edges"][13:]==old["edges"]
    assert [(a,b) for a,b,_ in d["edges"][:13]]==[
        (2658,2653),(2658,2646),(2653,2637),(2653,2646),(2646,2637),(2646,2623),
        (2656,2616),(2656,2645),(2656,2640),(2661,2657),(2661,2651),(2661,2647),(2661,2642)]
    all_pins={**d["upstream_pins"],**HEADS}
    for group,n in (("blobs",36),("new-antecedent-pins",37),("wave336-pins",48),
                    ("wave335-pins",45),("wave334-pins",31),("wave333-pins",23),
                    ("wave332-pins",23),("wave331-pins",22),("antecedent-pins",43),
                    ("phase-antecedent-pins",18)):
        pins=load(f"indices/{group}.json")
        assert len(pins)==n,group
        for r in pins:
            raw=read(r["file"])
            assert all_pins[str(r["pr"])]==r["ref"]
            if "size" in r:
                assert len(raw)==r["size"]
            assert sha256(raw).hexdigest()==r["sha256"]
            assert sha1(f"blob {len(raw)}".encode()+b"\0"+raw).hexdigest()==r.get("sha",r.get("blob"))
    prefixes={"2658":"","2656":"","2661":"","2646":"SIGNED_BONFERRONI_",
              "2653":"DYADIC_DENOMINATOR_","2616":"","2645":""}
    for p,prefix in prefixes.items():
        for line in read(f"sources/{p}/{prefix}SHA256SUMS").decode().splitlines():
            h,name=line.split()
            assert sha(f"sources/{p}/{name}")==h
    for f in ("ClockLift","ClockPower","ClockTower","H91","Inert","LocalObstruction",
              "MovingOffset","OddValuation","QuadraticClockLift"):
        assert read(f"sources/2656/{f}.lean")==read(f"sources/2645/{f}.lean")
    for p,name in ((2646,"replay_signed_bonferroni.py"),(2658,"replay_denominator_pairs.py")):
        assert read(f"a303656-stage-L20-ranked/{name}")==read(f"sources/{p}/{name}")
    hash2646="a6e9f1087eae97fea97db73e15ae2d0d317b23a539aa564f80d2bf7b14c021ab"
    assert sha("sources/2646/replay_signed_bonferroni.py")==hash2646
    assert hash2646.encode() in read("sources/2658/replay_denominator_pairs.py")
    assert sha("sources/2623/replay_extra_band.py").encode() in read("sources/2646/replay_signed_bonferroni.py")


def archive_check():
    rows=load("sources/2661/pinned-parents.json")
    assert {r["filename"]:r["sha256"] for r in rows}==ARCHIVES and len(rows)==3
    output=[]
    for r in rows:
        name=r["filename"]
        path=ROOT/"sources/2661"/name
        raw=b64decode("".join(r["base64"]),validate=True)
        assert raw==path.read_bytes() and sha256(raw).hexdigest()==ARCHIVES[name]
        with ZipFile(path) as z:
            assert z.testzip() is None
        output.append(f"{ARCHIVES[name]} {name} {len(raw)}")
    assert ("\n".join(output)+"\n").encode()==receipt("2661-parents")


def d13_stable(raw):
    for line in raw.splitlines():
        token=line.split(maxsplit=1)[0] if line.strip() else b""
        wildcard=token.split(b"_",1)
        if len(wildcard)==2 and wildcard[0] in (b"B32769",b"B33769"):
            kind=wildcard[1]
            drop={b"BATCH":3,b"PRODUCT":3,b"OLD_AGREEMENT":3,b"SEED_TRANSFER":6}.get(kind)
            if drop:
                fields=line.rsplit(maxsplit=drop)
                assert all(re.fullmatch(rb"[0-9]+(?:\.[0-9]+)?",x) for x in fields[1:])
                line=fields[0]
        yield line


def lean_proofs(raw):
    return [s for s in raw.splitlines() if not s.endswith(b": OK")]


def verify_status():
    old=load(OLD+"index/certificates.json")
    full=load("index/certificates.json")
    new=full.pop("wave-337")
    assert full==old
    frontier=load("index/best-onsets.json")
    previous=load(OLD+"index/best-onsets.json")
    for pr,(ell,*caps) in WINDOWS.items():
        row=new[pr]
        assert [row[k] for k in ("exponent","safe","physical")]==[ell,*caps]
        assert row["integer_denominator"]=="floor(2X)-floor(X)" and row["endpoints"]==["X-sigma","2X-sigma"]
        v=frontier["targeted"].pop(str(Fraction(ell,2**50)))
        assert [v[k] for k in ("pr","safe","physical","frontier")]==[int(pr),*caps,True]
        assert v["status"]==row["status"]==("wave-337 full replay" if pr=="2658" else "pinned antecedent receipt")
        txt=read({"2658":"sources/2658/DENOMINATOR_PAIRS_ROOT_REPLAY.txt","2653":"sources/2653/DYADIC_DENOMINATOR_ROOT_REPLAY.txt",
                  "2646":"sources/2646/SIGNED_BONFERRONI_STRICT_ROOT.txt"}[pr])
        if pr=="2658":
            assert txt==receipt("2658")
        cap_lines=[s for s in txt.decode().splitlines() if s.startswith("caps_")]
        for line,cap in zip(cap_lines[-2:],caps,strict=True):
            prefix,num=line.rsplit(" ",1)
            assert int(num)==cap
            tail,payment=map(int,prefix.split()[2:4])
            assert tail==row["tail"]==375913635795596043
            assert payment+224201585006408+2==cap
            assert len(literal_eval(prefix[prefix.index("["):]))==7
    assert frontier==previous
    raw=receipt("2656-lean")
    assert lean_proofs(raw)==lean_proofs(read("sources/2656/ROOT_REPLAY.txt"))
    checks={line.split()[1]+b": OK" for line in read("sources/2656/SHA256SUMS").splitlines()}
    assert checks=={s for s in raw.splitlines() if s.endswith(b": OK")}
    ax=[s for s in raw.splitlines() if b" depends on axioms: " in s]
    assert len(ax)==10 and all(set(s.decode().split("[")[-1][:-1].split(", "))<=
        {"propext","Classical.choice","Quot.sound"} for s in ax)
    assert new["2656"]["coarse_valuations"]==[2,2]
    result=new["2661"]
    assert {tuple(k) for k in result["open_pairs"]}==OPEN
    for block,(windows,tested,cut,rest,h) in D13.items():
        r=receipt(f"2661-{block}")
        assert list(d13_stable(r))==list(d13_stable(read(f"sources/2661/ROOT-REPLAY-{block}.txt")))
        assert f"B{block}769_OLD_AGREEMENT {windows} ".encode() in r
        assert f"B{block}769_PRODUCT {tested} {h} ".encode() in r
        assert f"B{block}769_CLOSED ((769, {block}),) {tested} {cut} {rest}".encode() in r
        if block==32:
            kept={}
            for line in r.decode().splitlines():
                if line.startswith("EXACT_OUTSIDE_STRIDE "):
                    _,s,j,_,data=line.split(maxsplit=4)
                    kept[int(s),int(j)]=literal_eval(data)[2]
            assert sum(kept[k] for k in OPEN)==rest
    assert sha("fixtures-d13.json")=="9dc5eead553484ebd0dcb6c42c3db6408a81c3441c25353f0add30d620484c8c"


def run_python():
    assert check_output([sys.executable,"-IB","independent.py"],cwd=ROOT)==receipt("independent")
    print("Separate exact arithmetic replayed",flush=True)
    args=[sys.executable,"-IB","a303656-stage-L20-ranked/replay_denominator_pairs.py",".","full","hex"]
    assert check_output(args,cwd=ROOT)==receipt("2658")
    print("Exact #2658 whole-window scalers replayed",flush=True)


def run_lean(path):
    env={**os.environ,"LEAN":str(path.resolve())}
    out=check_output(["bash",str(ROOT/"sources/2656/replay.sh")],env=env)
    assert lean_proofs(out)==lean_proofs(receipt("2656-lean"))
    print("Exact #2656 Lean kernel replayed",flush=True)


def run_d13():
    split="D13_fixed_U_qp2_low_prime_split.zip"
    periodic="D13_fixed_U_qp2_periodic_mask_product.zip"
    with TemporaryDirectory(prefix="a303656-wave337-d13-") as tmp:
        base=Path(tmp)
        for name in ARCHIVES:
            (base/name).write_bytes(read(f"sources/2661/{name}"))
        for exe,archive,member in (("legacy",split,"fast_progression.cpp"),
                                   ("periodic",periodic,"periodic_product.cpp"),
                                   ("shared",None,"shared_shift_product.cpp"),
                                   ("seed",None,"transport_seed_worker.cpp")):
            if archive:
                with ZipFile(base/archive) as z:
                    src=z.read(member)
            else:
                src=read(f"sources/2661/{member}")
            run(["c++","-x","c++","-std=c++17","-O3","-","-lgmpxx","-lgmp","-o",str(base/exe)],
                input=src,check=True)
        for n,w in ((33,16),(32,15)):
            args=[sys.executable,"-IB",str(ROOT/f"sources/2661/verify_qp2_block{n}_769.py"),
                  periodic,split,*(str(base/x) for x in ("legacy","periodic","shared")),
                  "--compare",f"--seed-worker={base/'seed'}"]
            r=check_output(args,cwd=base,stderr=STDOUT)
            assert list(d13_stable(r))==list(d13_stable(receipt(f"2661-{n}")))
            print("Exact #2661 block",n,"complete legacy comparisons",w,flush=True)


if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("--run",action="store_true")
    p.add_argument("--lean",type=Path)
    p.add_argument("--d13",action="store_true")
    a=p.parse_args()
    count=manifest()
    verify_pins()
    archive_check()
    verify_status()
    print("Wave 337 manifest and exact receipts verified",count,flush=True)
    if a.run:
        run_python()
    if a.lean:
        run_lean(a.lean)
    if a.d13:
        run_d13()
