#!/usr/bin/env python3
"""Calibrate and replay a bounded block-30 factor prefix."""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from json import dumps, loads
from math import ceil, gcd
from pathlib import Path
from runpy import run_path
from subprocess import run
from sys import executable, stdin
from time import monotonic
from types import SimpleNamespace
from zipfile import ZipFile

FIRST_PIN="e6f061372be2547e951742863063ec7eb45ee120e5b1820943b9f1e1c602258e"
CAL_PIN="c86b8c4b9a2aed3179fb9b4cae81858c18f7309bb4b9a6e07445b086b6fa052c"
FRONTIER=268435456
END=68287915804
HIGH,LOW=32768,16384
MIB=1024**2
CAP=384*MIB
HERE=Path(__file__).resolve()


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(v):
    return (dumps(v,sort_keys=True,separators=(",",":"))+"\n").encode()


def memory(path):
    shapes,words,vm_kib,rss_kib=map(int,path.read_text().split())
    need(shapes==30 and words==2818091 and 0<rss_kib<=vm_kib and vm_kib*1024<CAP,
         "wrong memory-only control")
    # Both shift branches use fewer than 5*d retained vector elements.
    # Charge each an ABI header, four modulus-width limb arrays with
    # rounding, and allocator overhead.
    slots=5*HIGH+32
    limbs=(1351+63)//64+1
    objects=slots*(16+4*limbs*8+64)
    packed=8*words
    framework=48*MIB
    predicted=vm_kib*1024+objects+packed+framework
    return dict(shapes=shapes,packed_product_words=words,probe_vm_peak_kib=vm_kib,
                probe_rss_peak_kib=rss_kib,explicit_objects_bytes=objects,
                extra_packed_product_bytes=packed,framework_reserve_bytes=framework,
                predicted_bytes=predicted,cap_bytes=CAP,admitted=predicted<=CAP-16*MIB)


def preflight(args):
    raw=args.first_zip.read_bytes()
    need(digest(raw)==FIRST_PIN,"wrong authenticated first-tile ZIP")
    with ZipFile(BytesIO(raw)) as z:
        for name in ("first.py","bounds.json","tile.json","check.json","measurements.json"):
            need((args.first_dir/name).read_bytes()==z.read(name),f"wrong carry-in file {name}")
    first=SimpleNamespace(**run_path(str(args.first_dir/"first.py")))
    # The inherited verifier replaces its input receipt list with block-31
    # paths. Keep that adapter's namespace separate from this block-30 fold.
    w,b,old,c,m,mask=first.tile_state(SimpleNamespace(**vars(args)))
    braw=(args.first_dir/"bounds.json").read_bytes()
    need(canonical(b)==braw and b["factor_intervals"]["30"]["count"]==END
         and b["factor_intervals"]["30"]["last"]==373968203825665 and m.bit_length()==1351,
         "wrong tightened block-30 hull")
    traw=(args.first_dir/"tile.json").read_bytes()
    carry=loads(traw)
    cv=first.verify_tile(old,c,m,first.header(b,m,mask),carry)
    check=loads((args.first_dir/"check.json").read_bytes())
    need(carry["indices"]==[0,FRONTIER] and check["receipt_sha256"]==digest(traw)
         and check["remaining_block30"]==[[FRONTIER,END]] and gcd(cv,m)==check["gcd"]==1,
         "wrong authenticated carry-in unit")
    pre=memory(args.memory)
    need(c.MEMORY==CAP and HIGH**2+HIGH<296728550909,
         "wrong numeric resource or denominator contract")
    historic=loads((args.first_dir/"measurements.json").read_bytes())
    need(len(historic)==5 and 4.19<sum(r["engine_seconds"] for r in historic)<4.21,
         "bad calibrated small-degree timing")
    return old,c,m,b,mask,carry,cv,pre


def worker(args):
    raw=args.calibration.read_bytes()
    need(digest(raw)==CAL_PIN,"wrong worker source ZIP")
    with ZipFile(BytesIO(raw)) as z:
        for n in ("calibrate.py","progression_seams.cpp"):
            need((args.cal_dir/n).read_bytes()==z.read(n),"worker source differs")
    c=SimpleNamespace(**run_path(str(args.cal_dir/"calibrate.py")))
    p=loads(stdin.read())
    args.degree=p["degree"]
    need(args.degree in (HIGH,LOW,LOW//2) and p["modulus"].bit_length()==1351
         and args.binary.is_file() and c.MEMORY==CAP,"unauthorized worker profile")
    result,metric=c.engine(args,p["modulus"],p["first"],p["step"],args.degree**2)
    print(canonical(dict(result=result,metric=metric)).decode(),end="")


def evaluate(args,m,first,step,degree):
    cmd=[executable,"-IB",str(HERE),"worker","--calibration",str(args.calibration),
         "--cal-dir",str(args.cal_dir),"--binary",str(args.binary)]
    payload=canonical(dict(modulus=m,first=first,step=step,degree=degree))
    child=run(cmd,input=payload,capture_output=True,timeout=440)
    if child.returncode:
        raise RuntimeError(child.stderr.decode(errors="replace"))
    data=loads(child.stdout)
    return data["result"],data["metric"]


def geometry(bounds,degree,tile,start):
    need(degree in (HIGH,LOW) and type(tile) is int and 0<=tile<(4 if degree==HIGH else 2),
         "unapproved tile identifier")
    need((degree==HIGH and start==FRONTIER) or
         (degree==LOW and start in (FRONTIER,FRONTIER+HIGH**2)),"unapproved block-30 start")
    p=bounds["factor_intervals"]["30"]
    n=degree**2
    lo,hi=start+tile*n,start+(tile+1)*n
    d=p["step"]
    x,z=p["first"]+d*lo,p["first"]+d*(hi-1)
    need(hi<=END and d==5472 and x%5472==z%5472==1 and z<=p["last"],
         "displaced block-30 term interval")
    return dict(tile=tile,degree=degree,start=start,indices=[lo,hi],
                addresses=n,first=x,last=z,step=d)


def header(bounds,m,mask,carry,degree,tile,start):
    return dict(**geometry(bounds,degree,tile,start),block=30,phase=9,key=[1,17],
                projection_sha256=mask,block30_sha256=digest(format(m,"x").encode()),
                prior_source_sha256=FIRST_PIN,bounds_sha256=digest(canonical(bounds)),
                carry_gcd=carry["primary"]["gcd"])


def verify(old,c,m,bounds,mask,carry,r):
    h=header(bounds,m,mask,carry,r["degree"],r["tile"],r["start"])
    need(all(r[k]==v for k,v in h.items()),"bad seal interval or identity")
    d=h["degree"]
    x,step=h["first"],h["step"]
    primary=old.checked_product(c,m,r["primary"],x,step,d)
    parts=r["quarters"]
    need([p["index_mod4"] for p in parts]==list(range(4)) and 4*(d//2)**2==d*d,
         "incomplete class partition")
    product=1
    for i,p in enumerate(parts):
        need(x+step*(i+4*((d//2)**2-1))==x+step*(d*d-4+i),"class endpoints differ")
        product=product*old.checked_product(c,m,p,x+i*step,4*step,d//2)%m
    need(primary==product,"complete retile differs")
    return primary


def execute(args,state,degree,start,tiles,began,upper_tile_wall):
    old,c,m,b,mask,carry,_,_=state
    for tile in range(tiles):
        if args.lease-(monotonic()-began)<max(45,ceil(3*upper_tile_wall))+30:
            print("Admission declined next tile. Completed seals retained.",flush=True)
            return
        begin=monotonic()
        h=header(b,m,mask,carry,degree,tile,start)
        r=dict(**h,quarters=[])
        path=args.out/f"tile-{degree}-{tile}.json"
        first,step=h["first"],h["step"]
        try:
            primary,metric=evaluate(args,m,first,step,degree)
        except RuntimeError as error:
            print(f"Unsealed numeric failure at degree {degree}, tile {tile}: {error}",flush=True)
            # A failed attempted high interval is kept disjoint from either
            # fallback interval. Unexpected worker failures halt for review.
            if tile==0 and degree==HIGH and "unsealed engine exit -6" in str(error):
                execute(args,state,LOW,FRONTIER+HIGH**2,2,began,upper_tile_wall)
                return
            raise
        print(canonical(dict(degree=degree,tile=tile,mode="primary",gcd=primary["gcd"],
                             **metric)).decode(),end="",flush=True)
        r["primary"]=primary
        if primary["gcd"]!=1:
            old.seal(path.with_suffix(".unsealed.json"),r)
            print("Nonunit preserved. Stopping.",flush=True)
            return
        peak=metric["engine_peak_rss_kib"]
        for i in range(4):
            part,metric=evaluate(args,m,first+i*step,4*step,degree//2)
            r["quarters"].append(dict(index_mod4=i,**part))
            peak=max(peak,metric["engine_peak_rss_kib"])
            print(canonical(dict(degree=degree,tile=tile,mode="quarter",index_mod4=i,
                                 gcd=part["gcd"],**metric)).decode(),end="",flush=True)
            if part["gcd"]!=1:
                old.seal(path.with_suffix(".unsealed.json"),r)
                print("Nonunit preserved. Stopping.",flush=True)
                return
        verify(old,c,m,b,mask,carry,r)
        old.seal(path,r)
        elapsed=monotonic()-begin
        print(canonical(dict(degree=degree,tile=tile,elapsed_tile_seconds=elapsed,
                             receipt_sha256=digest(path.read_bytes()),
                             product_sha256=primary["product_sha256"])).decode(),end="",flush=True)
        upper_tile_wall=max(upper_tile_wall,elapsed)
        if peak>300*1024 or elapsed>45:
            print("Serial continuation stopped at measured headroom threshold.",flush=True)
            return


def run_tiles(args):
    begin=monotonic()
    state=preflight(args)
    pre=state[-1]
    need(not any(args.out.glob("tile-*.json")),"refusing to repeat a sealed or unsealed tile")
    print(canonical(dict(memory=pre)).decode(),end="",flush=True)
    if pre["admitted"]:
        execute(args,state,HIGH,FRONTIER,4,begin,14.0)
    else:
        execute(args,state,LOW,FRONTIER,2,begin,8.0)


def fold(args):
    old,c,m,b,mask,carry,product,pre=preflight(args)
    if args.mode=="plan":
        print(canonical(pre).decode(),end="")
        return
    intervals=[carry["indices"]]
    pins={}
    degrees=set()
    for p in args.receipts:
        raw=p.read_bytes()
        r=loads(raw)
        name=str(r["tile"])
        need(canonical(r)==raw and name not in pins,"duplicate or noncanonical tile")
        product=product*verify(old,c,m,b,mask,carry,r)%m
        intervals.append(r["indices"])
        pins[name]=digest(raw)
        degrees.add(r["degree"])
    need(len(degrees)<=1,"overlapping degree alternatives cannot be folded")
    merged=[]
    gaps=[]
    cursor=0
    for lo,hi in sorted(intervals):
        need(cursor<=lo<hi<=END,"overlapping or invalid coverage")
        if cursor<lo:
            gaps.append([cursor,lo])
        if merged and merged[-1][1]==lo:
            merged[-1][1]=hi
        else:
            merged.append([lo,hi])
        cursor=hi
    if cursor<END:
        gaps.append([cursor,END])
    need(bool(gaps) and gcd(product,m)==1,"incorrect bounded block-30 result")
    print(canonical(dict(phase=9,key=[1,17],block=30,coverage=merged,gaps=gaps,
                         covered_count=sum(hi-lo for lo,hi in merged),
                         covered_gcd=1,covered_product_sha256=digest(format(product,"x").encode()),
                         branch_gcd=None,signed_window_status="unresolved",tile_sha256=pins)).decode(),end="")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=("run","fold","plan","worker"))
    for n in ("close-zip","close-dir","six","six-dir","previous","prev-dir","calibration","cal-dir",
              "predecessor","prior","projection","stock-seal","first-zip","first-dir","out","binary","memory"):
        parser.add_argument("--"+n,type=lambda s:Path(s).resolve())
    parser.add_argument("--receipts",nargs="*",type=Path,default=[])
    parser.add_argument("--lease",type=int,default=900)
    args=parser.parse_args()
    need(0<args.lease<=900,"unsafe lease")
    {"run":run_tiles,"fold":fold,"plan":fold,"worker":worker}[args.mode](args)
