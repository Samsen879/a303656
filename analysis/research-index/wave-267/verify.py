"""Verify Wave 267’s seal and optionally replay portable evidence."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha1, sha256
from json import loads
from pathlib import Path
from shutil import which
from subprocess import STDOUT, run
from sys import executable
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
SRC = HERE / "sources"
REC = HERE / "receipts"
EMPTY = sha256(b"").hexdigest()
D13_TRACE = [
    (("four",0,0,3), (0,1,956353,1566243633292534647,819200,1296655,0,0),
     "49631ebabad21d077a4680c63cb08c771ebe3f0e7cda6b8db4d64117e0813a89"),
    (("four",1,1,3), (0,5301533,1,3687660580247868606,819200,1298705,0,0),
     "b163d0df0f0fa9dced324866ef8a9b18987fa40ccc77e310a7f58fe118825a0e"),
    (("four",0,1,3), (0,5301533,956353,3606285063802497597468,819200,1296677,0,0),
     "54d992a5da27ced5d0ff9cb5b6db1c0a86445bcb2de5e2bc2d7de80281af3d10"),
    ((956353,1,1,2), (956353,956353,1,36744265937428038,1638400,1152330,0,0),
     "6abdba1177ce8c11e32f3b53e7ed2617313508beebe5256b375940373d778cbb"),
    ((5301533,0,0,2), (5301533,1,5301533,203691459563624184,1638400,1151137,0,0),
     "c7364c302a970a0f8178fde5b16b800018e6bb56f41703a9a10277ae70a6063d"),
]
D13_BOUNDARY_COUNTS = [
    (1403021706942,1638400,1144953), (2806043413558,1638400,1127940),
    (11987422718890,1638400,1153032), (23974845434974,1638400,1152882),
    (188005334280332,819200,2309819), (376010668516660,819200,2303170),
    (1606318280230840,819200,2309317), (3212636560085708,819200,2308484),
    (1488557871744256,819200,2308957),
]


def panel_id(n, args):
    if n == 2242 and args == ("four",0,0,3):
        return "2242-four"
    return str(n) + "-" + "-".join(map(str,args))


def check_panel(n, args, counts, digest):
    lines = (REC / (panel_id(n,args) + ".txt")).read_text().splitlines()
    assert tuple(map(int, lines[-2].split())) == counts, (n,args)
    assert lines[-1].split() == [digest, EMPTY], (n,args)


def boundary_panels():
    lines = (SRC / "2237/REPLAY.txt").read_text().splitlines()
    for line,(ceiling, addresses, joins) in zip(lines[1:],D13_BOUNDARY_COUNTS,strict=True):
        args, digest = line.split("  # ")
        target, dy, g, radius = map(int, args.split()[-4:])
        yield (target,dy,g,radius), (target,g,1,ceiling,addresses,joins,0,0), digest


def sealed():
    manifest = loads((HERE / "manifest.json").read_text())
    files = {p.relative_to(HERE).as_posix() for p in HERE.rglob("*") if p.is_file()}
    assert set(manifest) == files - {"manifest.json"}
    for file, digest in manifest.items():
        assert sha256((HERE / file).read_bytes()).hexdigest() == digest, file
    scope = loads((HERE / "scope.json").read_text())
    source_paths = set()
    for row in loads((HERE / "source-map.json").read_text()):
        raw = (HERE / row["file"]).read_bytes()
        assert scope["heads"][str(row["n"])] == row["ref"]
        assert sha256(raw).hexdigest() == row["sha256"]
        assert sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() == row["sha"]
        source_paths.add(row["file"])
    assert source_paths == {f for f in files if f.startswith("sources/")}
    raw = (HERE / "README.md").read_bytes()
    assert all(b >= 32 or b in (9,10) for b in raw)
    assert all(k in raw for k in (br"\(", br"\gcd", br"\rho", br"\equiv"))
    for row in D13_TRACE:
        check_panel(2242,*row)
    for row in boundary_panels():
        check_panel(2237,*row)
    print("PASS seal, Git blob checks, and all 14 scoped panel ledgers",flush=True)


def replay(file, label, args=(), silent=False):
    out = run([executable,"-I","-B",str(file),*map(str,args)], cwd=HERE,
              capture_output=True, check=True)
    receipt = (REC / (label + ".txt")).read_bytes()
    if silent:
        assert not out.stdout and receipt == b"PASS (source checker is silent)\n"
    else:
        assert out.stdout == receipt, label
    assert not out.stderr, out.stderr
    print("PASS",label,flush=True)


def core():
    for n, file, suffix in ((2208,"M6_D1_seventh_certificate.py",""),(2239,"check.py","-python"),
                            (2238,"check.py",""),(2241,"check.py","")):
        replay(SRC / str(n) / file,str(n)+suffix,silent=n==2238)
    replay(SRC / "2242/trace13.py","2242-proof",(SRC/"2242/exchange13.py","proof",0,0,0))
    for group, label in ((1,"2237-controls"),(73,"2237-other-control")):
        replay(SRC/"2237/zero13-controls.py",label,(SRC/"2237/exchange13.py",1181,3,group,2))
    replay(HERE/"independent.py","independent")
    replay(SRC/"2242/trace13.py","2242-four",(SRC/"2242/exchange13.py","four",0,0,3))


def panel_replays():
    runs = [(2242,"trace13.py",args) for args,*_ in D13_TRACE]
    runs += [(2237,"zero13.py",args) for args,*_ in boundary_panels()]
    with ThreadPoolExecutor(max_workers=4) as threads:
        jobs = [threads.submit(replay,SRC/str(n)/file,panel_id(n,args),
                               (SRC/str(n)/"exchange13.py",*args)) for n,file,args in runs]
        for job in jobs:
            job.result()


def lean_replay(command):
    binary = which(command)
    if binary is None:
        raise SystemExit(f"Lean executable unavailable: {command}")
    binary = str(Path(binary).resolve())
    ver = run([binary,"--version"],capture_output=True,check=True).stdout
    assert b"version 4.28.0" in ver and b"7e01a1bf5c70fc6167d49c345d3bf80596e9a79b" in ver, ver
    out = run([binary,"sources/2239/Incidence.lean"],cwd=HERE,stdout=-1,stderr=STDOUT,check=True)
    assert out.stdout == (REC/"2239-lean.txt").read_bytes()
    src = (SRC/"2239/Incidence.lean").read_bytes()
    old = b"if i = j then 4 else 2"
    assert src.count(old) == 1
    with TemporaryDirectory(prefix="wave267-lean-mutation-") as td:
        (Path(td)/"Incidence.lean").write_bytes(src.replace(old,b"if i = j then 3 else 2"))
        out = run([binary,"Incidence.lean"],cwd=td,stdout=-1,stderr=STDOUT)
        assert out.returncode == 1 and b"is false" in out.stdout
        assert out.stdout+b"exit=1\n" == (REC/"2239-lean-mutation.txt").read_bytes()
    print("PASS Lean 4.28.0 incidence, rational kernel, supplied-matrix bridge and mutation",flush=True)


if __name__ == "__main__":
    cli = ArgumentParser(description=__doc__)
    cli.add_argument("--full",action="store_true",help="rerun arithmetic, independent controls, and representative trace panel")
    cli.add_argument("--panels",action="store_true",help="rerun all 14 archived bounded panel searches")
    cli.add_argument("--lean",nargs="?",const="lean",help="rerun the Lean proof and mutation with Lean 4.28.0")
    args = cli.parse_args()
    sealed()
    if args.full:
        core()
    if args.panels:
        panel_replays()
    if args.lean:
        lean_replay(args.lean)

