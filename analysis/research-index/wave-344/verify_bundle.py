"""Validate Wave 344 sources and optionally regenerate all four native windows."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
import json
from pathlib import Path
from subprocess import check_output,run
import sys
from tempfile import TemporaryDirectory

ROOT=Path(__file__).resolve().parent
OLD="sources/wave-343/"
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={
    "2765":"9b18e294fa932f42e32f5589b74e75bf52d26995",
    "2766":"2a4026858f64a70815dd7cc30d2b08644bd3c13c",
    "2767":"7fd8b698f2bde28bc2878f742ce936a6373f1f6f",
}
RELEASE={
    "pr":787,"head":"6b0c3c99ef9efcfd2b31a11aa9630350a4c43806",
    "tree_reported_by_root":"c11e65f4d39afd9161eb7478a774d778da276a61",
    "subtree_reported_by_root":"819a3aa351bcaafd4d62b8806573b261dce60802",
    "exact_paths_reported_by_root":1225,
    "checked_blobs":{"README.md":"497fb5414f7fc541792711571218dbe23e52ce8d",
                     "manifest.json":"12169e1cff770ac4e457f19ff69815e9d3b383f5"},
}
EDGES=[(2765,2763),(2765,2748),(2766,2764),(2766,2757),(2767,2761),(2767,2646),
       (2767,2465),(2767,2529),(2767,2591),(2767,2597),(2767,2606),(2767,2614),(2767,2623)]
MERGED_SHA="c99d4247c43151a766bbbb475e97054fd49cd6026b005763425907d077372e45"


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
    d=data("index/followup-dependencies-344.json")
    old=data(OLD+"index/followup-dependencies-343.json")
    direct=data("indices/readback.json")
    ante=data("indices/antecedent-readback-344.json")
    assert all(x["base_sha"]==MAIN and x["draft"] for x in direct+ante)
    assert {str(x["number"]):x["head_sha"] for x in direct}==HEADS==d["heads"]
    assert d["upstream_pins"]=={**old["upstream_pins"],**old["heads"],
        **{str(x["number"]):x["head_sha"] for x in ante},
        "2465":"8c3ce0f59043957f4b956d0f3e1528f125435434"}
    assert d["main"]==MAIN and d["preceding_local_seal"]=="8a80f8cdc17203cbe88c676b402964d2910df091"
    assert d["release_side"]==data("indices/wave344-release-readback.json")==RELEASE
    assert all(blob(read(OLD+p))==h for p,h in RELEASE["checked_blobs"].items())
    assert d["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert [(a,b) for a,b,_ in d["edges"][:len(EDGES)]]==EDGES and d["edges"][len(EDGES):]==old["edges"]
    assert d["public_definition"]==old["public_definition"]
    all_pins={**d["upstream_pins"],**HEADS}
    groups={"blobs":29,"new-antecedent-pins":11,"degree-one-input-pins":12,
            "wave343-pins":26,"wave343-antecedent-pins":6,
            "wave342-pins":17,"wave342-antecedent-pins":16,"prior2464-pins":4,
            "wave341-pins":22,"wave341-antecedent-pins":16,"wave340-pins":19,
            "wave340-antecedent-pins":18,"wave339-pins":18,"wave339-antecedent-pins":12,
            "wave338-pins":35,"wave338-antecedent-pins":34,"wave337-pins":36,
            "wave337-antecedent-pins":37,"wave336-pins":48,"wave335-pins":45,
            "wave334-pins":31,"wave333-pins":23,"wave332-pins":23,"wave331-pins":22,
            "antecedent-pins":43,"phase-antecedent-pins":18}
    for group,n in groups.items():
        rows=data(f"indices/{group}.json")
        assert len(rows)==n,group
        for r in rows:
            b=read(r["file"])
            assert all_pins[str(r["pr"])]==r["ref"]
            assert sha(b)==r["sha256"] and blob(b)==r.get("sha",r.get("blob"))
            if "size" in r:
                assert len(b)==r["size"]
    for pr in (*HEADS,"2764"):
        for row in read(f"sources/{pr}/SHA256SUMS").decode().splitlines():
            h,p=row.split()
            assert sha(read(f"sources/{pr}/{p}"))==h
    lock=data("sources/2767/SOURCES.json")
    public={r["file"]:r for r in data("indices/degree-one-input-pins.json")}
    local=data("indices/degree-one-local-input.json")
    assert len(local)==1 and len(lock["files"])==13 and lock["frozen_main"]==MAIN
    for item in lock["files"]:
        p="sources/2767/"+item["file"]
        assert sha(read(p))==item["sha256"]
        if item["head"] is None:
            assert local==[{"file":p,"path":item["path"],"sha256":item["sha256"]}]
        else:
            r=public[p]
            assert (r["pr"],r["ref"],r["path"],r["sha256"])==(item["pr"],item["head"],item["path"],item["sha256"])


def scope():
    cur=data("index/certificates.json")
    rows=cur.pop("wave-344")
    assert cur==data(OLD+"index/certificates.json")
    for p in ("best-onsets.json","best-onsets.md"):
        assert read("index/"+p)==read(OLD+"index/"+p)
    t=rows["2765"]
    assert t["error_exponent"]=="15/16+epsilon" and t["saving_range"]=="H <= (1+Y)^(16/15-delta), 0 < delta < 1/15"
    assert t["divisor_main_multipliers"]==["1/24","1/96","1/96"] and not t["aggregate_inference"]
    j=rows["2766"]
    m=data("sources/2766/merged.json")
    p=data("sources/2766/partial.json")
    assert j["scope"]=="four signed original low-s j11 windows"
    assert m["unique_clips"]==j["clips"]==18 and p["unique_clips"]==1
    assert all(w["whole_gcd"] is None and not w["complete"] for w in p["windows"])
    assert [w["key"] for w in m["windows"]]==j["window_keys"]==[[1649,1],[3281,17],[6529,1],[13073,17]]
    assert all(w["whole_gcd"]=="1" and w["status"]=="excluded" for w in m["windows"])
    assert sum(w["terminal"] for w in m["windows"])==j["terminal_addresses"]==2974064
    assert j["remaining_nonempty_j11"]==63 and sha(read("sources/2766/merged.json"))==j["merge_sha256"]==MERGED_SHA
    assert b"J11_BATCH_RESUME_SKIP (1649, 1) 0" in read("receipts/2766-native-full.txt")
    c=rows["2767"]
    assert c["upper_ticks"]==15559390726488 and c["allowance_ticks"]==6911483782151
    assert c["upper_ticks"]-c["allowance_ticks"]==c["gap_ticks"]==8647906944337
    assert c["fresh_prime"]==81944351 and c["denominator"]==4*c["fresh_prime"] and not c["new_cap"]
    for pr,r in (("2765","ROOT_REPLAY.txt"),("2767","REPLAY.txt")):
        assert read(f"receipts/{pr}.txt")==read(f"sources/{pr}/{r}")


def run_arithmetic():
    for script,out in (("sources/2765/verify.py","2765.txt"),("sources/2767/verify.py","2767.txt"),
                       ("independent.py","independent.txt")):
        assert check_output([sys.executable,"-IB",script],cwd=ROOT)==read("receipts/"+out)
    print("Independent determinant slice, degree-one arithmetic and all j11 merger controls passed",flush=True)


def run_native():
    src,budget,native=(ROOT/"sources"/n for n in ("2766","2764","2757"))
    with TemporaryDirectory(prefix="a303656-wave344-j11-") as tmp:
        temp=Path(tmp)
        for binary,source in (("legacy",native/"fast_progression.cpp"),("packed",native/"packed_binary.cpp"),
                              ("wheel",budget/"quotient_wheel.cpp")):
            run(["c++","-O3","-std=c++17",str(source),"-lgmpxx","-lgmp","-o",binary],cwd=temp,check=True)
        base=[sys.executable,"-IB",str(src/"j11_batch.py"),"--budget",str(budget)]
        ctrl=["--native",str(native),"--legacy","./legacy"]
        plan=[*base,"plan","plan.json",*ctrl]
        for key in ("1649:1","3281:17","6529:1","13073:17"):
            plan+=["--window",key]
        assert check_output(plan,cwd=temp,timeout=120)==read("receipts/2766-plan.txt")
        assert (temp/"plan.json").read_bytes()==(src/"plan.json").read_bytes()
        worker=[*base,"run","plan.json","spool",*ctrl,"--packed","./packed","--wheel","./wheel","--seconds","220"]
        merge=[*base,"merge","plan.json","spool","--out"]
        check_output([*worker,"--shard","1649:1:0:1"],cwd=temp,timeout=240)
        assert check_output([*merge,"partial.json"],cwd=temp)==read("receipts/2766-merge-partial.txt")
        assert (temp/"partial.json").read_bytes()==(src/"partial.json").read_bytes()
        out=check_output(worker,cwd=temp,timeout=240)
        assert b"J11_BATCH_RESUME_SKIP (1649, 1) 0" in out
        assert check_output([*merge,"merged.json"],cwd=temp)==read("receipts/2766-merge-full.txt")
        assert (temp/"merged.json").read_bytes()==(src/"merged.json").read_bytes()
        actual={p.name:p.read_bytes() for p in (temp/"spool").glob("*.clip.json")}
        assert actual=={p.name:p.read_bytes() for p in (ROOT/"receipts/j11-clips").glob("*.clip.json")}
    print("All four j11 windows and 18 clips regenerated byte for byte after resume",flush=True)


if __name__=="__main__":
    a=ArgumentParser()
    a.add_argument("--run",action="store_true")
    a.add_argument("--j11-native",action="store_true")
    args=a.parse_args()
    n=manifest()
    pins()
    scope()
    print("Wave 344 immutable manifest and three scopes verified",n,flush=True)
    if args.run:
        run_arithmetic()
    if args.j11_native:
        run_native()
