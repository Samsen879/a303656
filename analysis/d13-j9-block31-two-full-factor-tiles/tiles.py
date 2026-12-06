#!/usr/bin/env python3
"""Run or verify the two authorized block-31 factor tiles."""
from argparse import ArgumentParser
from contextlib import redirect_stdout
from hashlib import sha256
from io import BytesIO, StringIO
from json import dumps, loads
from math import gcd, prod
from os import fsync
from pathlib import Path
from runpy import run_path
from subprocess import run
from sys import executable, stdin
from tempfile import NamedTemporaryFile
from types import SimpleNamespace
from zipfile import ZipFile

CAL_SHA = "c86b8c4b9a2aed3179fb9b4cae81858c18f7309bb4b9a6e07445b086b6fa052c"
FULL = 16384
QUARTER = 8192
TILES = ((16777233, 285212689), (285212689, 553648145))
FINAL = (3758096384, 4016943376)
HERE = Path(__file__).resolve()


def need(condition, message):
    if not condition:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return (dumps(value, sort_keys=True, separators=(",", ":"))+"\n").encode()


def pin(args):
    raw = args.calibration.read_bytes()
    need(digest(raw) == CAL_SHA, "calibration ZIP SHA mismatch")
    with ZipFile(BytesIO(raw)) as archive:
        for name in ("calibrate.py", "check_receipt.py", "progression_seams.cpp", "last.json"):
            need(archive.read(name) == (args.cal_dir/name).read_bytes(), f"untrusted calibration {name}")
    return SimpleNamespace(**run_path(str(args.cal_dir/"calibrate.py")))


def preflight(args):
    c = pin(args)
    args.degree = FULL
    w, window, lanes, modulus, choices, jobs = c.get_input(args)
    verifier = SimpleNamespace(**run_path(str(args.cal_dir/"check_receipt.py")))
    args.receipt = args.cal_dir/"last.json"
    buffer = StringIO()
    with redirect_stdout(buffer):
        verifier.check(args)
    sealed = loads(buffer.getvalue())
    need(sealed["covered"] == [[0,TILES[0][0]],list(FINAL)] and sealed["whole_branch_gcd"] is None,
         "authenticated prefix and shortened tile do not match authorization")
    need(jobs["full"] == TILES[0] and jobs["last"] == FINAL and
         TILES[0][1] == TILES[1][0] and TILES[1][1] < FINAL[0],
         "geometry is displaced")
    p = choices[31]
    need(p["step"] == 93024 and p["step"] % (32*9*323) == 0 and p["residue"] == 56849,
         "incorrect literal factor class")
    return c, modulus, p, sealed


def worker(args):
    c = pin(args)
    data = loads(stdin.read())
    args.degree = data["degree"]
    need(args.degree in (FULL,QUARTER) and data["count"] == args.degree**2,
         "unapproved product shape")
    tested, metrics = c.engine(args,data["modulus"],data["first"],data["step"],data["count"])
    print(canonical(dict(tested=tested,metrics=metrics)).decode(),end="")


def call(args, modulus, first, step, degree):
    cmd = [executable,"-IB",str(HERE),"worker","--calibration",str(args.calibration),
           "--cal-dir",str(args.cal_dir),"--binary",str(args.binary)]
    payload = canonical(dict(modulus=modulus,first=first,step=step,degree=degree,
                             count=degree**2))
    child = run(cmd,input=payload,capture_output=True,timeout=440)
    if child.returncode:
        raise RuntimeError(child.stderr.decode(errors="replace"))
    value = loads(child.stdout)
    return value["tested"],value["metrics"]


def seal(path, data):
    with NamedTemporaryFile(dir=path.parent,prefix=".unsealed-",delete=False) as file:
        temporary=Path(file.name)
        file.write(canonical(data))
        file.flush()
        fsync(file.fileno())
    try:
        path.hardlink_to(temporary)
    finally:
        temporary.unlink()


def geometry(p, tile):
    need(tile in (0,1), "invalid tile number")
    lo,hi = TILES[tile]
    step = p["step"]
    first,last = p["first"]+step*lo,p["first"]+step*(hi-1)
    need(hi-lo == FULL**2 and
         all((x%32,x%9,x%323)==(17,5,1) and x%step==56849 for x in (first,last)),
         "literal endpoint has wrong factor residue")
    return dict(tile=tile,indices=[lo,hi],first=first,last=last,step=step,addresses=hi-lo)


def run_tiles(args):
    c,modulus,p,_ = preflight(args)
    print("Prior initial and shortened final receipts authenticated.",flush=True)
    need(not any(args.out.glob("tile-*.json")),
         "refusing to repeat existing receipts")
    for tile in range(2):
        geo = geometry(p,tile)
        first,step = geo["first"],geo["step"]
        original,metrics = call(args,modulus,first,step,FULL)
        print(canonical(dict(tile=tile,mode="main",gcd=original["gcd"],**metrics)).decode(),
              end="",flush=True)
        receipt = dict(**geo,phase=9,key=[1,17],projection_sha256=c.MASK,
                       block=31,block31_sha256=loads((args.cal_dir/"last.json").read_bytes())["block_sha256"],
                       calibration_sha256=CAL_SHA,primary=original,quarters=[])
        if original["gcd"] != 1:
            seal(args.out/f"tile-{tile}-nonunit.json",receipt)
            print("Nonunit preserved. Stopping before any additional tile.",flush=True)
            return
        quarters = []
        for residue in range(4):
            result,metrics = call(args,modulus,first+residue*step,4*step,QUARTER)
            quarters.append(dict(index_mod4=residue,**result))
            print(canonical(dict(tile=tile,mode="quarter",residue=residue,gcd=result["gcd"],
                                 **metrics)).decode(),end="",flush=True)
            if result["gcd"] != 1:
                receipt["quarters"] = quarters
                seal(args.out/f"tile-{tile}-nonunit.json",receipt)
                print("Nonunit preserved. Stopping before any additional tile.",flush=True)
                return
        receipt["quarters"] = quarters
        verify_tile(c,modulus,p,receipt)
        path = args.out/f"tile-{tile}.json"
        seal(path,receipt)
        print(canonical(dict(tile=tile,receipt_sha256=digest(path.read_bytes()),
                             product_sha256=original["product_sha256"])).decode(),end="",flush=True)


def checked_product(c, modulus, record, first, step, degree):
    r=int(record["product_hex"],16)
    need(0 <= r < modulus and gcd(r,modulus) == record["gcd"] == 1 and record["hits"] == []
         and digest(record["product_hex"].encode()) == record["product_sha256"]
         and record["groups"] == degree and record["tail"] == 0,
         "invalid unit product or interpolation geometry")
    seams=record["seams"]
    expected=((0,degree),(degree**2-degree,degree**2))
    need(len(seams)==2,"missing scalar seam")
    for seam,(lo,hi) in zip(seams,expected):
        exact=c.scalar_product(modulus,first,step,lo,hi)
        need(seam == dict(indices=[lo,hi],first=first+step*lo,last=first+step*(hi-1),
                          product_sha256=digest(format(exact,"x").encode())), "scalar seam failed")
    return r


def verify_tile(c,modulus,p,receipt):
    geo=geometry(p,receipt["tile"])
    need(all(receipt[key]==value for key,value in geo.items()) and receipt["phase"]==9
         and receipt["key"]==[1,17] and receipt["projection_sha256"]==c.MASK and receipt["block"]==31
         and receipt["calibration_sha256"]==CAL_SHA, "incorrect receipt identity")
    first,step=geo["first"],geo["step"]
    main=checked_product(c,modulus,receipt["primary"],first,step,FULL)
    quarters=receipt["quarters"]
    need([q["index_mod4"] for q in quarters]==list(range(4)) and 4*QUARTER**2==FULL**2,
         "retiling is not complete and disjoint")
    for residue in range(4):
        need(first+(FULL**2-4+residue)*step ==
             first+residue*step+4*step*(QUARTER**2-1), "quarter endpoint mismatch")
    full=prod(checked_product(c,modulus,q,first+j*step,4*step,QUARTER)
              for j,q in enumerate(quarters))%modulus
    need(full==main,"full product and retiling disagree")
    return main


def fold(args):
    c,modulus,p,sealed = preflight(args)
    covered = list(sealed["covered"])
    residues = []
    pins = {}
    used = set()
    for path in args.receipts:
        raw = path.read_bytes()
        r = loads(raw)
        need(raw == canonical(r) and r["tile"] not in used,"duplicate tile or noncanonical receipt")
        need(r["block31_sha256"] == loads((args.cal_dir/"last.json").read_bytes())["block_sha256"],
             "wrong block-31 target")
        residues.append(verify_tile(c,modulus,p,r))
        covered.append(r["indices"])
        used.add(r["tile"])
        pins[str(r["tile"])]=digest(raw)
    merged=[]
    for lo,hi in sorted(covered):
        if merged:
            need(lo>=merged[-1][1],"overlapping intervals")
        if merged and lo==merged[-1][1]:
            merged[-1][1]=hi
        else:
            merged.append([lo,hi])
    gaps=[[a[1],b[0]] for a,b in zip(merged,merged[1:])]
    folded=prod(residues)%modulus
    print(canonical(dict(coverage=merged,gaps=gaps,tile_sha256=pins,
                         new_tiles_gcd=(gcd(folded,modulus) if residues else None),
                         new_tiles_product_sha256=(digest(format(folded,"x").encode()) if residues else None),
                         whole_branch_gcd=None,native_window_status="unresolved")).decode(),end="")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=("run","fold","worker"))
    for option in ("calibration","cal-dir","predecessor","prior","projection","stock-seal","binary","out"):
        parser.add_argument("--"+option,type=lambda s:Path(s).resolve())
    parser.add_argument("--receipts",nargs="*",type=Path,default=[])
    a=parser.parse_args()
    {"run":run_tiles,"fold":fold,"worker":worker}[a.mode](a)
