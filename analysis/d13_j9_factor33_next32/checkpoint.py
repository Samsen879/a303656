#!/usr/bin/env python3
"""Advance the authenticated round24 checkpoint by at most 32 unit tiles."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps,loads
from math import gcd
from pathlib import Path
from runpy import run_path
from time import monotonic_ns
from types import SimpleNamespace

START_NS=monotonic_ns()
COUNT=32
PIN={
    "round24.py":"ce422bfecf24dccb9a508a98706e36f72e0f22bac3d43a68967301d442be15ef",
    "fold.json":"cfb82443ccc8a6cff36ded2214c84b13a4ef014d678ee4606a51ce7423cba571",
    "plan.json":"95678ac40d3c3b48241d1878b3f9b9ab3db3e7f5167a3133d1cd75db688b212d",
    "measurements.json":"353af55b34f4040fb97398ecaf0782d202d505638f59f7d3fe03f7810502333a",
    "cursor.json":"8032dd029ad8359738a52816ba44577b91a51aa1004d3fddcc6c4a4548392a78",
}
MANIFEST="a601743bb3346e429c41d40175a5673140b30c30765b54ddbe4de05d8ca3d4cb"


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(d):
    return (dumps(d,sort_keys=True,separators=(",",":"))+"\n").encode()


def emit(d):
    print(canonical(d).decode(),end="",flush=True)


def plan(old,b,f):
    order=old.ORDER
    initial=f["next_cursor"]
    offset=initial["round_robin_slot"]
    need(offset==6 and order[offset]==initial["x_mod17"]==3 and initial["index"]==201326592,
         "wrong continuation cursor")
    lanes={v["x_mod17"]:v for v in b["lanes"]}
    need(tuple(lanes)==order,"wrong original lane order")
    front={}
    for r in order:
        entry=f["lanes"][str(r)]
        end=sum(hi-lo for lo,hi in entry["coverage"])
        need(entry["coverage"]==[[0,end]] and entry["gaps"]==[[end,lanes[r]["count"]]],
             "nonprefix carry coverage")
        front[r]=end
    need(front[3]==initial["index"],"authenticated cursor disagrees with the lane gap")
    slots=[]
    for i in range(COUNT):
        r=order[(offset+i)%8]
        lane=lanes[r]
        lo=front[r]
        hi=min(lo+old.WIDTH,lane["count"])
        x,z=lane["first"]+lo*lane["step"],lane["first"]+(hi-1)*lane["step"]
        need(hi>lo and (hi-lo)//old.DEGREE>=2 and x%17==z%17==r,"invalid scheduled tile")
        slots.append(dict(tile=i,kind="round_robin",x_mod17=r,degree=old.DEGREE,indices=[lo,hi],
                          addresses=hi-lo,first=x,last=z,step=lane["step"]))
        front[r]=hi
    after=(offset+COUNT)%8
    return dict(phase=9,key=[1,17],block=33,degree=old.DEGREE,pinned_lane_order=order,
                slots=slots,carry_covered=f["covered_count"],carry_remaining=f["remaining_addresses"],
                previous_fold_sha256=PIN["fold.json"],previous_manifest_sha256=MANIFEST,
                next_cursor=dict(x_mod17=order[after],index=front[order[after]],round_robin_slot=after))


def authenticate(args):
    for name,sha in PIN.items():
        need(digest((args.round24/name).read_bytes())==sha,f"wrong round24 dependency {name}")
    old=SimpleNamespace(**run_path(str(args.round24/"round24.py")))
    state=old.authenticate(SimpleNamespace(prior=args.prior))
    kernel,base,a,m,b,_,product,_,p0=state
    need(old.COUNT==24 and old.DEGREE==8192 and old.CAP==384*1024**2
         and canonical(p0)==(args.round24/"plan.json").read_bytes(),"wrong sealed arithmetic configuration")
    paths=[args.round24/f"tile-{i:02d}.json" for i in range(24)]
    f=old.fold(paths,state)
    need(canonical(f)==(args.round24/"fold.json").read_bytes()
         and f["covered_count"]==2080374784 and f["remaining_addresses"]==8631454279
         and f["covered_gcd"]==1 and f["whole_branch_gcd"] is None,"wrong round24 cumulative fold")
    cursor=loads((args.round24/"cursor.json").read_bytes())
    need(cursor==dict(sealed_prefix=24,next_cursor=f["next_cursor"]),"wrong authenticated cursor")
    for path in paths:
        product=product*int(loads(path.read_bytes())["primary"]["product_hex"],16)%m
    need(gcd(product,m)==1 and digest(format(product,"x").encode())==f["covered_product_sha256"],
         "wrong round24 numeric product")
    measures=loads((args.round24/"measurements.json").read_bytes())
    need(len(measures["seals"])==24 and len(measures["evaluations"])==120 and
         measures["peak_engine_rss_kib"]==141316,"wrong measured carry-in")
    longest=max(r["elapsed_tile_seconds"] for r in measures["seals"])
    need(8< longest <12,"unexpected calibrated tile maximum")
    p=plan(old,b,f)
    # The existing driver accepts a verified state and schedule. Bind just the
    # new checkpoint constants in its fresh runtime, leaving all arithmetic,
    # exact checking, atomic sealing and lease logic in the pinned source.
    runtime=old.run_batch.__globals__
    need(old.fold.__globals__ is runtime and old.inspect.__globals__ is runtime,
         "unexpected checkpoint configuration")
    runtime.update(COUNT=COUNT,START_NS=START_NS,PRIOR={**old.PRIOR,"fold.json":PIN["fold.json"]})
    return old,(kernel,base,a,m,b,f,product,longest,p)


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=("plan","run","fold","cursor"))
    for n in ("prior","round24"):
        parser.add_argument("--"+n,type=lambda s:Path(s).resolve(),required=True)
    parser.add_argument("--binary",type=lambda s:Path(s).resolve())
    parser.add_argument("--out",type=Path)
    parser.add_argument("--receipts",type=Path,nargs="*",default=[])
    parser.add_argument("--lease",type=int,default=900)
    a=parser.parse_args()
    need(0<a.lease<=900,"lease exceeds 900 seconds")
    old,state=authenticate(a)
    if a.mode=="plan":
        emit(state[-1])
    elif a.mode=="run":
        old.run_batch(a,state)
    elif a.mode=="fold":
        emit(old.fold(a.receipts,state))
    else:
        prefix=old.verified_prefix(state,a.out)
        p=state[-1]
        emit(dict(sealed_prefix=prefix,next_cursor=p["slots"][prefix] if prefix<COUNT else p["next_cursor"]))
