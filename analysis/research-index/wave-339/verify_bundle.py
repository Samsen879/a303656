"""Validate Wave 339 offline, with optional full arithmetic and native replays."""
from argparse import ArgumentParser
from ast import literal_eval
from base64 import b64decode
from fractions import Fraction
from hashlib import sha1, sha256
import json
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys

ROOT=Path(__file__).resolve().parent
OLD="sources/wave-338/"
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={
    "2704":"9742e40495cdebf8fd8c3569e4ed6daa804570b5",
    "2710":"1f7965b81a53d467d4b0ba72e9b7024e4fd08fed",
    "2711":"e0c65889a11fb6b9607a5a1c7978412f5f9f3c7e",
}
RELEASE={
    "pr":787,"head":"54269aff6614193a7b46634336c7691612dac87b",
    "tree_reported_by_root":"ebf695af6dda57f49c89df0beb5c225dfe9f0c14",
    "exact_paths_reported_by_root":836,"checked_readme_blob":"6bb8be3ae59b45513f79248b3a7f34d49d2f3536",
}
WINDOWS={
    "2704":(534178578502167097,534068352042085318,"MOD8_CONDITIONAL_ROOT_REPLAY.txt"),
    "2698":(561775279270377071,561665052810295292,"JOINT_MASS_ROOT_REPLAY.txt"),
}
D13={
    16:("b943bea8befd2571b6e6203628c7d575d941df331b82dc4c73d71e4cc94d0d98",
        (2125287687,1032634136,297101526,13122),27),
    17:("0c36086d3daa9e5428a39613826b5f957ceff1587548852030e8e46194e8423c",
        (236143076,114737129,33011306,1503),13),
}
CAPS="D13_fixed_U_mixed_q_order_caps.zip"
CAPS_SHA="0bee3ac31bb7f3f34269f966343ac4fc77e6232e593df69c0758ec9084ecc957"


def read(f):
    return (ROOT/f).read_bytes()


def load(f):
    return json.loads(read(f))


def sha(f):
    return sha256(read(f)).hexdigest()


def blob(data):
    return sha1(f"blob {len(data)}".encode()+b"\0"+data).hexdigest()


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
    d=load("index/followup-dependencies-339.json")
    old=load(OLD+"index/followup-dependencies-338.json")
    rows=load("indices/readback.json")
    ant=load("indices/antecedent-readback-339.json")
    assert all(x["base_sha"]==MAIN and x["draft"] for x in rows+ant)
    assert {str(x["number"]):x["head_sha"] for x in rows}==HEADS==d["heads"]
    assert d["upstream_pins"]=={**old["upstream_pins"],**old["heads"],
        **{str(x["number"]):x["head_sha"] for x in ant}}
    assert d["main"]==MAIN and d["preceding_local_seal"]=="2afc1efc5d5ee3d6d1628f0d0f8d55dc40b22751"
    assert d["release_side"]==load("indices/wave339-release-readback.json")==RELEASE
    assert d["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert [(a,b) for a,b,_ in d["edges"][:6]]==[
        (2704,2698),(2704,2690),(2698,2694),(2711,2691),(2711,2700),(2711,2705)]
    assert d["edges"][6:]==old["edges"]
    pins={**d["upstream_pins"],**HEADS}
    for name,n in (("blobs",18),("new-antecedent-pins",12),("wave338-pins",35),
                   ("wave338-antecedent-pins",34),("wave337-pins",36),("wave337-antecedent-pins",37),
                   ("wave336-pins",48),("wave335-pins",45),("wave334-pins",31),("wave333-pins",23),
                   ("wave332-pins",23),("wave331-pins",22),("antecedent-pins",43),
                   ("phase-antecedent-pins",18)):
        ls=load(f"indices/{name}.json")
        assert len(ls)==n,name
        for row in ls:
            content=read(row["file"])
            assert pins[str(row["pr"])]==row["ref"]
            assert sha256(content).hexdigest()==row["sha256"]
            assert blob(content)==row.get("sha",row.get("blob"))
            if "size" in row:
                assert len(content)==row["size"]
    for p in ("2704","2710","2711","2698"):
        for l in read(f"sources/{p}/SHA256SUMS").decode().splitlines():
            h,name=l.split()
            assert sha(f"sources/{p}/{name}")==h
    for p,f in (("2704","replay_mod8_conditional_bulk.py"),("2698","replay_joint_mass_prefix.py")):
        assert read(f"a303656-stage-L20-ranked/{f}")==read(f"sources/{p}/{f}")
    assert sha("sources/2698/replay_joint_mass_prefix.py").encode() in read("sources/2704/replay_mod8_conditional_bulk.py")
    assert sha("sources/2690/replay_rank_prefix_reprice.py").encode() in read("sources/2704/replay_mod8_conditional_bulk.py")
    assert sha("sources/2694/replay_joint_retained_prefix.py").encode() in read("sources/2698/replay_joint_mass_prefix.py")
    o=read("sources/2710/A303656.seq")
    assert d["public_definition"]["blob"]==blob(o)=="8b8f2f09641bdc7c8a770cc7101770742a201e27"
    assert b"where a,b,c,d are nonnegative integers with a <= b." in o
    arch=load("sources/2691/pinned-parent.json")
    assert arch["filename"]==CAPS and arch["sha256"]==sha(f"sources/2711/{CAPS}")==CAPS_SHA
    assert b64decode("".join(arch["base64"]),validate=True)==read(f"sources/2711/{CAPS}")
    with ZipFile(ROOT/"sources/2711"/CAPS) as z:
        assert z.testzip() is None
    assert sha("fixtures-qp3.json")=="6fed73f34a16fffc2fccdecc06c928ff26667e82d3b97cffe5404fe43bf8e350"


def verify_status():
    prior=load(OLD+"index/certificates.json")
    cur=load("index/certificates.json")
    new=cur.pop("wave-339")
    assert cur==prior
    front=load("index/best-onsets.json")
    old=load(OLD+"index/best-onsets.json")
    for pr,(sa,ph,file) in WINDOWS.items():
        row=new[pr]
        assert (row["exponent"],row["safe"],row["physical"])==(79000000,sa,ph)
        assert row["integer_denominator"]=="floor(2X)-floor(X)" and row["endpoints"]==["X-sigma","2X-sigma"]
        text=read(f"sources/{pr}/{file}")
        if pr=="2704":
            assert text==receipt("2704")
        lines=[s for s in text.decode().splitlines() if s.startswith("caps_")]
        assert len(lines)==2
        for l,n in zip(lines,(sa,ph)):
            rhs,val=l.rsplit(" ",1)
            assert int(val)==n
            t,p=map(int,rhs.split()[2:4])
            assert t==row["tail"]==375913635795596043
            assert p+224201585006408+2==n
            assert len(literal_eval(rhs[rhs.index("["):]))==7
    L=str(Fraction(79000000,2**50))
    now=front["targeted"].pop(L)
    was=old["targeted"].pop(L)
    assert was["pr"]==2694 and now["pr"]==2704 and now["frontier"]
    assert [now[k] for k in ("safe","physical")]==list(WINDOWS["2704"][:2])
    assert front==old
    assert new["2704"]["phase_rounding_cross_term"]=="7/230400"
    assert new["2704"]["net_refund"]==94445525034
    assert new["2704"]["mod8_squared_mass_product"]=="1313/5120"
    assert receipt("2710")==read("sources/2710/ROOT_REPLAY.txt")
    assert new["2710"]["constant"]=="log(2)" and new["2710"]["r12"]==[10003628061488344233,4096]
    assert b"all 4096 explicit witnesses" in receipt("2710")
    assert b"Gaussian norm convolution" in receipt("2710")
    prev_desc=read("sources/2705/README.md")
    assert all(t in prev_desc for t in (b"65 previously open",b"69 previously open",b"1173"))
    assert new["2711"]["remaining_intervals"]==1307-65-69-2*69==1035
    for j,(h,values,active) in D13.items():
        name=f"qp3_j{j}_receipt.json"
        assert f"{h}  {name}".encode() in read("sources/2711/RECEIPTS.txt")
        assert sha("receipts/"+name)==h and f"D13_J{j}_RECEIPT {h}".encode() in receipt(f"2711-j{j}")
        d=load("receipts/"+name)
        assert len(d["rows"])==69 and len(d["old_closed"])==99
        assert sum(r[1]==j for r in d["old_closed"])==5
        sums=tuple(sum(r["unions"][q] for r in d["rows"]) for q in ("raw","after_17_19","after_early_panel"))
        assert sums+(sum(r["unique"] for r in d["rows"]),)==values
        assert sum(bool(r["selected"]) for r in d["rows"])==active
        assert all(not r["nonunit"] and not r["exact_divisors"] and not r["valid"] for r in d["rows"])
        assert not d["whole_square_hits"] and not d["boundary_addresses"]


def run_python():
    assert check_output([sys.executable,"-IB","independent.py"],cwd=ROOT)==receipt("independent")
    print("Independent finite arithmetic replayed",flush=True)
    assert check_output([sys.executable,"-IB","sources/2710/verify.py"],cwd=ROOT)==receipt("2710")
    print("Exact #2710 arithmetic controls replayed",flush=True)
    cmd=[sys.executable,"-IB","a303656-stage-L20-ranked/replay_mod8_conditional_bulk.py",".","full","hex"]
    assert check_output(cmd,cwd=ROOT)==receipt("2704")
    print("Exact #2704 strict whole-window scalers replayed",flush=True)


def run_d13():
    src=ROOT/"sources/2711"
    with TemporaryDirectory(prefix="a303656-wave339-qp3-") as tmp:
        work=Path(tmp)
        run(["c++","-O3","-std=c++17",str(src/"fast_progression.cpp"),"-lgmpxx","-lgmp","-o","legacy"],cwd=work,check=True)
        run(["c++","-O3","-std=c++17",str(src/"index_selector.cpp"),"-o","selector"],cwd=work,check=True)
        for j in (16,17):
            name=f"qp3_j{j}_receipt.json"
            args=[sys.executable,"-IB",str(src/f"verify_qp3_j{j}.py"),str(src/CAPS),"./legacy"]
            if j==16:
                args+=["./selector"]
            args+=["--receipt",name]
            transcript=check_output(args,cwd=work)
            assert transcript==receipt(f"2711-j{j}")
            assert (work/name).read_bytes()==read("receipts/"+name)
            print("Exact #2711 full signed phase",j,"replayed",flush=True)


if __name__=="__main__":
    p=ArgumentParser()
    p.add_argument("--run",action="store_true")
    p.add_argument("--d13",action="store_true")
    a=p.parse_args()
    n=manifest()
    verify_pins()
    verify_status()
    print("Wave 339 manifest and exact receipts verified",n,flush=True)
    if a.run:
        run_python()
    if a.d13:
        run_d13()
