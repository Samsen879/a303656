"""Verify the portable Wave 340 package and optionally replay the exact checks."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from io import BytesIO
import json
from pathlib import Path
from subprocess import check_output, run
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
OLD = "sources/wave-339/"
MAIN = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS = {
    "2731": "33dc1a6a421b50aa3298c1a5dc0db30b1ccc1549",
    "2732": "add1ab4ca63213c4be5663031ad4aecd1a2631d5",
    "2729": "d9f43a3e98cc2c739b57e07470c77275b783e2c7",
}
RELEASE = {
    "pr": 787,
    "head": "aeca3037ea72059c066ad4f220f6ca4acf5082ff",
    "tree_reported_by_root": "5701babc02389b0f07e7cdfba555eb28ffe77fdf",
    "exact_paths_reported_by_root": 913,
    "checked_readme_blob": "13f20de5aecc003eff01e25d91c569ad3c883cbd",
}
EDGES = [(2731,2691),(2731,2719),(2731,2723),(2731,2711),
         (2732,2717),(2729,2725),(2729,2716),(2729,2646),(2729,2623)]
ARCHIVE = "D13_fixed_U_qp3_six_rule_band_products.zip"
CROSS = "D13_fixed_U_qp3_cross_phase_compression.zip"
CAPS = "D13_fixed_U_mixed_q_order_caps.zip"
RECEIPT = "qp3_j15_receipt.json"
J15_SHA = "e33733037f95633f0af3f04b532d2ad1d9ff7bc9bac681ff2aa5a2c5cf013f62"


def read(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(read(path))


def digest(data):
    return sha256(data).hexdigest()


def blob(data):
    return sha1(f"blob {len(data)}".encode()+b"\0"+data).hexdigest()


def manifest():
    hashes = load("manifest.json")
    files = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
             if p.is_file() and p != ROOT/"manifest.json" and ".git" not in p.parts}
    assert files == set(hashes)
    for path,h in hashes.items():
        assert digest(read(path)) == h,path
    for path,h in load(OLD+"manifest.json").items():
        if (ROOT/(OLD+path)).is_file():
            assert digest(read(OLD+path)) == h,path
        if path.startswith(("sources/","a303656-stage-L20-ranked/","a303656-codex-audit/")):
            assert digest(read(path)) == h,path
    return len(files)


def verify_pins():
    d = load("index/followup-dependencies-340.json")
    old = load(OLD+"index/followup-dependencies-339.json")
    direct = load("indices/readback.json")
    ante = load("indices/antecedent-readback-340.json")
    assert all(x["base_sha"] == MAIN and x["draft"] for x in direct+ante)
    assert {str(x["number"]):x["head_sha"] for x in direct} == HEADS == d["heads"]
    assert d["upstream_pins"] == {**old["upstream_pins"],**old["heads"],
        **{str(x["number"]):x["head_sha"] for x in ante}}
    assert d["main"] == MAIN
    assert d["preceding_local_seal"] == "f5aaea20b96c6c0498b6ba14168de1ae913bc1d1"
    assert d["release_side"] == load("indices/wave340-release-readback.json") == RELEASE
    assert blob(read(OLD+"README.md")) == RELEASE["checked_readme_blob"]
    assert d["priority_prs"] == old["priority_prs"] == [356,367,693,*range(765,775)]
    assert [(a,b) for a,b,_ in d["edges"][:len(EDGES)]] == EDGES
    assert d["edges"][len(EDGES):] == old["edges"]
    pins = {**d["upstream_pins"], **HEADS}
    lists = {"blobs":19,"new-antecedent-pins":18,"wave339-pins":18,"wave339-antecedent-pins":12,
             "wave338-pins":35,"wave338-antecedent-pins":34,"wave337-pins":36,"wave337-antecedent-pins":37,
             "wave336-pins":48,"wave335-pins":45,"wave334-pins":31,"wave333-pins":23,"wave332-pins":23,
             "wave331-pins":22,"antecedent-pins":43,"phase-antecedent-pins":18}
    for name,n in lists.items():
        rows = load(f"indices/{name}.json")
        assert len(rows) == n,name
        for row in rows:
            content = read(row["file"])
            assert pins[str(row["pr"])] == row["ref"]
            assert digest(content) == row["sha256"]
            assert blob(content) == row.get("sha",row.get("blob"))
            if "size" in row:
                assert len(content) == row["size"]
    for pr in HEADS:
        for line in read(f"sources/{pr}/SHA256SUMS").decode().splitlines():
            h,path = line.split()
            assert digest(read(f"sources/{pr}/{path}")) == h
    for f in ("SIGNED_BONFERRONI_CAP.md","SIGNED_BONFERRONI_TRANSFER.md"):
        assert read(f"sources/2729/pinned/{f}") == read(f"sources/2646/{f}")
    public = read("sources/2710/A303656.seq")
    assert d["public_definition"]["blob"] == blob(public) == "8b8f2f09641bdc7c8a770cc7101770742a201e27"
    assert b"where a,b,c,d are nonnegative integers with a <= b." in public
    raw = read("sources/2731/"+ARCHIVE)
    assert digest(raw) == "c90b90cf82cdb75413c82c76a30fd34ce779381dc745257f2174ba7b759cae59"
    with ZipFile(BytesIO(raw)) as z:
        cross = z.read(CROSS)
        assert z.testzip() is None
    assert digest(cross) == "008c0c01e07e9a940d2c252018624489d565711eee608882e6ccb44cfc199741"
    with ZipFile(BytesIO(cross)) as z:
        assert z.read(CAPS) == read("sources/2711/"+CAPS)
        assert digest(z.read("qp3_cross_phase_receipt.json")) == "82e0ef40d83058c0ca1f12aef98e6fb51f0e816da1769b31df046e119fe7d034"
        assert z.testzip() is None
    assert digest(read(OLD+"fixtures-qp3.json")) == "6fed73f34a16fffc2fccdecc06c928ff26667e82d3b97cffe5404fe43bf8e350"


def verify_status():
    previous = load(OLD+"index/certificates.json")
    current = load("index/certificates.json")
    rows = current.pop("wave-340")
    assert previous == current
    assert read("index/best-onsets.json") == read(OLD+"index/best-onsets.json")
    assert read("index/best-onsets.md") == read(OLD+"index/best-onsets.md")
    data = load("receipts/"+RECEIPT)
    assert read("receipts/"+RECEIPT) == read("sources/2731/"+RECEIPT)
    assert digest(read("receipts/"+RECEIPT)) == J15_SHA == rows["2731"]["receipt_sha256"]
    assert f"D13_J15_SHA {J15_SHA}".encode() in read("receipts/2731.txt")
    assert rows["2731"]["stats"] == data["summary"]
    assert rows["2731"]["signed_windows"] == data["native_signs"] == 74
    assert rows["2731"]["newly_closed_intervals"] == 69
    assert rows["2731"]["remaining_intervals"] == previous["wave-339"]["2711"]["remaining_intervals"]-69 == 966
    assert sum(r["after_17_19"]==0 for r in data["verified_windows"]) == 5
    assert all(r["gcd"]=="1" for r in data["verified_windows"])
    assert rows["2732"]["support_coefficient"] == "49/1843200000000"
    assert rows["2732"]["density_limit_proved"] is False
    assert rows["2729"]["integer_denominator"] == "floor(2X)-floor(X)"
    assert rows["2729"]["endpoint_shifts"] == ["X-sigma","2X-sigma"]
    assert rows["2729"]["whole_window_paid"] is False
    assert read("receipts/2732.txt") == read("sources/2732/ROOT_REPLAY.txt")


def run_python():
    py = [sys.executable,"-IB"]
    assert check_output(py+["independent.py"],cwd=ROOT) == read("receipts/independent.txt")
    assert check_output(py+["sources/2732/verify.py"],cwd=ROOT) == read("receipts/2732.txt")
    assert check_output(py+["sources/2729/verify.py"],cwd=ROOT) == b""

    for pr in ("2716","2717","2725"):
        assert check_output(py+[f"sources/{pr}/verify.py"],cwd=ROOT) == read(f"receipts/{pr}-antecedent.txt")
    print("Independent controls, ordinary moment, fresh gates and three antecedent replays passed",flush=True)


def run_d13():
    src = ROOT/"sources/2731"
    with TemporaryDirectory(prefix="a303656-wave340-j15-") as tmp:
        temp = Path(tmp)
        run(["c++","-O3","-std=c++17",str(src/"fast_progression.cpp"),"-lgmpxx","-lgmp","-o","legacy"],cwd=temp,check=True)
        run(["c++","-O3","-std=c++17",str(src/"index_selector.cpp"),"-o","selector"],cwd=temp,check=True)
        cmd = [sys.executable,"-IB","-u",str(src/"verify_qp3_j15_full.py"),str(src/ARCHIVE),
               "./legacy","./selector","--expect",str(src/RECEIPT),"--receipt",RECEIPT]
        transcript = check_output(cmd,cwd=temp,timeout=600)
        assert (temp/RECEIPT).read_bytes() == read("receipts/"+RECEIPT)
        assert f"D13_J15_SHA {J15_SHA}".encode() in transcript
    print("Complete paired #2731 signed D13 phase replayed with exact receipt",flush=True)


if __name__ == "__main__":
    parse = ArgumentParser()
    parse.add_argument("--run", action="store_true")
    parse.add_argument("--d13", action="store_true")
    args = parse.parse_args()
    num_files = manifest()
    verify_pins()
    verify_status()
    print("Wave 340 immutable manifest and scope receipts verified",num_files,flush=True)
    if args.run:
        run_python()
    if args.d13:
        run_d13()
