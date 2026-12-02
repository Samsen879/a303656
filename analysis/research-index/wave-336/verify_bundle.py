"""Verify Wave 336 source byte pins and optionally replay Python and Lean."""
import argparse
from ast import literal_eval
from fractions import Fraction
from hashlib import sha1, sha256
import json
import os
from pathlib import Path
from subprocess import check_output
import sys

ROOT = Path(__file__).resolve().parent
MAIN = "21ca85cc4eb2058ea165ceedabeb60425532a54d"
PRIOR = "51cf8f6aacfea78d7c7ffe3864582ca11ae63e10"
RELEASE = {
    "pr": 787,
    "head": "002534e0628950da00191f9c786c4fe233985bd3",
    "tree_reported_by_root": "241da14280329df4a77083c563ea06dba35bf285",
    "exact_paths_reported_by_root": 500,
}
HEADS = {
    "2631": "1e84cf071810714dfd7acfd4c1b49e6a8d959d3f",
    "2632": "a62d2ad5409f85180563ae8677077f6be5bfae42",
    "2634": "7d20c9f255b114afa703906c78d8859fb8d34a5f",
    "2637": "67ee32648cffd8ed4fd929fecf1aaf3f8f3c3b81",
    "2640": "d970ab8c9719799a5bf7c2be0d5dda3124a7f843",
}
WINDOWS = {
    "2631": (584240000, 108749336011003550, 108713694269877228),
    "2634": (394000000, 152272181617279058, 152227649736611621),
    "2637": (293000000, 201406632677868988, 201353924148355917),
}
PREFIX = {"2631": "SHORT_PHASE_", "2634": "SIGNED_NEAR_LINEAR_", "2637": "RAW_SQUARE_"}
RUNTIME = {
    "2631": "replay_short_phase.py",
    "2634": "replay_signed_near_linear.py",
    "2637": "replay_raw_square_split.py",
    "2634-control": "control_signed_near_linear.py",
}
TAIL = 375913635795596043
PRIOR_DIR = "sources/wave-335/"
TOOL_SHA = "3e0d0d3d801675359f2d4cf9815bfdb417b20b92fdd9d48b3b14c95bbae28bbf"


def read(path):
    return (ROOT/path).read_bytes()


def load(path):
    return json.loads(read(path))


def sha(path):
    return sha256(read(path)).hexdigest()


def receipt(key):
    return read(f"receipts/{key}.txt")


def proof_lines(x):
    return [s for s in x.splitlines() if not s.endswith(b": OK")]


def manifests():
    data = load("manifest.json")
    files = {f.relative_to(ROOT).as_posix() for f in ROOT.rglob("*")
             if f.is_file() and f != ROOT/"manifest.json" and ".git" not in f.parts}
    assert files == set(data)
    for f,h in data.items():
        assert sha(f) == h, f
    previous = load(PRIOR_DIR+"manifest.json")
    for f,h in previous.items():
        if (ROOT/(PRIOR_DIR+f)).is_file():
            assert sha(PRIOR_DIR+f) == h
        if f.startswith(("sources/", "a303656-stage-L20-ranked/", "a303656-codex-audit/")):
            assert sha(f) == h, f
    return len(files)


def sources():
    d = load("index/followup-dependencies-336.json")
    old = load(PRIOR_DIR+"index/followup-dependencies-335.json")
    meta = load("indices/readback.json")
    assert {str(m["number"]): m["head_sha"] for m in meta} == {**HEADS, "787": RELEASE["head"]}
    assert all(m["base_sha"] == MAIN and m["draft"] for m in meta)
    assert [d[k] for k in ("main","heads","release_side","preceding_local_seal")] == [MAIN, HEADS, RELEASE, PRIOR]
    assert d["priority_prs"] == old["priority_prs"] == [356,367,693,*range(765,775)]
    assert d["edges"][15:] == old["edges"]
    edge_pairs = [(a,b) for a,b,_ in d["edges"][:15]]
    assert edge_pairs == [
        (2637,2631),(2637,2634),(2637,2623),(2637,2545),(2634,2631),(2634,2625),
        (2631,2625),(2631,2623),(2631,2545),(2545,2529),(2632,2619),(2632,2605),
        (2640,2632),(2640,2627),(2640,2605),
    ]
    pins = {**d["upstream_pins"], **HEADS}
    assert d["upstream_pins"] == {
        **old["upstream_pins"], **old["heads"],
        "2545": "b2dde4f8b091781936c7fc656dcfccc08d8316f8",
        "2529": "3954415a46f0db6fdbf4cb9a6152d603aecb6073",
    }
    for group, n in (
        ("blobs",48), ("wave335-pins",45), ("wave334-pins",31),
        ("wave333-pins",23), ("wave332-pins",23), ("wave331-pins",22),
        ("antecedent-pins",43), ("phase-antecedent-pins",18),
    ):
        rows = load(f"indices/{group}.json")
        assert len(rows)==n, group
        for p in rows:
            data = read(p["file"])
            assert pins[str(p["pr"])] == p["ref"]
            if "size" in p:
                assert len(data) == p["size"]
            assert sha256(data).hexdigest() == p["sha256"], p["file"]
            assert sha1(f"blob {len(data)}".encode()+b"\0"+data).hexdigest() == p.get("sha",p.get("blob"))
    for pr, prefix in {**PREFIX,"2632":"","2640":"","2545":"DIRECTED_PHASE_","2529":"ONE_"}.items():
        for line in read(f"sources/{pr}/{prefix}SHA256SUMS").decode().splitlines():
            h,name = line.split()
            assert sha(f"sources/{pr}/{name}") == h
    for key,name in RUNTIME.items():
        assert read(f"a303656-stage-L20-ranked/{name}") == read(f"sources/{key[:4]}/{name}")
    for f, h, dependents in (
        ("sources/2623/replay_extra_band.py", "4b8ccfa0fa72a03f1f329350a1894ebe861f8e328c7bfaba52b28f6f12f54355", ("2631","2637")),
        ("sources/2631/replay_short_phase.py", "b1da33d9e7190a500816af503429da0185188371ddb257b51c3f0f819ba59f9f", ("2634",)),
    ):
        assert sha(f) == h
        for k in dependents:
            assert h.encode() in read(f"sources/{k}/{RUNTIME[k]}")
    common = ["MovingOffset","LocalObstruction","H91"]
    for left,right,modules in (
        ("2632","2619",common),
        ("2640","2632",common+["NormComposition","TwoSquareDescent","H91TwoSquares"]),
        ("2640","2627",["ClockLift","ClockPower"]),
    ):
        for m in modules:
            assert read(f"sources/{left}/{m}.lean") == read(f"sources/{right}/{m}.lean")


def ledgers():
    old = load(PRIOR_DIR+"index/certificates.json")
    full = load("index/certificates.json")
    new = full.pop("wave-336")
    assert full == old
    frontier = load("index/best-onsets.json")
    prev = load(PRIOR_DIR+"index/best-onsets.json")
    for pr,(ex,*caps) in WINDOWS.items():
        row = new[pr]
        assert [row[k] for k in ("exponent","tail","safe","physical")] == [ex,TAIL,*caps]
        assert row["endpoints"] == ["X-sigma","2X-sigma"]
        assert row["integer_denominator"] == "floor(2X)-floor(X)"
        assert row["probability_scale"] == 10**18 and row["tail_scale"] == 10**24
        z = frontier["targeted"].pop(str(Fraction(ex,2**50)))
        assert [z[k] for k in ("pr","safe","physical","frontier")] == [int(pr),*caps,True]
        rx = receipt(pr)
        assert rx == read(f"sources/{pr}/{PREFIX[pr]}ROOT_REPLAY.txt"), pr
        for line,cap,payment in zip(rx.decode().splitlines()[-2:],caps,row["payments"]):
            _,_,tail,paid,_ = line.split(" ",4)
            fields,final = line.rsplit(" ",1)
            assert int(tail) == TAIL and int(paid) == payment
            assert int(final) == cap == payment+224201585006408+2
            assert len(literal_eval(fields[fields.index("["):])) == 7
    assert frontier == prev
    assert new["2637"]["raw_exponents"]==[-9474154,-535913,-18974156,-535942]
    assert new["2637"]["signed_exponents"]==[-368,-146499972,-439695,-880347]
    assert new["2637"]["ap_reserve"]==105265
    assert receipt("2634-control")==read("sources/2634/SIGNED_NEAR_LINEAR_CONTROLS.txt")
    for k, count in (("2632",9),("2640",13)):
        rx = receipt(k+"-lean")
        proof = proof_lines(rx)
        if k == "2632":
            proof += proof_lines(receipt("2632-cli"))
        assert proof == proof_lines(read(f"sources/{k}/ROOT_REPLAY.txt"))
        checks = {line.split()[1].encode()+b": OK" for line in read(f"sources/{k}/SHA256SUMS").decode().splitlines()}
        assert checks == {line for line in rx.splitlines() if line.endswith(b": OK")}
        axioms = [s for s in proof if b"depends on axioms" in s]
        assert len(axioms) == count and all(s.endswith(b"[propext, Classical.choice, Quot.sound]") for s in axioms)


def run_python():
    assert check_output([sys.executable,"-IB","independent.py"],cwd=ROOT) == receipt("independent")
    print("Exact independent controls replayed", flush=True)
    for pr,name in RUNTIME.items():
        args = [sys.executable,"-IB",f"a303656-stage-L20-ranked/{name}"]
        if pr in WINDOWS:
            args += [".","full","hex"]
        assert check_output(args,cwd=ROOT) == receipt(pr), pr
        print("Exact Python replay", pr, flush=True)


def run_lean(binary):
    env = {**os.environ,"LEAN": str(binary.resolve())}
    if sha256(binary.read_bytes()).hexdigest() != TOOL_SHA:
        print("Using a different Lean binary; checking version and proof transcript",flush=True)
    for pr in ("2632","2640"):
        command = ["bash",str(ROOT/f"sources/{pr}/replay.sh")]
        out = check_output(command,env=env)
        assert proof_lines(out)==proof_lines(receipt(pr+"-lean"))
        if pr == "2632":
            cli = check_output(command+["check","h91","7969","504","two-squares","1765775","1828454"],env=env)
            assert cli==receipt("2632-cli")
        print("Exact Lean kernel replay", pr, flush=True)


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("--run",action="store_true")
    args.add_argument("--lean",type=Path)
    parsed = args.parse_args()
    count = manifests()
    sources()
    ledgers()
    print("Wave 336 manifest and exact receipts verified", count, flush=True)
    if parsed.run:
        run_python()
    if parsed.lean:
        run_lean(parsed.lean)
