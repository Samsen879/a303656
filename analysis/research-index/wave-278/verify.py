"""Verify the sealed Wave 278 repository sources, archive excerpts and exact replays."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
from io import BytesIO
import json
from pathlib import Path
from subprocess import run
from sys import executable
from zipfile import ZipFile

ROOT=Path(__file__).resolve().parent
JOBS=("sources/2339/compact_origin_certificate.py","sources/2339/verify_axes.py")


def digest(data):
    return sha256(data).hexdigest()


def check_seal():
    files={p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()}
    manifest=json.loads((ROOT/"manifest.json").read_bytes())
    assert files==set(manifest)|{"manifest.json"}
    for path,h in manifest.items():
        assert digest((ROOT/path).read_bytes())==h,path
    pins=json.loads((ROOT/"source-map.json").read_bytes())
    assert len(pins)==7
    assert set(pins)=={p for p in files if p.startswith("sources/")}
    for path,row in pins.items():
        data=(ROOT/path).read_bytes()
        assert sha1(f"blob {len(data)}\0".encode()+data).hexdigest()==row["git_blob"],path
        assert digest(data)==row["sha256"],path
        h={1912:"f324e758c198af5167200ffcc394164373fe034c",
           2339:"541339a9b57c213cdcf2bb21b1c9ccc3a9db7b24"}[row["pr"]]
        assert row["head"]==h
    archive=json.loads((ROOT/"archive-pins.json").read_bytes())
    assert archive["outer"]["sha256"]=="31b1f2e6764dc36ea7f1b47557000b5b22001070ebc30e086d0c318c206afdc8"
    assert archive["inner"]["sha256"]=="c71d200afffd21a73285cf4147d834cc49ef84e9aa71bba6026da27467d9c143"
    for layer,count in (("outer",159),("inner",56)):
        where=ROOT/"archive-excerpts"/layer
        manifest_bytes=(where/"SHA256SUMS.json").read_bytes()
        h=json.loads(manifest_bytes)
        assert len(h)==count==archive[layer]["member_manifest_count"]
        for p in (p for p in where.rglob("*") if p.is_file() and p.name!="SHA256SUMS.json"):
            assert digest(p.read_bytes())==h[p.relative_to(where).as_posix()]
    for p,h in archive["excerpts"].items():
        assert digest((ROOT/p).read_bytes())==h,p
    assert set(archive["excerpts"])=={p for p in files if p.startswith("archive-excerpts/")}
    scope=json.loads((ROOT/"scope.json").read_bytes())
    assert scope["wave"]==278 and scope["2339"]["phases"]==[[0,19486],[22610,21179]]
    md=(ROOT/"README.md").read_bytes()
    assert all(c>=32 or c in (9,10) for c in md)
    assert all(x in md for x in (br"\sqrt",br"\bmod",br"\lfloor"))
    print("PASS Wave 278 seal, seven Git blob pins and eight archive excerpts",flush=True)
    return archive


def check_archive(path,pins):
    src=path.read_bytes()
    assert digest(src)==pins["outer"]["sha256"]
    def check_layer(z,prefix,layer):
        paths=[x.removeprefix(prefix) for x in z.namelist() if not x.endswith("/")]
        assert len(paths)==len(set(paths)) and all(not x.startswith(prefix) for x in paths)
        sheet=z.read(prefix+"SHA256SUMS.json")
        h=json.loads(sheet)
        assert len(h)==pins[layer]["member_manifest_count"]
        assert set(paths)==set(h)|{"SHA256SUMS.json"}
        for name,d in h.items():
            assert digest(z.read(prefix+name))==d,name
        for k in pins["excerpts"]:
            stem="archive-excerpts/"+layer+"/"
            if k.startswith(stem):
                assert z.read(prefix+k.removeprefix(stem))==(ROOT/k).read_bytes(),k

    with ZipFile(BytesIO(src)) as outer:
        check_layer(outer,"P6_D13/","outer")
        raw=outer.read(pins["inner"]["path"])
        for old,new in (("audit_agent/actual_seven_axes.json","axes.json"),
                        ("P6_D13_compact_seven_certificate.py","compact_origin_certificate.py")):
            assert outer.read("P6_D13/"+old)==(ROOT/"sources/2339"/new).read_bytes()
    assert digest(raw)==pins["inner"]["sha256"]
    with ZipFile(BytesIO(raw)) as inner:
        check_layer(inner,"portable_seven/","inner")
    print("PASS 159 outer and 56 nested ZIP members; raw axes and generator match Git blobs",flush=True)


def replay(path):
    result=run([executable,"-I","-B",path],cwd=ROOT,capture_output=True,check=True)
    assert not result.stderr,result.stderr
    return result.stdout


def published():
    return b"".join(path.encode()+b"\n"+replay(path) for path in JOBS)


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Run with enabled assertions.")
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="rerun original and independent exact integer checks")
    parser.add_argument("--archive",nargs="?",const="",help="verify the staged original ZIP or a supplied path")
    args=parser.parse_args()
    pins=check_seal()
    if args.archive is not None:
        check_archive(Path(args.archive or pins["archive_paths"]["shared"]),pins)
    if args.full:
        assert published()==(ROOT/"receipts/published.txt").read_bytes()
        assert replay("independent.py")== (ROOT/"receipts/independent.txt").read_bytes()
        print("PASS both pinned certificates and independent reconstruction of the original control and 20 supplied addresses",flush=True)
