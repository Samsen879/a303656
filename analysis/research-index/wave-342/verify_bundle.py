"""Validate Wave 342 and replay its exact integer and rational computations."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha1,sha256
import json
from pathlib import Path
from subprocess import check_output
import sys

ROOT=Path(__file__).resolve().parent
OLD="sources/wave-341/"
MAIN="21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS={
 "2754":"713bf7c482d2982e753b7cb78eca9e5875a9a5a8",
 "2756":"e43bb6bc8115d115b83d3fcafde35556eb500bfc",
 "2755":"140ed0722cb0c1ba4562f2060b9c8a47da99db46",
}
RELEASE={
 "pr":787,"head":"94e917af056711dd17e6cb69c19be4462f7b9f2f",
 "tree_reported_by_root":"8d716efa8dab024e4ea14adf7819a6bd08334999",
 "subtree_reported_by_root":"c555bf0da5c5aa6007cbdd0028835e7ca6700208",
 "exact_paths_reported_by_root":1066,
 "checked_blobs":{"README.md":"e49674c9e08cf6b1f94f0ebaf489ee590d9104e3",
                  "manifest.json":"4a01fb0c39ccbb492b3690cf4bdab44bb3478d31"},
}
EDGES=[(2754,2748),(2754,2752),(2754,2743),(2754,2631),(2754,2623),
       (2756,2748),(2756,2752),(2756,2743),(2755,2646),(2755,2464),
       (2755,2729),(2755,2746),(2755,2749),(2746,2729),(2749,2746),(2749,2560)]
FROZEN_THRESHOLDS=[2190875840975745,2217383053640577]
FROZEN_PAYMENTS=[203634608596585385,203581594171255720]
FROZEN_CAPS=[203858810181591795,203805795756262130]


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
    paths={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
           if p.is_file() and p!=ROOT/"manifest.json" and ".git" not in p.parts}
    assert paths==set(m)
    for p,h in m.items():
        assert sha(read(p))==h,p
    for p,h in data(OLD+"manifest.json").items():
        if (ROOT/(OLD+p)).is_file():
            assert sha(read(OLD+p))==h,p
        if p.startswith(("sources/","a303656-stage-L20-ranked/","a303656-codex-audit/")):
            assert sha(read(p))==h,p
    return len(paths)


def pins():
    d=data("index/followup-dependencies-342.json")
    old=data(OLD+"index/followup-dependencies-341.json")
    direct=data("indices/readback.json")
    ante=data("indices/antecedent-readback-342.json")
    assert all(x["base_sha"]==MAIN and x["draft"] for x in direct+ante)
    assert {str(x["number"]):x["head_sha"] for x in direct}==HEADS==d["heads"]
    assert d["upstream_pins"]=={**old["upstream_pins"],**old["heads"],
        **{str(x["number"]):x["head_sha"] for x in ante},
        "2464":"7a17d31d63a3491045ef627e0dc6ffeddf24155a"}
    assert d["main"]==MAIN and d["preceding_local_seal"]=="225f35c5c8426a1ded2d0434469cd8e8f74aa29a"
    assert d["release_side"]==data("indices/wave342-release-readback.json")==RELEASE
    for p,h in RELEASE["checked_blobs"].items():
        assert blob(read(OLD+p))==h
    assert d["priority_prs"]==old["priority_prs"]==[356,367,693,*range(765,775)]
    assert [(a,b) for a,b,_ in d["edges"][:len(EDGES)]]==EDGES
    assert d["edges"][len(EDGES):]==old["edges"]
    assert d["public_definition"]==old["public_definition"]
    all_pins={**d["upstream_pins"],**HEADS}
    groups={"blobs":17,"new-antecedent-pins":16,"prior2464-pins":4,
            "wave341-pins":22,"wave341-antecedent-pins":16,
            "wave340-pins":19,"wave340-antecedent-pins":18,"wave339-pins":18,
            "wave339-antecedent-pins":12,"wave338-pins":35,"wave338-antecedent-pins":34,
            "wave337-pins":36,"wave337-antecedent-pins":37,"wave336-pins":48,
            "wave335-pins":45,"wave334-pins":31,"wave333-pins":23,"wave332-pins":23,
            "wave331-pins":22,"antecedent-pins":43,"phase-antecedent-pins":18}
    for group,n in groups.items():
        rows=data(f"indices/{group}.json")
        assert len(rows)==n,group
        for x in rows:
            b=read(x["file"])
            assert all_pins[str(x["pr"])]==x["ref"]
            assert sha(b)==x["sha256"] and blob(b)==x.get("sha",x.get("blob"))
            if "size" in x:
                assert len(b)==x["size"]
    for pr in ("2754","2756","2755","2746","2749"):
        for row in read(f"sources/{pr}/SHA256SUMS").decode().splitlines():
            h,p=row.split()
            assert sha(read(f"sources/{pr}/{p}"))==h
    frozen={}
    for line in read("sources/2755/SOURCES.txt").decode().splitlines():
        if not line:
            continue
        cols=line.split()
        if cols[0].isdigit():
            assert all_pins[cols[0]]==cols[1]
        if len(cols[0])==64:
            frozen[cols[1]]=cols[0]
    assert frozen==data("indices/2755-frozen-source-map.json")
    assert len(frozen)==11
    for p,h in frozen.items():
        assert sha(read(p))==h,p
    assert read("sources/2754/certify_order_tail.py")==read("sources/2756/certify_moment_upper.py")==read("sources/2752/verify.py")


def scope():
    current=data("index/certificates.json")
    s=current.pop("wave-342")
    assert current==data(OLD+"index/certificates.json")
    for p in ("best-onsets.json","best-onsets.md"):
        assert read("index/"+p)==read(OLD+"index/"+p)
    assert s["2754"]["scalar_factor_ceilings"]==["0.88927","0.891864"]
    assert s["2754"]["small_perturbation_limit_sign"]=="UNKNOWN"
    assert s["2756"]["modulus"]==60 and s["2756"]["support_liminf_strictly_above"]=="0.86370224"
    assert not s["2756"]["twisted_correlation_used"] and not s["2756"]["new_finite_onset"]
    assert s["2756"]["mandatory_second_coefficient"]=="4157/5400"
    assert s["2755"]["exponent_interval"]==[290000000,293000000]
    assert s["2755"]["integer_denominator"]=="floor(2X)-floor(X)"
    assert s["2755"]["required_low_credit_ticks"]==FROZEN_THRESHOLDS
    assert s["2755"]["once_rounded_payments"]==FROZEN_PAYMENTS
    assert s["2755"]["old_cap_numerators"]==FROZEN_CAPS
    assert all(F(t,10**18)>F(17,25000) for t in FROZEN_THRESHOLDS)
    assert read("receipts/2754.txt")==read("sources/2754/ROOT_REPLAY.txt")
    assert read("receipts/2756.txt")==read("sources/2756/ROOT_REPLAY.txt")
    assert read("receipts/2756-moment.txt")==read("sources/2756/MOMENT_REPLAY.txt")
    assert read("receipts/2755.txt").splitlines()==read("sources/2755/REPLAY.txt").splitlines()[2:5]
    x=read("receipts/2755-frozen.txt").decode().splitlines()
    expected=[l for l in read("sources/2755/REPLAY.txt").decode().splitlines() if l.startswith("INTERFACE ")]
    assert [l for l in x if l.startswith("INTERFACE ") ]==expected


def run_checks():
    cases=(("independent.py","independent.txt"),
           ("sources/2754/verify.py","2754.txt"),
           ("sources/2756/verify.py","2756.txt"),
           ("sources/2756/certify_moment_upper.py","2756-moment.txt"),
           ("sources/2755/verify.py","2755.txt"),
           ("sources/2746/verify.py","2746-input.txt"),
           ("sources/2749/verify.py","2749-input.txt"))
    # -E and -s ignore ambient Python paths while keeping the script's directory.
    for script,out in cases:
        assert check_output([sys.executable,"-EsB",script],cwd=ROOT)==read("receipts/"+out),script
    print("Independent Gram, conditioned first moments, and frozen arithmetic replays passed",flush=True)


def run_frozen():
    log=check_output([sys.executable,"-IB","sources/2755/replay_frozen.py","."],cwd=ROOT)
    assert log==read("receipts/2755-frozen.txt")
    print("Both frozen original #2646 scaler interfaces matched exactly",flush=True)


if __name__=="__main__":
    a=ArgumentParser()
    a.add_argument("--run",action="store_true")
    a.add_argument("--frozen",action="store_true")
    opts=a.parse_args()
    n=manifest()
    pins()
    scope()
    print("Wave 342 immutable manifest and three scopes verified",n,flush=True)
    if opts.run:
        run_checks()
    if opts.frozen:
        run_frozen()
