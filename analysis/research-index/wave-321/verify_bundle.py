"""Verify pinned Wave 321 evidence. Use --run to repeat independent and native replays."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
MAIN = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
HEADS = {
    "2504": "a6225250e69b7a5da69f1d61fe50d3d0bd745918",
    "2505": "e711f675d99c3e27aa4a1e0dec33c7a332468787",
    "2506": "0ccb828540eb1e85cedc6cf26369148d2f00d094",
}
PRIOR = {
    "1912": "f324e758c198af5167200ffcc394164373fe034c",
    "2339": "541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24",
    "2417": "cdf158435189b039b8f066efa7a45e46e5708ffc",
    "2497": "4dd12dc9239c8381bb9f3cba937588c7b59abaeb",
    "2501": "7e1b72ddaadb5a64f06d3d8aca61e39e89136757",
}


def read(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(read(path))


def digest(path):
    return sha256(read(path)).hexdigest()


def blob(path):
    data = read(path)
    return sha1(f"blob {len(data)}".encode()+b"\0"+data).hexdigest()


def run(job):
    cwd, script, receipt = job
    p = subprocess.run([sys.executable, "-IB", script], cwd=ROOT/cwd,
                       check=True, capture_output=True)
    assert p.stderr == b""
    assert p.stdout == read(f"receipts/{receipt}.txt"), (script,p.stdout)
    return p.stdout


def verify():
    expected = load("manifest.json")
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
              if p.is_file() and p != ROOT/"manifest.json"
              and "__pycache__" not in p.parts and ".git" not in p.parts}
    assert set(expected) == actual, (set(expected)-actual,actual-set(expected))
    for path, recorded in expected.items():
        assert digest(path) == recorded,path

    meta = load("indices/readback.json")
    assert all(r["draft"] and r["base_sha"] == MAIN for r in meta)
    assert {str(r["number"]):r["head_sha"] for r in meta[:3]} == HEADS
    assert meta[3]["number"] == 787
    assert meta[3]["head_sha"] == "fcb70fed4ea9dddd1941cf2446bbec0fb0395384"
    for file, heads, count in (("blobs",HEADS,15),("antecedent-pins",PRIOR,8)):
        pins = load("indices/"+file+".json")
        assert len(pins) == count
        for r in pins:
            assert r["ref"] == heads[str(r["pr"])]
            assert blob(r["file"]) == r["blob"]
            assert digest(r["file"]) == r["sha256"]
    for pr in (2497,2504,2505,2506):
        prefix = f"sources/{pr}/"
        for m in ("SHA256SUMS","ROOT_SHA256SUMS") if pr==2506 else ("SHA256SUMS",):
            for line in read(prefix+m).decode().splitlines():
                d,p = line.split()
                assert digest(prefix+p) == d, (pr,p)
        assert read(f"receipts/{pr}.txt") == read(prefix+"ROOT_REPLAY.txt")

    previous = load("sources/wave-320/manifest.json")
    for p,v in previous.items():
        if (ROOT/"sources/wave-320"/p).is_file():
            assert digest("sources/wave-320/"+p) == v,p
    for f in ("README.md","LATEST.md"):
        h,sep,r = read("sources/wave-320/index/"+f).partition(b"\n\n")
        assert sep and r.startswith(b"**Wave 320.**")
        assert read("index/"+f) == h+sep+read("index/addendum.md").rstrip()+sep+r
    for f in ("best-onsets.md","best-onsets.json", *(
            f"followup-dependencies-{n}.json" for n in range(314,321))):
        assert read("index/"+f) == read("sources/wave-320/index/"+f)
    old = load("sources/wave-320/index/certificates.json")
    cert = load("index/certificates.json")
    wave = cert.pop("wave-321")
    assert cert == old
    dep = load("index/followup-dependencies-321.json")
    assert dep["main"] == MAIN
    assert dep["preceding_local_seal"] == "2edefb457db993e0a1a31eebaf28a2ba30e04868"
    assert dep["verified_heads"] == wave["heads"] == HEADS
    assert dep["upstream_pins"] == PRIOR and dep["observed_index_head"] == meta[3]["head_sha"]
    assert dep["preserved_priorities"] == load("sources/index-787/audit.json")["priority_prs"]
    assert not dep["new_whole_window_cap"]
    r = read("receipts/independent.txt").splitlines()
    assert r[0].endswith(b"(24, 24, 24)")
    assert tuple(map(int,r[2].split()[-2:])) == (
        wave["2505"]["all_covered_offset_classes"],wave["2505"]["fixed_even_odd_offset_classes"])
    assert {x.split()[6].decode():int(x.split()[7]) for x in r[3:5]} == wave["2506"]["e_by_anchor"]
    assert r[5].endswith(b"6 0")
    assert read("receipts/2506.txt").splitlines()[-1].decode().split()[-1] == wave["2506"]["standalone_replay_sha256"]
    assert blob("sources/2506/axes.json") == wave["2506"]["axes_git_blob"]
    assert digest("sources/2506/axes.json") == "9fddd632cc9a9a1f14e8d1bbd89d6569faeaa058a88cbbd88dc23daa20733b88"
    for path in ("README.md","index/README.md","index/LATEST.md","index/best-onsets.md"):
        assert all(n>=32 or n in (9,10) for n in read(path)),path

    if "--run" in sys.argv:
        jobs = [
            ("sources/2497","verify.py","2497"),
            ("sources/2504","verify.py","2504"),
            ("sources/2505","verify.py","2505"),
            ("sources/2506","verify_joint_determinant.py","2506"),
            (".","independent.py","independent"),
            (".","sources/index-787/verify_index.py","official-index"),
        ]
        with ThreadPoolExecutor(max_workers=4) as pool:
            for output in pool.map(run,jobs):
                sys.stdout.buffer.write(output)
    print("Wave 321 seal verified",len(expected),"files")


if __name__ == "__main__":
    verify()

