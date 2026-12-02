"""Verify the Wave 269 seal and replay immutable inputs."""
from argparse import ArgumentParser
from hashlib import sha1,sha256
import json
import os
from pathlib import Path
import re
from shutil import copyfile,which
from subprocess import STDOUT,run
from sys import executable
from tempfile import TemporaryDirectory

HERE=Path(__file__).resolve().parent
SRC=HERE/"sources"
REC=HERE/"receipts"


def seal():
    manifest=json.loads((HERE/"manifest.json").read_text())
    files={f.relative_to(HERE).as_posix() for f in HERE.rglob("*") if f.is_file()}
    assert set(manifest)==files-{"manifest.json"}
    for filename,digest in manifest.items():
        assert sha256((HERE/filename).read_bytes()).hexdigest()==digest,filename
    scope=json.loads((HERE/"scope.json").read_text())
    pins=json.loads((HERE/"source-map.json").read_text())
    assert len(pins)==30
    assert {row["file"] for row in pins}=={f for f in files if f.startswith("sources/")}
    for row in pins:
        raw=(HERE/row["file"]).read_bytes()
        assert scope["heads"][str(row["n"])]==row["ref"]
        assert sha256(raw).hexdigest()==row["sha256"]
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==row["sha"]
    md=(HERE/"README.md").read_bytes()
    assert all(b>=32 or b in (9,10) for b in md)
    assert all(e in md for e in (br"\(",br"\gcd",br"\mu",br"\equiv"))
    lean=(REC/"2265-lean.txt").read_bytes()
    assert b"original_d1_certificate" in lean and b"literal_independent" in lean
    assert b"WrongPrime.lean:" in lean and b"rejected replacing 7 by 47 at c = 13260" in lean
    assert b"version 4.28.0" in lean and b"sorryAx" not in lean and lean.endswith(b"exit=0\n")
    print("PASS manifest, immutable Git blobs, raw TeX and Lean receipt",flush=True)


def arith():
    for path,name in ((SRC/"2262/small.py","2262"), (SRC/"2266/bind_support.py","2266"),
                      (SRC/"2263/check.py","2263"), (SRC/"2267/check.py","2267"),
                      (HERE/"independent.py","independent"), (HERE/"support_independent.py","2266-independent")):
        out=run([executable,"-I","-B",str(path)],cwd=HERE,capture_output=True,check=True)
        receipt=(REC/(name+".txt")).read_bytes()
        if name in ("2263","2267"):
            assert not out.stdout and receipt==b"PASS: pinned exact Fraction replay (source is silent)\n"
        else:
            assert out.stdout==receipt,name
        assert not out.stderr
        print("PASS",name,flush=True)


def normalized(raw):
    return re.sub(rb"/[^ \n:]*/tmp\.[A-Za-z0-9]+/(?=WrongPrime\.lean:)",b"<temporary>/",raw)


def lean_replay(command):
    available=which(command)
    if available is None:
        raise SystemExit(f"Lean executable unavailable: {command}")
    binary=str(Path(available).resolve())
    with TemporaryDirectory(prefix="wave269-") as td:
        dest=Path(td)
        for pr in (2254,2260,2265):
            for path in (SRC/str(pr)).iterdir():
                if path.suffix==".lean" or path.name in ("check.py","replay-certificate.sh"):
                    copyfile(path,dest/path.name)
        env=os.environ|{"LEAN":binary}
        proc=run(["sh","replay-certificate.sh"],cwd=dest,env=env,stdout=-1,stderr=STDOUT,check=True)
        assert normalized(proc.stdout+b"exit=0\n")==normalized((REC/"2265-lean.txt").read_bytes())
        print("PASS Lean 4.28.0 complete fixed D=1 bundle and 47 negative control",flush=True)


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--full",action="store_true",help="rerun the pinned and independent arithmetic")
    parser.add_argument("--lean",nargs="?",const="lean",help="rerun the Lean 4.28.0 bundle with this binary")
    args=parser.parse_args()
    seal()
    if args.full:
        arith()
    if args.lean:
        lean_replay(args.lean)
