"""Verify Wave 350 fingerprints, exact controls, and optional Lean and raw-archive replays."""
from argparse import ArgumentParser
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from subprocess import check_output
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import os
import sys

HERE = Path(__file__).resolve().parent
PRED = "sources/wave-349"
HEADS = {
    "2793": "01a2cd97b21a79bd130749f2a85a485a39124f7b",
    "2794": "2b91d9271bf66ff45d2103879d942c7dd89df9fe",
    "2795": "9c72d48e7c6ca8dad5760226ac9bbb7668b17cda",
}
ARCHIVE = "e8e05335c245e9725ee9beeae2a1426812e144c6a9b205fae4a5681de1627408"
RESULT = "7d634498b1277b02d23151451b18de0d0fb6b0a2eeacb3afd989d4471a436258"
PYTHON = [sys.executable, "-IB"]


def raw(path):
    return (HERE / path).read_bytes()


def load(path):
    return loads(raw(path))


def digest(value):
    return sha256(value).hexdigest()


def blob(value):
    return sha1(f"blob {len(value)}".encode() + b"\0" + value).hexdigest()


def static():
    manifest = load("manifest.json")
    paths = {p.relative_to(HERE).as_posix() for p in HERE.rglob("*")
             if p.is_file() and p != HERE / "manifest.json"}
    assert set(manifest) == paths
    for path, h in manifest.items():
        assert digest(raw(path)) == h, path
    pins = load("indices/immutable-pins.json")
    assert len(pins) == len({r["file"] for r in pins}) == 30
    for r in pins:
        b = raw(r["file"])
        assert (len(b), digest(b), blob(b)) == (r["size"], r["sha256"], r["blob"])
        assert HEADS[str(r["pr"])] == r["ref"]
        assert r["file"] == f"sources/{r['pr']}/" + r["path"].split("/", 2)[-1]
    for n in HEADS:
        for line in raw(f"sources/{n}/SHA256SUMS").decode().splitlines():
            h, path = line.split()
            assert digest(raw(Path(f"sources/{n}") / path)) == h
    reused = load("indices/reused-2782.json")
    assert len(reused) == 3 and {Path(r["path"]).name for r in reused} == {"EvenNorm.lean", "Witnesses.lean", "Bridge.lean"}
    for r in reused:
        b = raw(r["reused_file"])
        assert (digest(b), blob(b)) == (r["sha256"], r["blob"])
        assert r["ref"] == "658a46cb3dcfbd1e6f7d36dd34559fc79d8c1724"
    inherited = load("indices/inherited-inputs.json")
    assert len(inherited) == 6
    for r in inherited:
        b = raw(r["file"])
        assert (digest(b), blob(b)) == (r["sha256"], r["blob"])

    release = load("indices/release-readback.json")
    assert (release["head"], release["tree"], release["subtree"], release["tree_path_count"]) == (
        "7994e99e0b63e90a5a3e5927b6c834ca8b4ef82e", "daa5ac69c62f36d0a1f7005349f4a036b0654fd5",
        "0e35055fa113a6b5c47d5123bc0582aceb495466", 48)
    old_manifest = load(f"{PRED}/manifest.json")
    assert len(release["covered_paths"]) == 6
    for p, h in release["covered_paths"].items():
        b = raw(f"{PRED}/{p}")
        assert blob(b) == h and (p == "manifest.json" or digest(b) == old_manifest[p])
    assert blob(raw(f"{PRED}/manifest.json")) == "12a0cf62b63a277b08dfb0a5897a867f534e4c33"
    old = load(f"{PRED}/index/followup-dependencies-349.json")
    graph = load("index/followup-dependencies-350.json")
    assert graph["main"] == old["main"] == "21ca85cc4eb2058ea165ceedabeb60425532a54d"
    assert graph["heads"] == HEADS and graph["release_side"] == release
    assert graph["preceding_local_seal"] == "c04ee13edc44572a972aa0b066de9dfdafa10b44"
    assert graph["priority_prs"] == old["priority_prs"] == [356, 367, 693, *range(765, 775)]
    assert graph["public_definition"] == old["public_definition"]
    assert graph["upstream_pins"] == {**old["upstream_pins"], **old["heads"], "2782": reused[0]["ref"]}
    edges = [(2793, 2782), (2793, 2790), (2795, 2785), (2795, 2787), (2795, 2764), (2795, 2757), (2795, 2781)]
    assert [tuple(e[:2]) for e in graph["edges"][:7]] == edges and graph["edges"][7:] == old["edges"]
    for f in ("best-onsets.md", "best-onsets.json"):
        assert raw(f"index/{f}") == raw(f"{PRED}/index/{f}")
    certs = load("index/certificates.json")
    new = certs.pop("wave-350")
    assert certs == load(f"{PRED}/index/certificates.json") and set(new) == set(HEADS)
    log = raw("receipts/2793-lean.txt").decode().splitlines()
    assert sum(" depends on axioms:" in l or l.endswith("does not depend on any axioms") for l in log) == 49
    assert not new["2793"]["analytic_bound"] and not new["2794"]["averaged_third_moment"] and not new["2794"]["pointwise"]
    result_path = "sources/2795/evidence/result.json"
    assert digest(raw(result_path)) == new["2795"]["result_sha256"] == RESULT
    result = load(result_path)
    rows = result["whole_windows"]
    assert len(rows) == result["whole_excluded"] == 52
    assert all(w["status"] == "excluded" and w["gcd"] == "1" and not w["missing"] for w in rows)
    assert sum(w["terminal"] for w in rows) == 99766729
    external = load("indices/native-receipts.json")
    assert external["archive_sha256"] == ARCHIVE and external["result_sha256"] == RESULT
    assert len(external["members"]) == sum(w["clips"] for w in rows) == 558
    assert all(len(bytes.fromhex(h)) == 32 for h in external["members"].values())
    assert not any("whole-" in p or p.endswith(".zip") for p in paths)
    print("Wave 350 manifest, 558 external pins, dependency graph and unchanged onset frontier verified.", flush=True)


def run_controls():
    for source, truth in (("independent.py", "receipts/independent.txt"),
                          ("sources/2794/verify.py", "sources/2794/ROOT_REPLAY.txt")):
        p = HERE / source
        assert check_output([*PYTHON, p.name], cwd=p.parent) == raw(truth)
    print("Published fixed-triple replay and independent finite geometry arithmetic passed.", flush=True)


def run_lean(lean):
    b = check_output(["sh", "replay.sh"], cwd=HERE / "sources/2793", env={**os.environ, "LEAN": str(lean.resolve())})
    first, _, rest = b.partition(b"\n")
    assert b"version 4.28.0," in first and b"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b" in first
    assert rest == raw("receipts/2793-lean.txt").partition(b"\n")[2]
    print("Cold Lean 4.28.0 passed all 49 declarations and native endpoints.", flush=True)


def run_native(archive):
    archive = archive.resolve()
    assert digest(archive.read_bytes()) == ARCHIVE
    assert check_output([*PYTHON, "independent_native.py", str(archive)], cwd=HERE) == raw("receipts/2795-independent.txt")
    with TemporaryDirectory(prefix="a303656-wave-350-") as tmp, ZipFile(archive) as z:
        members = load("indices/native-receipts.json")["members"]
        for n in [*members, *(f"evidence/{p}.json" for p in ("plan", "selection", "result", "stocks")),
                  *(f"evidence/worker-{i}/stocks.json" for i in range(2))]:
            z.extract(n, tmp)
        old = "sources/wave-348/sources"
        audit = check_output([*PYTHON, "sources/2795/audit.py", "--archive", f"{old}/2785",
                              "--evidence", str(Path(tmp) / "evidence"),
                              "--prior", f"{old}/2787/evidence/result.json"], cwd=HERE)
        assert audit == raw("receipts/2795-upstream.txt") == raw("sources/2795/ROOT_REPLAY.txt")
    print("Both #2795 offline folds passed, including the missing-clip control.", flush=True)


if __name__ == "__main__":
    assert __debug__
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--lean", type=Path)
    parser.add_argument("--raw-archive", type=Path)
    args = parser.parse_args()
    static()
    if args.run:
        run_controls()
    if args.lean:
        run_lean(args.lean)
    if args.raw_archive:
        run_native(args.raw_archive)
