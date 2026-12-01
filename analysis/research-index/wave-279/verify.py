"""Verify the sealed Wave 279 sources, archive excerpts, and offline replays."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
from io import BytesIO
import json
from pathlib import Path
from subprocess import run
from sys import executable
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
JOBS=(
    "sources/2342/verify/root_s66_tail_certificate.py",
    "sources/2342/verify/root_s66_window_replay.py",
    "sources/2342/verify/root_tail_certificate.py",
    "sources/2342/verify/independent_s67_gate.py",
    "archive-excerpts/P1/verify/independent_s66_gate.py",
    "archive-excerpts/P1/verify/verify_s66_quantile_tail.py",
)


def digest(data):
    return sha256(data).hexdigest()


def entries(data):
    return {path.lstrip("*").removeprefix("./"):h for h,path in
           (line.split(maxsplit=1) for line in data.decode().splitlines() if line.strip())}


def check_seal():
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}
    manifest=json.loads((ROOT/"manifest.json").read_bytes())
    assert files==set(manifest)|{"manifest.json"}
    for path,h in manifest.items():
        assert digest((ROOT/path).read_bytes())==h,path
    pins=json.loads((ROOT/"source-map.json").read_bytes())
    assert len(pins)==11 and set(pins)=={p for p in files if p.startswith("sources/")}
    for path,row in pins.items():
        data=(ROOT/path).read_bytes()
        assert row["head"]=="44805280456228a4caa32824da7bd8452514b7ab"
        assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["git_blob"],path
        assert digest(data)==row["sha256"],path
    arc=json.loads((ROOT/"archive-pins.json").read_bytes())
    assert arc["sha256"]=="d7e26d79f95300f4d8b22cc96b648c3ce3ca34e2ae580b6f2056e1f2ab1e0822"
    assert arc["nested_sha256"]=="02be91f7e76103346812abc443721ae5b8983769c0c2aefc780e23940ee6ad55"
    for label,n in (("P1",59),("M1",136)):
        prefix=ROOT/"archive-excerpts"/label
        raw=(prefix/"MANIFEST.sha256").read_bytes()
        h=entries(raw)
        assert len(h)==n==arc[label]["count"]
        assert digest(raw)==arc[label]["manifest_sha256"]
        paths={p.relative_to(prefix).as_posix() for p in prefix.rglob("*") if p.is_file()}
        assert paths==set(arc[label]["excerpts"])
        for name,v in arc[label]["excerpts"].items():
            assert digest((prefix/name).read_bytes())==v,(label,name)
            if name!="MANIFEST.sha256":
                assert h[name]==v
    scope=json.loads((ROOT/"scope.json").read_bytes())
    assert scope["wave"]==279 and scope["2342"]["s66"]["payment_ticks"]==755123149
    assert scope["2342"]["s67"]["payment_ticks"]==697870091
    readme=(ROOT/"README.md").read_bytes()
    assert all(c>=32 or c in (9,10) for c in readme)
    assert all(x in readme for x in (br"\sqrt",br"\lfloor",br"\rho"))
    print("PASS Wave 279 seal, 11 Git blob pins, P1 and nested M1 excerpts",flush=True)
    return arc


def check_archive(path,arc):
    raw=path.read_bytes()
    assert digest(raw)==arc["sha256"]

    def verify_zip(z,label):
        p=arc[label]["prefix"]
        names=[x.removeprefix(p) for x in z.namelist() if not x.endswith("/")]
        sheet=z.read(p+"MANIFEST.sha256")
        assert digest(sheet)==arc[label]["manifest_sha256"]
        h=entries(sheet)
        assert len(h)==arc[label]["count"]
        assert set(names)==set(h)|{"MANIFEST.sha256"} and len(names)==len(set(names))
        for name,d in h.items():
            assert digest(z.read(p+name))==d,(label,name)
        for name,d in arc[label]["excerpts"].items():
            assert digest(z.read(p+name))==d,(label,name)

    with ZipFile(BytesIO(raw)) as z:
        verify_zip(z,"P1")
        pref=arc["P1"]["prefix"]
        for path,same in arc["published_equality"].items():
            assert (z.read(pref+path)==(ROOT/"sources/2342"/path).read_bytes())==same
        assert [k for k,v in arc["published_equality"].items() if not v]==["README.md"]
        nested=z.read(pref+arc["nested_path"])
    assert digest(nested)==arc["nested_sha256"]
    with ZipFile(BytesIO(nested)) as z:
        verify_zip(z,"M1")
    print("PASS 59 P1 archive and 136 nested M1 entries",flush=True)


def replay(path):
    job=run([executable,"-I","-B",path],cwd=ROOT,capture_output=True,check=True)
    assert not job.stderr,job.stderr
    return job.stdout


def canonical_timing(raw):
    stable=[]
    for line in raw.splitlines(keepends=True):
        if line.startswith((b"elapsed_seconds ",b"elapsed_seconds:")):
            continue
        numeric,sep,_=line.partition(b" elapsed_seconds ")
        stable.append(numeric+b"\n" if sep else line)
    return b"".join(stable)


def published():
    return b"".join(path.encode()+b"\n"+replay(path) for path in JOBS)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled.")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="rerun all six original programs and the independent gate")
    parser.add_argument("--archive",nargs="?",const="",help="verify the staged P1 ZIP or a supplied path")
    args=parser.parse_args()
    arc=check_seal()
    if args.archive is not None:
        check_archive(Path(args.archive or arc["archive_path"]),arc)
    if args.full:
        assert canonical_timing(published())==canonical_timing((ROOT/"receipts/published.txt").read_bytes())
        assert replay("independent.py")== (ROOT/"receipts/independent.txt").read_bytes()
        print("PASS six source replays and independent tail, bands, and physical-window gates at s=66 and s=67",flush=True)
