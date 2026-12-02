"""Validate Wave 343 and run the portable or toolchain-backed exact checks."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
import json
import lzma
import os
from pathlib import Path
from subprocess import check_output,run
import sys
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent
OLD="sources/wave-342/"
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={
    "2757":"1f6e8c7e1b17e6c2e4c2aca395774fa748e42a10",
    "2763":"0460d18d1fe42ee99dad85ae5a0d3dd6fc7def33",
    "2762":"98468a39417ce5e425355901d6eed5cbae6e2c76",
}
RELEASE={
    "pr":787,"head":"70ac3b598a5cbec222c9c90367d00ccbf5f326aa",
    "tree_reported_by_root":"e80ee7e2bea427a9b737fe6c2a8fb528c04007a9",
    "subtree_reported_by_root":"e41377311689592d6677d1bacbf0e23d85abc996",
    "checked_blobs":{"README.md":"edf3b361b8317779061d2120d6c1a229f71a833a",
                     "manifest.json":"cd2dd576dfc1ef809d9ff5eebe8e0b2e8bee3dbf"},
}
EDGES=[(2757,2753),(2757,2751),(2757,2691),(2757,2719),(2763,2748),
       (2763,2756),(2762,2759)]
OUTPUTS={
    "detailed_receipt_sha256":"7e206db9ba56be0a39d48b790f527f89d8daab6b6fadd5128551d707e14efdcf",
    "block_ledger_sha256":"4e2aa58362dff81e18f091462888a2b2473c6f0e198dd2e07fce7c6f7fd299a3",
    "window_ledger_sha256":"bb8733f67f1b8c156eaf4434a0f25603fee870b2f4599bf99bdeb4fcab1f3de3",
}
LEAN_COMMIT=b"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b"


def read(p):
    return (ROOT/p).read_bytes()


def data(p):
    return json.loads(read(p))


def sha(b):
    return sha256(b).hexdigest()


def blob(b):
    return sha1(f"blob {len(b)}".encode()+b"\0"+b).hexdigest()


def manifest():
    m=data("manifest.json")
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
            if p.is_file() and p!=ROOT/"manifest.json" and ".git" not in p.parts}
    assert actual==set(m)
    for p,h in m.items():
        assert sha(read(p))==h,p
    for p,h in data(OLD+"manifest.json").items():
        if (ROOT/(OLD+p)).is_file():
            assert sha(read(OLD+p))==h,p
        if p.startswith(("sources/","a303656-stage-L20-ranked/","a303656-codex-audit/")):
            assert sha(read(p))==h,p
    return len(actual)


def pins():
    d=data("index/followup-dependencies-343.json")
    old=data(OLD+"index/followup-dependencies-342.json")
    direct=data("indices/readback.json")
    ante=data("indices/antecedent-readback-343.json")
    assert all(x["base_sha"]==MAIN and x["draft"] for x in direct+ante)
    assert {str(x["number"]):x["head_sha"] for x in direct}==HEADS==d["heads"]
    assert d["upstream_pins"]=={**old["upstream_pins"],**old["heads"],
        **{str(x["number"]):x["head_sha"] for x in ante}}
    assert d["main"]==MAIN and d["preceding_local_seal"]=="495fc6ed334c13067d985131279bd474d21f1b24"
    assert d["release_side"]==data("indices/wave343-release-readback.json")==RELEASE
    for p,h in RELEASE["checked_blobs"].items():
        assert blob(read(OLD+p))==h
    assert d["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert [(a,b) for a,b,_ in d["edges"][:len(EDGES)]]==EDGES
    assert d["edges"][len(EDGES):]==old["edges"] and d["public_definition"]==old["public_definition"]
    all_pins={**d["upstream_pins"],**HEADS}
    groups={"blobs":26,"new-antecedent-pins":6,
            "wave342-pins":17,"wave342-antecedent-pins":16,"prior2464-pins":4,
            "wave341-pins":22,"wave341-antecedent-pins":16,
            "wave340-pins":19,"wave340-antecedent-pins":18,"wave339-pins":18,
            "wave339-antecedent-pins":12,"wave338-pins":35,"wave338-antecedent-pins":34,
            "wave337-pins":36,"wave337-antecedent-pins":37,"wave336-pins":48,
            "wave335-pins":45,"wave334-pins":31,"wave333-pins":23,"wave332-pins":23,
            "wave331-pins":22,"antecedent-pins":43,"phase-antecedent-pins":18}
    for group,n in groups.items():
        rows=data(f"indices/{group}.json")
        assert len(rows)==n,group
        for r in rows:
            b=read(r["file"])
            assert all_pins[str(r["pr"])]==r["ref"]
            assert sha(b)==r["sha256"] and blob(b)==r.get("sha",r.get("blob"))
            if "size" in r:
                assert len(b)==r["size"]
    for pr in HEADS:
        for row in read(f"sources/{pr}/SHA256SUMS").decode().splitlines():
            h,p=row.split()
            assert sha(read(f"sources/{pr}/{p}"))==h
    src="sources/2757/inputs/"
    assert read(src+"D13_fixed_U_mixed_q_order_caps.zip")==read("sources/2711/D13_fixed_U_mixed_q_order_caps.zip")
    assert read(src+"j12_plan_receipt.json")==read("sources/2753/j12_plan_receipt.json")
    assert sha(lzma.decompress(read(src+"qp3_cross_phase_receipt.json.xz")))=="82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034"
    assert sha(read("sources/2759/PROOF.md"))=="cb2a964da476625ab7f0050461f5b547d645dcd027a6f9cbf53407ae3a5a245b"


def scope():
    cert=data("index/certificates.json")
    rows=cert.pop("wave-343")
    assert cert==data(OLD+"index/certificates.json")
    for p in ("best-onsets.md","best-onsets.json"):
        assert read("index/"+p)==read(OLD+"index/"+p)
    c=data("sources/2757/expected_j12.json")
    assert all(c[k]==h for k,h in OUTPUTS.items())
    j=rows["2757"]
    assert j["output_hashes"]==OUTPUTS and j["terminal_addresses"]==c["terminal"]==87012084
    assert c["closed_windows"]==j["window_count"]==74 and j["root_full"] and not j["independent_regeneration"]
    assert c["blocks"]==j["blocks"]==555 and c["packed_words"]==7615299744
    assert cert["wave-341"]["2751"]["remaining_intervals"]-69==j["remaining_intervals"]==759
    assert sha(lzma.decompress(read("receipts/2757-root-full-receipt.json.xz")))==OUTPUTS["detailed_receipt_sha256"]
    assert read("receipts/2757-saved-fold.txt")==b"D13_J12_FOLD 74 74 555 87012084 7615299744 0\n"
    assert b"D13_J12_DRY_WINDOW [1326817, 1] 22 " in read("receipts/2757-inputs.txt")
    t=rows["2763"]
    assert t["main_multipliers"]==["1/24","1/96","1/96"] and not t["aggregate_inference"]
    assert t["uniform_gap_guard"]=="H odd, 3 coprime, H <= (1+Y)^(1/8)"
    l=rows["2762"]
    assert l["axiom_reports"]==36 and l["finite_even_square_sum"]==469 and not l["analytic_theorem_formalized"]
    assert read("receipts/2763.txt")==read("sources/2763/ROOT_REPLAY.txt")
    assert read("receipts/2759-input.txt")==read("sources/2759/ROOT_REPLAY.txt")
    r=read("receipts/2762-lean.txt")
    assert LEAN_COMMIT in r.splitlines()[0]
    assert sum(b"axioms" in line for line in r.splitlines())==36
    assert b"13 even addresses to m=14..26 with squared-count sum 469" in r


def run_python():
    checks=(("independent.py","independent.txt"),
            ("sources/2763/verify.py","2763.txt"),
            ("sources/2759/verify.py","2759-input.txt"))
    for script,out in checks:
        assert check_output([sys.executable,"-IB",script],cwd=ROOT)==read("receipts/"+out)
    print("Exact mod-3, parity, j12 compact receipts and antecedent checks passed",flush=True)


def run_lean(path):
    env=dict(os.environ,LEAN=str(Path(path).resolve()) if os.sep in path else path)
    output=check_output(["sh","sources/2762/replay.sh"],cwd=ROOT,env=env,timeout=120)
    lines=output.splitlines()
    assert LEAN_COMMIT in lines[0]
    assert lines[1:]==read("receipts/2762-lean.txt").splitlines()[1:]
    print("Lean 4.28.0 cold replay and all 36 axiom reports matched",flush=True)


def fold(path):
    src=ROOT/"sources/2757"
    cmd=[sys.executable,"-IB",str(src/"verify_j12_full_fold.py"),
         str(src/"inputs/j12_plan_receipt.json"),str(src/"expected_j12.json"),str(path)]
    assert check_output(cmd,cwd=ROOT)==read("receipts/2757-saved-fold.txt")
    assert check_output([sys.executable,"-IB","independent.py","--j12-fold",str(path)],cwd=ROOT)==read(
        "receipts/2757-independent-fold.txt")
    print("Both complete j12 saved-ledger folds matched all three output hashes",flush=True)


def native(inputs,full):
    src=ROOT/"sources/2757"
    with TemporaryDirectory(prefix="a303656-wave343-j12-") as temp:
        d=Path(temp)
        for out,name in (("legacy","fast_progression"),("packed","packed_binary"),("wheel","wheel_binary")):
            run(["c++","-O3","-std=c++17",str(src/(name+".cpp")),"-lgmpxx","-lgmp","-o",out],cwd=d,check=True)
        cmd=[sys.executable,"-IB","-u",str(src/"verify_qp3_j12_full.py"),
             str(src/"inputs"),"./legacy","./packed","./wheel"]
        if inputs:
            assert check_output([*cmd,"--check-inputs"],cwd=d,timeout=120)==read("receipts/2757-inputs.txt")
            print("j12 three-engine build and bounded input controls matched",flush=True)
        if full:
            output=check_output([*cmd,"replay","--expect",str(src/"expected_j12.json")],cwd=d,timeout=1260)
            assert b"D13_J12_FULL_SHA " in output
            assert all(h.encode() in output for h in OUTPUTS.values())
            fold(d/"replay")


if __name__=="__main__":
    a=ArgumentParser()
    a.add_argument("--run",action="store_true")
    a.add_argument("--lean",metavar="LEAN")
    a.add_argument("--j12-inputs",action="store_true")
    a.add_argument("--j12-full",action="store_true")
    a.add_argument("--j12-fold",type=Path)
    args=a.parse_args()
    n=manifest()
    pins()
    scope()
    print("Wave 343 immutable manifest and three scopes verified",n,flush=True)
    if args.run:
        run_python()
    if args.lean:
        run_lean(args.lean)
    if args.j12_fold:
        fold(args.j12_fold.resolve())
    if args.j12_inputs or args.j12_full:
        native(args.j12_inputs,args.j12_full)
