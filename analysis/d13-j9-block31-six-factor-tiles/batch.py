#!/usr/bin/env python3
"""Advance the exact block-31 gap by at most six consecutive certified tiles."""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from json import loads
from math import ceil, gcd, prod
from pathlib import Path
from runpy import run_path
from time import monotonic
from types import SimpleNamespace
from zipfile import ZipFile

PREVIOUS = "f1be3b765c10d5561af7c30b8809b433adf10e91743cf84699ba90afafdf0b86"
FRONTIER = 553648145
SIZE = 16384**2
COUNT = 6
END = 3758096384
TOTAL = 4016943376
SECONDS = 900


def need(ok, error):
    if not ok:
        raise ValueError(error)


def digest(raw):
    return sha256(raw).hexdigest()


def preflight(args):
    raw=args.previous.read_bytes()
    need(digest(raw)==PREVIOUS, "wrong predecessor batch ZIP")
    with ZipFile(BytesIO(raw)) as archive:
        for name in ("tiles.py","tile-0.json","tile-1.json","fold.json","measurements.json"):
            need((args.prev_dir/name).read_bytes()==archive.read(name), f"unauthenticated predecessor {name}")
    previous=SimpleNamespace(**run_path(str(args.prev_dir/"tiles.py")))
    c,modulus,p,sealed=previous.preflight(args)
    old=loads((args.prev_dir/"fold.json").read_bytes())
    need(old["coverage"]==[[0,FRONTIER],[END,TOTAL]] and old["gaps"]==[[FRONTIER,END]]
         and old["whole_branch_gcd"] is None and sealed["covered"]==[[0,16777233],[END,TOTAL]],
         "wrong inherited frontier")
    products=[]
    block_pin=loads((args.cal_dir/"last.json").read_bytes())["block_sha256"]
    for i in range(2):
        raw=(args.prev_dir/f"tile-{i}.json").read_bytes()
        r=loads(raw)
        need(digest(raw)==old["tile_sha256"][str(i)] and r["tile"]==i
             and r["block31_sha256"]==block_pin, "wrong inherited tile identity")
        products.append(previous.verify_tile(c,modulus,p,r))
    old_product=prod(products)%modulus
    need(old["new_tiles_gcd"]==gcd(old_product,modulus)==1
         and digest(format(old_product,"x").encode())==old["new_tiles_product_sha256"],
         "wrong inherited numeric product")
    need(p["count"]==TOTAL and p["step"]==93024 and FRONTIER+COUNT*SIZE<END,
         "proposed batch exceeds exact unresolved range")
    measured=loads((args.prev_dir/"measurements.json").read_bytes())
    historical={i:sum(m["engine_seconds"] for m in measured if m["tile"]==i) for i in range(2)}
    need(len(measured)==10 and 28.30<sum(historical.values())<28.32,
         "different admission calibration")
    return previous,c,modulus,p,block_pin,max(historical.values())


def geometry(p,tile):
    need(type(tile) is int and 0<=tile<COUNT,"unapproved tile")
    lo=FRONTIER+tile*SIZE
    hi=lo+SIZE
    first=p["first"]+lo*p["step"]
    last=p["first"]+(hi-1)*p["step"]
    need(hi<=END and all((x%32,x%9,x%323)==(17,5,1) and x%p["step"]==56849
                        for x in (first,last)), "unapproved factor geometry")
    return dict(tile=tile,indices=[lo,hi],first=first,last=last,step=p["step"],addresses=SIZE)


def inspect_tile(old,c,modulus,p,block_pin,receipt):
    shape=geometry(p,receipt["tile"])
    identity=dict(**shape,phase=9,key=[1,17],block=31,block31_sha256=block_pin,
                  projection_sha256=c.MASK,previous_sha256=PREVIOUS)
    need(all(receipt[k]==v for k,v in identity.items()), "receipt identity mismatch")
    first,step=shape["first"],shape["step"]
    full=old.checked_product(c,modulus,receipt["primary"],first,step,old.FULL)
    parts=receipt["quarters"]
    need([r["index_mod4"] for r in parts]==list(range(4)) and 4*old.QUARTER**2==SIZE,
         "incomplete or repeated quarter")
    result=1
    for j,r in enumerate(parts):
        start=first+j*step
        need(start+4*step*(old.QUARTER**2-1)==first+(SIZE-4+j)*step,"displaced quarter endpoint")
        result=result*old.checked_product(c,modulus,r,start,4*step,old.QUARTER)%modulus
    need(full==result,"numeric product differs from complete retiling")
    return full


def run_batch(args):
    start=monotonic()
    old,c,modulus,p,block_pin,largest=preflight(args)
    need(not any(args.out.glob("tile-*.json")), "output contains a prior tile or nonunit")
    print("Authenticated the prefix, both prior full tiles and shortened final tile.",flush=True)
    for i in range(COUNT):
        elapsed=monotonic()-start
        # Admission reserves 4 times the longest observed engine or complete tile time,
        # at least 60 seconds per tile, and 30 seconds to stop cleanly.
        headroom=max(60,ceil(4*largest))
        if SECONDS-elapsed< headroom+30:
            print(f"Admission stopped at tile {i}: elapsed={elapsed:.3f}s headroom={headroom}s",flush=True)
            break
        step_start=monotonic()
        shape=geometry(p,i)
        first,step=shape["first"],shape["step"]
        primary,metrics=old.call(args,modulus,first,step,old.FULL)
        print(old.canonical(dict(tile=i,mode="primary",gcd=primary["gcd"],**metrics)).decode(),end="",flush=True)
        receipt=dict(**shape,phase=9,key=[1,17],block=31,block31_sha256=block_pin,
                     projection_sha256=c.MASK,previous_sha256=PREVIOUS,primary=primary,quarters=[])
        if primary["gcd"]!=1:
            old.seal(args.out/f"tile-{i}-unsealed-nonunit.json",receipt)
            print("Primary nonunit preserved. Batch stopped.",flush=True)
            return
        for j in range(4):
            tested,metrics=old.call(args,modulus,first+j*step,4*step,old.QUARTER)
            receipt["quarters"].append(dict(index_mod4=j,**tested))
            print(old.canonical(dict(tile=i,mode="quarter",residue=j,gcd=tested["gcd"],**metrics)).decode(),
                  end="",flush=True)
            if tested["gcd"]!=1:
                old.seal(args.out/f"tile-{i}-unsealed-nonunit.json",receipt)
                print("Retile nonunit preserved. Batch stopped.",flush=True)
                return
        inspect_tile(old,c,modulus,p,block_pin,receipt)
        path=args.out/f"tile-{i}.json"
        old.seal(path,receipt)
        elapsed_tile=monotonic()-step_start
        largest=max(largest,elapsed_tile)
        print(old.canonical(dict(tile=i,elapsed_tile_seconds=elapsed_tile,
                                 receipt_sha256=digest(path.read_bytes()),
                                 product_sha256=primary["product_sha256"])).decode(),end="",flush=True)


def fold(args):
    old,c,modulus,p,block_pin,_=preflight(args)
    covered=[[0,FRONTIER],[END,TOTAL]]
    pins={}
    product=1
    for path in args.receipts:
        raw=path.read_bytes()
        r=loads(raw)
        name=str(r["tile"])
        need(name not in pins and raw==old.canonical(r),"duplicate tile or noncanonical JSON")
        product=product*inspect_tile(old,c,modulus,p,block_pin,r)%modulus
        pins[name]=digest(raw)
        covered.append(r["indices"])
    merged=[]
    for lo,hi in sorted(covered):
        need(not merged or lo>=merged[-1][1], "overlapping factor receipts")
        if merged and merged[-1][1]==lo:
            merged[-1][1]=hi
        else:
            merged.append([lo,hi])
    gaps=[[a[1],b[0]] for a,b in zip(merged,merged[1:])]
    need(bool(gaps), "unexpected whole branch")
    output=dict(coverage=merged,gaps=gaps,remaining_addresses=sum(b-a for a,b in gaps),
                new_gcd=gcd(product,modulus) if pins else None,
                new_product_sha256=digest(format(product,"x").encode()) if pins else None,
                whole_branch_gcd=None,native_window_status="unresolved",tile_sha256=pins)
    print(old.canonical(output).decode(),end="")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=("run","fold"))
    for option in ("previous","prev-dir","calibration","cal-dir","predecessor","prior","projection","stock-seal"):
        parser.add_argument("--"+option,type=lambda s:Path(s).resolve(),required=True)
    for option in ("out","binary"):
        parser.add_argument("--"+option,type=lambda s:Path(s).resolve())
    parser.add_argument("--receipts",nargs="*",type=Path,default=[])
    args=parser.parse_args()
    {"run":run_batch,"fold":fold}[args.mode](args)
