#!/usr/bin/env python3
"""Replay and fold the exact final block-31 gap of native j=9 (1,17)."""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from json import dumps, loads
from math import ceil, gcd, prod
from pathlib import Path
from runpy import run_path
from subprocess import run
from sys import executable, stdin
from time import monotonic
from types import SimpleNamespace
from zipfile import ZipFile

SIX = "0bac049d681636f4ff36eea3a1ecc4a78b7943a6474b9c5dbb48123b34b17b34"
SOURCE_PIN = "05195b57cbae3cf4d2556b9f56bae6c7cb83876806b9dac87335cd046f5b275f"
START, STOP, TOTAL = 2164260881, 3758096384, 4016943376
FULL, QUARTER = 16384, 8192
RECTANGLE = FULL**2
SHORT = 251658223
SHORT_QUARTERS = tuple((SHORT+3-j)//4 for j in range(4))
HERE = Path(__file__).resolve()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def prior_six(args):
    raw=args.six.read_bytes()
    require(digest(raw)==SIX, "wrong six-tile source ZIP")
    with ZipFile(BytesIO(raw)) as archive:
        files=("batch.py","fold.json","measurements.json",*(f"tile-{i}.json" for i in range(6)))
        for name in files:
            require(archive.read(name)==(args.six_dir/name).read_bytes(),f"wrong inherited file {name}")
    return SimpleNamespace(**run_path(str(args.six_dir/"batch.py")))


def preflight(args):
    six=prior_six(args)
    old,c,modulus,p,stock_pin,_=six.preflight(args)
    require(c.MEMORY==384*1024**2 and
            digest((args.cal_dir/"progression_seams.cpp").read_bytes())==SOURCE_PIN,
            "wrong resource cap or numeric source")
    inherited=loads((args.six_dir/"fold.json").read_bytes())
    require(inherited["coverage"]==[[0,START],[STOP,TOTAL]] and inherited["gaps"]==[[START,STOP]]
            and inherited["whole_branch_gcd"] is None and p["count"]==TOTAL
            and START+5*RECTANGLE+SHORT==STOP and sum(SHORT_QUARTERS)==SHORT,
            "wrong inherited gap or shortened job")
    six_parts=[]
    products=[]
    for j in range(6):
        raw=(args.six_dir/f"tile-{j}.json").read_bytes()
        value=loads(raw)
        require(value["tile"]==j and inherited["tile_sha256"][str(j)]==digest(raw),
                "inherited six-tile identity mismatch")
        residue=six.inspect_tile(old,c,modulus,p,stock_pin,value)
        six_parts.append(dict(label=f"six/{j}",indices=value["indices"],gcd=gcd(residue,modulus),
                              receipt_sha256=digest(raw)))
        products.append(residue)
    require(inherited["new_gcd"]==gcd(prod(products)%modulus,modulus)==1
            and inherited["new_product_sha256"]==digest(format(prod(products)%modulus,"x").encode()),
            "numeric inherited six-tile fold differs")
    # The original prefix certificate records a product digest and its exact unit gcd.
    # The two first full products and far endpoint have already been authenticated and
    # independently checked by six.preflight -> tiles.preflight and verify_tile.
    with ZipFile(args.predecessor) as archive:
        prefix_raw=archive.read("expected.json")
    prefix=loads(prefix_raw)["verified_factor_subwindow"]
    last_raw=(args.cal_dir/"last.json").read_bytes()
    last=loads(last_raw)
    ledger=[dict(label="initial",indices=[0,prefix["addresses"]],gcd=prefix["gcd"],
                 receipt_sha256=digest(prefix_raw))]
    for j in range(2):
        raw=(args.prev_dir/f"tile-{j}.json").read_bytes()
        value=loads(raw)
        ledger.append(dict(label=f"first/{j}",indices=value["indices"],
                           gcd=value["primary"]["gcd"],receipt_sha256=digest(raw)))
    ledger+=six_parts
    ledger.append(dict(label="far-end",indices=last["indices"],gcd=last["gcd"],
                       receipt_sha256=digest(last_raw)))
    observed=loads((args.six_dir/"measurements.json").read_bytes())["sealed_tiles"]
    require(len(observed)==6 and [r["tile"] for r in observed]==list(range(6)),
            "wrong admission measurements")
    return old,c,modulus,p,stock_pin,ledger,max(r["elapsed_tile_seconds"] for r in observed)


def geometry(p,tile):
    require(type(tile) is int and 0<=tile<=5, "unknown final-gap tile")
    a=START+tile*RECTANGLE
    n=RECTANGLE if tile<5 else SHORT
    b=a+n
    first=p["first"]+a*p["step"]
    last=p["first"]+(b-1)*p["step"]
    require(b<=STOP and p["step"]==93024
            and all((x%32,x%9,x%323,x%93024)==(17,5,1,56849) for x in (first,last)),
            "factor progression geometry mismatch")
    return dict(tile=tile,indices=[a,b],addresses=n,first=first,last=last,step=p["step"])


def call(args, old, modulus, first, step, degree, count):
    cmd=[executable,"-IB",str(HERE),"worker","--calibration",str(args.calibration),
         "--cal-dir",str(args.cal_dir),"--binary",str(args.binary)]
    blob=old.canonical(dict(modulus=modulus,first=first,step=step,degree=degree,count=count))
    child=run(cmd,input=blob,capture_output=True,timeout=440)
    if child.returncode:
        raise RuntimeError(child.stderr.decode(errors="replace"))
    output=loads(child.stdout)
    return output["tested"],output["metrics"]


def worker(args):
    # Authenticate the exact numeric source and engine driver for each process,
    # so RSS measurements of each invocation are independent.
    raw=args.calibration.read_bytes()
    require(digest(raw)=="c86b8c4b9a2aed3179fb9b4cae81858c18f7309bb4b9a6e07445b086b6fa052c",
            "worker calibration ZIP SHA mismatch")
    with ZipFile(BytesIO(raw)) as archive:
        for name in ("calibrate.py","progression_seams.cpp"):
            require(archive.read(name)==(args.cal_dir/name).read_bytes(),f"worker source differs: {name}")
    m=SimpleNamespace(**run_path(str(args.cal_dir/"calibrate.py")))
    payload=loads(stdin.read())
    args.degree=payload["degree"]
    n=payload["count"]
    require((args.degree==FULL and n in (RECTANGLE,SHORT)) or
            (args.degree==QUARTER and n in (QUARTER**2,*SHORT_QUARTERS)),
            "unapproved interpolation profile")
    require(m.MEMORY==384*1024**2,"unapproved resource cap")
    tested,metrics=m.engine(args,payload["modulus"],payload["first"],payload["step"],n)
    print(dumps(dict(tested=tested,metrics=metrics),sort_keys=True,separators=(",",":")))


def check_product(c,m,r,first,step,degree,count):
    value=int(r["product_hex"],16)
    groups,tail=divmod(count,degree)
    require(0<=value<m and gcd(value,m)==r["gcd"]==1 and r["hits"]==[]
            and digest(r["product_hex"].encode())==r["product_sha256"]
            and (r["groups"],r["tail"])==(groups,tail),"wrong numeric product, gcd, or tail")
    require(len(r["seams"])==2,"missing seam")
    for seam,(lo,hi) in zip(r["seams"],((0,degree),((groups-1)*degree,count))):
        scalar=c.scalar_product(m,first,step,lo,hi)
        require(seam==dict(indices=[lo,hi],first=first+lo*step,last=first+(hi-1)*step,
                           product_sha256=digest(format(scalar,"x").encode())), "scalar seam disagrees")
    return value


def check_tile(c,m,p,stock_pin,receipt):
    g=geometry(p,receipt["tile"])
    identity=dict(**g,phase=9,key=[1,17],block=31,block31_sha256=stock_pin,
                  projection_sha256=c.MASK,six_sha256=SIX)
    require(all(receipt[k]==v for k,v in identity.items()),"receipt identity mismatch")
    first,step,n=g["first"],g["step"],g["addresses"]
    main=check_product(c,m,receipt["primary"],first,step,FULL,n)
    quarters=receipt["quarters"]
    require([r["index_mod4"] for r in quarters]==list(range(4)), "retile partition is incomplete")
    sizes=[(n+3-j)//4 for j in range(4)]
    require(sum(sizes)==n,"retile coverage fails")
    product=1
    for j,(r,size) in enumerate(zip(quarters,sizes)):
        require(r["addresses"]==size and j+4*(size-1)<n<=j+4*size,
                "bad shortened retile class")
        product=product*check_product(c,m,r,first+j*step,4*step,QUARTER,size)%m
    require(main==product, "full interpolation and complete class retile differ")
    return main


def run_batch(args):
    start=monotonic()
    old,c,m,p,stock_pin,_,observed=preflight(args)
    require(not any(args.out.glob("tile-*.json")),"output contains a prior tile")
    print("Authenticated all inherited receipt intervals and original block-31 mask.",flush=True)
    for j in range(6):
        if args.lease-(monotonic()-start)<max(60,ceil(4*observed))+30:
            print(f"Guard declined tile {j}; no partial seal.",flush=True)
            return
        begin=monotonic()
        shape=geometry(p,j)
        first,step,n=shape["first"],shape["step"],shape["addresses"]
        r,metric=call(args,old,m,first,step,FULL,n)
        print(old.canonical(dict(tile=j,mode="primary",gcd=r["gcd"],**metric)).decode(),end="",flush=True)
        record=dict(**shape,phase=9,key=[1,17],block=31,projection_sha256=c.MASK,
                    block31_sha256=stock_pin,six_sha256=SIX,primary=r,quarters=[])
        if r["gcd"]!=1:
            old.seal(args.out/f"tile-{j}-unsealed-nonunit.json",record)
            print("Primary nonunit recorded. Stopping.",flush=True)
            return
        for i in range(4):
            size=(n+3-i)//4
            r,metric=call(args,old,m,first+i*step,4*step,QUARTER,size)
            record["quarters"].append(dict(index_mod4=i,addresses=size,**r))
            print(old.canonical(dict(tile=j,mode="quarter",residue=i,gcd=r["gcd"],**metric)).decode(),
                  end="",flush=True)
            if r["gcd"]!=1:
                old.seal(args.out/f"tile-{j}-unsealed-nonunit.json",record)
                print("Class nonunit recorded. Stopping.",flush=True)
                return
        check_tile(c,m,p,stock_pin,record)
        path=args.out/f"tile-{j}.json"
        old.seal(path,record)
        elapsed=monotonic()-begin
        observed=max(observed,elapsed)
        print(old.canonical(dict(tile=j,elapsed_tile_seconds=elapsed,receipt_sha256=digest(path.read_bytes()),
                                 product_sha256=record["primary"]["product_sha256"])).decode(),
              end="",flush=True)


def fold(args):
    old,c,m,p,stock_pin,ledger,_=preflight(args)
    used=set()
    new_product=1
    for path in args.receipts:
        raw=path.read_bytes()
        record=loads(raw)
        require(raw==old.canonical(record) and record["tile"] not in used,"noncanonical or repeated receipt")
        residue=check_tile(c,m,p,stock_pin,record)
        used.add(record["tile"])
        new_product=new_product*residue%m
        ledger.append(dict(label=f"close/{record['tile']}",indices=record["indices"],gcd=gcd(residue,m),
                           receipt_sha256=digest(raw)))
    ledger.sort(key=lambda entry:entry["indices"])
    merged=[]
    cursor=0
    gaps=[]
    for entry in ledger:
        lo,hi=entry["indices"]
        require(cursor<=lo<hi<=TOTAL and entry["gcd"]==1,"interval overlaps or is unqualified")
        if cursor<lo:
            gaps.append([cursor,lo])
        if merged and merged[-1][1]==lo:
            merged[-1][1]=hi
        else:
            merged.append([lo,hi])
        cursor=hi
    if cursor<TOTAL:
        gaps.append([cursor,TOTAL])
    full=not gaps
    require(not full or (merged==[[0,TOTAL]] and used==set(range(6))),
            "incorrect qualified full coverage")
    # gcd 1 of every part implies gcd 1 of their product. This exact composition
    # does not require the numeric residue of the old digest-only prefix.
    data=dict(phase=9,key=[1,17],allocation="smaller factor in block 31",block31_sha256=stock_pin,
              coverage=merged,gaps=gaps,covered_count=sum(b-a for a,b in merged),
              interval_receipts=ledger,new_product_gcd=gcd(new_product,m) if used else None,
              new_product_sha256=digest(format(new_product,"x").encode()) if used else None,
              whole_branch_gcd=1 if full else None,
              block31_smaller_factor_excluded=full,other_smaller_factor_blocks=[30,33],
              signed_window_status="unresolved")
    print(old.canonical(data).decode(),end="")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=("run","fold","worker"))
    for name in ("six","six-dir","previous","prev-dir","calibration","cal-dir",
                 "predecessor","prior","projection","stock-seal","out","binary"):
        parser.add_argument("--"+name,type=lambda s:Path(s).resolve())
    parser.add_argument("--receipts",nargs="*",type=Path,default=[])
    parser.add_argument("--lease",type=int,default=900,choices=range(1,901),metavar="SECONDS")
    args=parser.parse_args()
    {"run":run_batch,"fold":fold,"worker":worker}[args.mode](args)
