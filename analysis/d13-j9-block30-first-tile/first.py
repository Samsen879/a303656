#!/usr/bin/env python3
"""Prove signed factor interval endpoints and check one block-30 tile."""
from argparse import ArgumentParser
from contextlib import redirect_stdout
from hashlib import sha256
from io import BytesIO, StringIO
from json import dumps, loads
from math import gcd
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace
from zipfile import ZipFile

CLOSE_PIN = "8d6427695172841801b5434a03e0bf87e6361d9dc7b45704b2888023c37372f2"
FOLD_PIN = "70b765d6cba439f8b32982845fe764e2158e32fd6ae733776a50d29a289141c7"
DEGREE = 16384
RETILE = DEGREE//2
SIZE = DEGREE**2
RETILE_SIZE = RETILE**2


def need(ok,message):
    if not ok:
        raise ValueError(message)


def digest(raw):
    return sha256(raw).hexdigest()


def authenticate(args):
    raw=args.close_zip.read_bytes()
    need(digest(raw)==CLOSE_PIN,"wrong block-31 closure bundle")
    with ZipFile(BytesIO(raw)) as archive:
        for name in ("close.py","fold.json",*(f"tile-{i}.json" for i in range(6))):
            need((args.close_dir/name).read_bytes()==archive.read(name),f"wrong closure file {name}")
    c31=SimpleNamespace(**run_path(str(args.close_dir/"close.py")))
    args.receipts=[args.close_dir/f"tile-{i}.json" for i in range(6)]
    memo=StringIO()
    with redirect_stdout(memo):
        c31.fold(args)
    encoded=memo.getvalue().encode()
    closed=loads(encoded)
    need(digest(encoded)==FOLD_PIN and encoded==(args.close_dir/"fold.json").read_bytes()
         and closed["coverage"]==[[0,4016943376]] and closed["whole_branch_gcd"]==1
         and closed["other_smaller_factor_blocks"]==[30,33],"unvalidated block-31 complete cover")
    prior=SimpleNamespace(**run_path(str(args.prior/"factor_min.py")))
    w=prior.w
    window,lanes,stocks=prior.prepared(args)
    bound,root,grids=prior.parameters(window)
    need(lanes.edges==((30,31),(31,33)) and grids[31]["count"]==closed["covered_count"],
         "unvalidated allocation edges")
    mask=digest(w.canonical(dict(tags=lanes.tags,starts=lanes.starts,edges=lanes.edges,blocks=lanes.blocks)))
    need(mask=="7e3454f18fd33f81c5f9fa5fcd6783d5b5019cdc278280d20ceaba22185d8349",
         "wrong original projection")
    return w,window,lanes,stocks,bound,root,grids,mask


def merge(a,m,b,n):
    g=gcd(m,n)
    if (b-a)%g:
        return None
    l=m//g*n
    return (a+m*((b-a)//g*pow(m//g,-1,n//g)%(n//g)))%l,l


def roundup(x,a,d):
    return a-((a-x)//d)*d


def rounddown(x,a,d):
    return a+((x-a)//d)*d


def endpoints(w,window,lanes,bound,root,grids):
    lower=window.a
    m=window.b
    upper=lower+(window.n-1)*m
    b31=grids[31]
    r,t=b31["residue"],b31["step"]
    y_min=b31["last"]+t
    need(b31["last"]<=root<y_min and y_min%t==r,"wrong cofactor floor")
    starts=set(lanes.starts)

    def projected(x,y):
        index,rem=divmod(x*y-lower,m)
        need(rem==0 and 0<=index<window.n,"invalid signed CRT control")
        return index%w.ALIGNED in starts

    profiles={}
    for i in (30,33):
        grid=grids[i]
        d=grid["step"]
        y_max=rounddown(upper//grid["first"],r,t)
        raw_min=max(bound,w.ceildiv(lower,y_max))
        x_min=roundup(raw_min,1,d)
        x_cap=rounddown(upper//y_min,1,d)
        need(grid["first"]<=x_min<=x_cap<=grid["last"],"empty or widened bound")

        # Certify the minimum with an actual phase-and-projection factor pair.
        z,period=merge(lower*pow(x_min,-1,m)%m,m,r,t)
        first_y=roundup(max(x_min+1,y_min,w.ceildiv(lower,x_min)),z,period)
        lower_witness=None
        for y in range(first_y,upper//x_min+1,period):
            if projected(x_min,y):
                lower_witness=y
                break
        need(lower_witness is not None,"minimum lacks a projected pair")

        # Process only cofactor columns that can improve the incumbent.
        # An increasing lower bound for y times (best + 1) certifies the stop.
        best=x_min
        best_y=lower_witness
        y=y_min
        columns=visits=incompatible=0
        while y*(best+1)<=upper:
            need(columns<16384,"endpoint search exceeded the bounded certificate")
            coset=merge(lower*pow(y,-1,m)%m,m,1,d)
            columns+=1
            if coset is None:
                incompatible+=1
            else:
                a,h=coset
                ceiling=min(y-1,upper//y)
                minimum=max(x_min,best+1,w.ceildiv(lower,y))
                for x in range(rounddown(ceiling,a,h),minimum-1,-h):
                    visits+=1
                    if projected(x,y):
                        best,best_y=x,y
                        break
            y+=t
        need(y*(best+1)>upper and best<=x_cap and best_y>=y_min
             and projected(best,best_y),"incorrect improving-column stop")
        profiles[str(i)]=dict(step=d,first=x_min,last=best,
            count=1+(best-x_min)//d,old_count=grid["count"],
            removed=(grid["last"]-best)//d,height_upper=x_cap,
            height_removed=(grid["last"]-x_cap)//d,
            cofactor_upper=y_max,lower_witness_y=lower_witness,
            upper_witness_y=best_y,cofactor_columns=columns,
            incompatible_columns=incompatible,improving_pairs_checked=visits,first_skipped_y=y)
    return dict(phase=9,key=[1,17],F=window.E,e_inclusive=[w.EL,w.EU],
        u_raw_inclusive=list(window.physical),u_signed_inclusive=[lower,upper],
        u_stride=m,u_residue=lower%m,block31_floor=y_min,
        block31_step=t,block31_residue=r,closed31_sha256=FOLD_PIN,
        factor_intervals=profiles,arithmetic_scope="signed height, factor congruences and aligned projection")


def tile_state(args):
    w,win,lanes,stock,bound,root,grids,mask=authenticate(args)
    b=endpoints(w,win,lanes,bound,root,grids)
    old=SimpleNamespace(**run_path(str(args.prev_dir/"tiles.py")))
    c=old.pin(args)
    need(c.MEMORY==384*1024**2 and stock[30].bit_length()==1351
         and DEGREE**2+DEGREE<bound,"unsafe block-30 calibration profile")
    return w,b,old,c,stock[30],mask


def header(bounds,modulus,mask):
    p=bounds["factor_intervals"]["30"]
    first,step=p["first"],p["step"]
    need(SIZE<=p["count"] and (first-1)%step==0,"tile extends beyond bound")
    return dict(block=30,phase=9,key=[1,17],indices=[0,SIZE],addresses=SIZE,
                first=first,last=first+(SIZE-1)*step,step=step,projection_sha256=mask,
                block30_sha256=digest(format(modulus,"x").encode()),
                bounds_sha256=digest(old_canonical_bounds(bounds)))


def old_canonical_bounds(bounds):
    return (dumps(bounds,sort_keys=True,separators=(",",":"))+"\n").encode()


def verify_tile(old,c,m,h,r):
    need(all(r[k]==v for k,v in h.items()),"tile scope differs")
    first,step=r["first"],r["step"]
    primary=old.checked_product(c,m,r["primary"],first,step,DEGREE)
    parts=r["quarters"]
    need([x["index_mod4"] for x in parts]==list(range(4)) and 4*RETILE_SIZE==SIZE,
         "retile does not partition original interval")
    product=1
    for j,part in enumerate(parts):
        need(first+j*step+4*step*(RETILE_SIZE-1)==first+(SIZE-4+j)*step,"retile endpoint differs")
        product=product*old.checked_product(c,m,part,first+j*step,4*step,RETILE)%m
    need(product==primary,"numeric retile and primary disagree")
    return primary


def run_tile(args):
    w,b,old,c,m,mask=tile_state(args)
    need(not args.out.exists() and not args.out.with_suffix(".unsealed.json").exists(),
         "refusing a second block-30 run on this tile")
    h=header(b,m,mask)
    r=dict(**h,quarters=[])
    first,step=h["first"],h["step"]
    print("Authenticated block-31 cover and both tighter factor intervals.",flush=True)
    main,metric=old.call(args,m,first,step,DEGREE)
    print(w.canonical(dict(mode="primary",gcd=main["gcd"],**metric)).decode(),end="",flush=True)
    r["primary"]=main
    if main["gcd"]!=1:
        old.seal(args.out.with_suffix(".unsealed.json"),r)
        print("Nonunit recorded. Stopping the batch.",flush=True)
        return
    for j in range(4):
        res,metric=old.call(args,m,first+j*step,4*step,RETILE)
        r["quarters"].append(dict(index_mod4=j,**res))
        print(w.canonical(dict(mode="quarter",index_mod4=j,gcd=res["gcd"],**metric)).decode(),end="",flush=True)
        if res["gcd"]!=1:
            old.seal(args.out.with_suffix(".unsealed.json"),r)
            print("Nonunit recorded. Stopping the batch.",flush=True)
            return
    verify_tile(old,c,m,h,r)
    old.seal(args.out,r)
    print(w.canonical(dict(receipt_sha256=digest(args.out.read_bytes()),gcd=main["gcd"],
                           product_sha256=main["product_sha256"])).decode(),end="",flush=True)


def report(args):
    w,b,old,c,m,mask=tile_state(args)
    if args.mode=="bounds":
        print(w.canonical(b).decode(),end="")
        return
    raw=args.out.read_bytes()
    r=loads(raw)
    need(raw==w.canonical(r),"noncanonical block-30 receipt")
    residue=verify_tile(old,c,m,header(b,m,mask),r)
    print(w.canonical(dict(covered=[r["indices"]],gcd=gcd(residue,m),receipt_sha256=digest(raw),
                            remaining_block30=[[SIZE,b["factor_intervals"]["30"]["count"]]],
                            remaining_block33=[[0,b["factor_intervals"]["33"]["count"]]],
                            signed_window_status="unresolved")).decode(),end="")


if __name__=="__main__":
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("mode",choices=("bounds","run","check"))
    for name in ("close-zip","close-dir","six","six-dir","previous","prev-dir",
                 "calibration","cal-dir","predecessor","prior","projection","stock-seal","out","binary"):
        parser.add_argument("--"+name,type=lambda s:Path(s).resolve())
    a=parser.parse_args()
    (run_tile if a.mode=="run" else report)(a)
