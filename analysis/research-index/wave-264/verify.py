"""Verify the sealed local Wave 264 receipt bundle."""
from hashlib import sha1,sha256
from json import loads
from pathlib import Path
from shutil import copyfile
from subprocess import run
from sys import argv,executable
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
SRC=HERE/"sources"
REC=HERE/"receipts"


def hashes():
    manifest=loads((HERE/"manifest.json").read_text())
    assert set(manifest)=={p.relative_to(HERE).as_posix() for p in HERE.rglob("*")
                           if p.is_file() and p.name!="manifest.json"}
    for name,digest in manifest.items():
        assert sha256((HERE/name).read_bytes()).hexdigest()==digest,name
    for row in loads((HERE/"source-map.json").read_text()):
        raw=(HERE/row["file"]).read_bytes()
        assert sha256(raw).hexdigest()==row["sha256"]
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["sha"]
    for p in (SRC/"2220-requested").iterdir():
        assert p.read_bytes()==(SRC/"2220"/p.name).read_bytes()
    raw=(HERE/"README.md").read_bytes()
    assert all(k>=32 or k in (9,10) for k in raw)
    assert all(key in raw for key in (br"\(",br"\gamma",br"\gcd",br"\mathbb"))
    print("PASS sealed blobs, cross-head byte identity, and literal TeX")


def python(path,options=("-I","-B"),cwd=HERE):
    return run([executable,*options,str(path)],cwd=cwd,capture_output=True,check=True).stdout


def replay():
    cases=[(SRC/"2222/check.py","2222-original.txt",("-I","-B")),
           (SRC/"2221/verify.py","2221-original.txt",("-I","-B")),
           (SRC/"2220-requested/widen.py","2220-widen.txt",("-B","-O")),
           (HERE/"independent.py","independent.txt",("-I","-B")),
           (HERE/"batch-independent.py","2212-batch-independent.txt",("-I","-B"))]
    for p,name,options in cases:
        assert python(p,options)==(REC/name).read_bytes(),name
        print("PASS",name,flush=True)
    with TemporaryDirectory(prefix="wave264-pinned-") as d:
        src=SRC/"2212-batch"
        copyfile(src/"m3_batch_ecpp.b64",Path(d)/"m3_batch_ecpp.b64")
        blob=b"".join(python(src/f"verify_batch_{t}.py",cwd=d) for t in ("ecpp","rows","cap"))
        assert blob==(REC/"2212-batch-original.txt").read_bytes()
    assert (REC/"2220-widen.txt").read_bytes()==(SRC/"2220/widen-replay.txt").read_bytes()
    print("PASS exact #2212 official batch and #2220 published receipts")


if __name__=="__main__":
    hashes()
    if "--full" in argv:
        replay()
