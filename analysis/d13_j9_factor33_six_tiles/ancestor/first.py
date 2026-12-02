#!/usr/bin/env python3
"""Exact block-33 CRT lane proof and one guarded calibration tile."""
from argparse import ArgumentParser
from hashlib import sha256
from itertools import product
from json import dumps, loads
from math import gcd, prod
from os import fsync
from pathlib import Path
from resource import RUSAGE_CHILDREN, getrusage
from subprocess import run
from sys import executable, stdin
from tempfile import NamedTemporaryFile
from time import monotonic

from public import check_eval

ROOT=Path(__file__).resolve().parent
D=8192
CAP=384*1024**2
PINS={
    "arithmetic.json":"92a27a16c98a890324fc1fb7537c0d8356c547b98771676234fa2436f32fffb0",
    "closed30.json":"0f96e242d239f9260adeeb20b594ff89efa262d5b597ccc5f29104e6dec55ce6",
    "closed31.json":"70b765d6cba439f8b32982845fe764e2158e32fd6ae733776a50d29a289141c7",
    "bounds.json":"3ae22285b41ccd1cd280a9a6d2657f60447c1a10f927375d51c738ca83cbd0ec",
    "progression_seams.cpp":"05195b57cbae3cf4d2556b9f56bae6c7cb83876806b9dac87335cd046f5b275f",
    "public.py":"18a06cccb94112da69a8a6cfdaf41b25c330db232541b54bdb69fef2cd921e6d",
}


def need(ok,msg):
    if not ok:
        raise ValueError(msg)


def sha(b):
    return sha256(b).hexdigest()


def canonical(d):
    return (dumps(d,sort_keys=True,separators=(",",":"))+"\n").encode()


def emit(d):
    print(canonical(d).decode(),end="",flush=True)


def read_pinned(name):
    data=(ROOT/name).read_bytes()
    need(sha(data)==PINS[name],f"wrong archived commitment: {name}")
    return data


def ceildiv(x,y):
    return -(-x//y)


def down(x,a,s):
    return a+s*((x-a)//s)


def up(x,a,s):
    return a+s*ceildiv(x-a,s)


def phi3(k):
    even,odd=[],[]
    for bits in product((0,1),repeat=4):
        exponent=k//prod(p for p,e in zip((2,3,17,19),bits) if e)
        (odd if sum(bits)%2 else even).append(3**exponent-1)
    z,r=divmod(prod(even),prod(odd))
    need(r==0,"cyclotomic formula was inexact")
    return z


def original_N():
    top,r=divmod(phi3(139536),5302369)
    need(r==0,"wrong top stock quotient")
    H=phi3(15504)*top
    n,r=divmod((3**69768+1)//2,H)
    need(r==0 and sha(format(n,"x").encode())==
         "fa8f9ee0dae26a17c0e307ac75f6db880ac882a061b18f7157208551755d7fa2",
         "wrong original integer dividend")
    return n


def scope():
    c30=loads(read_pinned("closed30.json"))
    c31=loads(read_pinned("closed31.json"))
    b=loads(read_pinned("bounds.json"))
    need(c30["key"]==c31["key"]==b["key"]==[1,17] and c30["phase"]==c31["phase"]==b["phase"]==9
         and c30["coverage"]==[[0,b["factor_intervals"]["30"]["count"]]]
         and c31["coverage"]==[[0,4016943376]]
         and c30["whole_branch_gcd"]==c31["whole_branch_gcd"]==1
         and c30["remaining_smaller_factor_blocks"]==[33],"closures do not leave precisely block 33")
    a=loads(read_pinned("arithmetic.json"))
    need(a["phase"]==9 and a["key"]==[1,17] and a["allocation_edges"]==[[30,31],[31,33]]
         and a["e_inclusive"]==b["e_inclusive"] and a["F"]==b["F"],"wrong signed phase commitment")
    m31,m33=int(a["stock31_hex"],16),int(a["stock33_hex"],16)
    need(sha(format(m31,"x").encode())==c31["block31_sha256"]
         and sha(format(m33,"x").encode())=="9bfb99d694adc527e22690d7d92ba50bd6cb4420497ca4741f76d8d117760878"
         and m33.bit_length()==4074,"wrong stock allocation")
    for order,stock in [(5168,m31),(8208,m33)]:
        need(pow(3,order,stock)==1 and all(gcd(pow(3,order//p,stock)-1,stock)==1
             for p in ([2,17,19] if order==5168 else [2,3,19])),
             "stock exact-order check failed")
    N=original_N()
    F=a["F"]
    need(gcd(m31,m33)==1 and gcd(F,m31*m33)==1 and N%(F*m31*m33)==0,
         "stock ownership or original division changed")
    L,S,length=a["u_native"]
    U=L+S*(length-1)
    need([L,U]==b["u_signed_inclusive"] and S==b["u_stride"]==32*3**19
         and L%S==b["u_residue"],"wrong u phase interval")
    co=b["block31_step"]
    y_l=b["block31_floor"]
    residue=b["block31_residue"]
    need(co==93024 and residue==56849 and co%17==co%19==0 and residue%17==residue%19==1,
         "wrong cofactor order residues")
    need(y_l%co==residue and L%27==5 and (L-y_l)%9==0,"wrong cofactor phase")
    offset=((L-y_l)//9*pow(co//9,-1,3))%3
    lo_y=y_l+co*offset
    step_y=3*co
    res_y=lo_y%step_y
    need(lo_y==373968869365265 and res_y==242897,"joint mod-27 cofactor floor changed")
    support=b["factor_intervals"]["33"]
    lo_x,hi_x,step=support["first"],support["last"],support["step"]
    need(step==16416 and step%19==step%27==0 and lo_x%step==hi_x%step==1
         and 1 in a["gates19"] and a["gates17"]==[2,3,4,5,12,13,14,15],"bad x gate data")
    stride=17*step
    lanes=[]
    for r in a["gates17"]:
        residue_x=1+step*((r-1)*pow(step,-1,17)%17)
        xmin=up(lo_x,residue_x,stride)
        ymax=down(U//xmin,res_y,step_y)
        xmin=up(max(xmin,ceildiv(L,ymax)),residue_x,stride)
        xmax=down(min(hi_x,U//lo_y),residue_x,stride)
        need(xmin<=xmax,"empty lane needs a different receipt")
        lanes.append(dict(x_mod17=r,residue=residue_x,step=stride,first=xmin,
                          last=xmax,count=1+(xmax-xmin)//stride,cofactor_upper=ymax))
    lanes.sort(key=lambda item:item["first"])
    total=sum(l["count"] for l in lanes)
    need(total==10711829063 and len({l["residue"] for l in lanes})==8,
         "CRT lane coverage differs")
    # Genuine original integral quotient control, distinct from j=9.
    e=6065816916062199861209125813070686788456503315399162885777
    k,r=divmod(N,e)
    need(N==e*k and r==0 and e%F==0 and e%32==17
         and b["e_inclusive"][0]<=e<=b["e_inclusive"][1] and (e//F-L)%S!=0,
         "wrong original integral quotient control")
    # The older arithmetic endpoint is a true projected pair and has a
    # nonintegral original quotient, which must remain a separate test.
    assertive_e=F*hi_x*support["upper_witness_y"]
    bad=N%assertive_e
    need(bad==3128941823761704900829025542636652524326679486433513566334,
         "wrong nonintegral endpoint control")
    report=dict(phase=9,key=[1,17],block=33,closed_smaller_factor_blocks=[30,31],
        u_signed_inclusive=[L,U],u_stride=S,F=F,e_inclusive=b["e_inclusive"],
        cofactor_lower=lo_y,cofactor_stride=step_y,cofactor_residue=res_y,
        old_hull_count=support["count"],lane_total=total,removed=support["count"]-total,lanes=lanes,
        original_N_sha256=sha(format(N,"x").encode()),
        exact_quotient_control=dict(e=e,k_sha256=sha(format(k,"x").encode()),signed_phase_pass=False),
        projected_nonintegral_control=dict(e=assertive_e,remainder=bad))
    return a,m33,report


def memory():
    shapes,words,vm,rss=map(int,(ROOT/"memory.txt").read_text().split())
    need(shapes==26 and words==2097280 and 0<rss<=vm,"wrong packed-shape probe")
    slots=5*D+32
    limbs=(4074+63)//64+1
    explicit=slots*(16+4*limbs*8+64)
    prediction=1024*vm+explicit+8*words+48*1024**2
    return dict(shapes=shapes,packed_product_words=words,probe_vm_peak_kib=vm,probe_rss_peak_kib=rss,
                explicit_bytes=explicit,predicted_bytes=prediction,cap_bytes=CAP,
                admitted=prediction<=CAP-16*1024**2)


def header(a,m,b):
    lane=b["lanes"][0]
    size=D**2
    x,s=lane["first"],lane["step"]
    need(lane["x_mod17"]==2 and size<=lane["count"] and x%17==2 and s==279072,
         "wrong tile shape")
    return dict(phase=9,key=[1,17],block=33,degree=D,x_mod17=2,indices=[0,size],addresses=size,
                first=x,last=x+s*(size-1),step=s,modulus_sha256=sha(format(m,"x").encode()),
                projection_sha256=a["projection_sha256"],scope_sha256=sha(canonical(b)))


def worker(args):
    q=loads(stdin.read())
    m,x,s,d=q["m"],q["x"],q["s"],q["d"]
    need(m.bit_length()==4074 and d in (8192,4096),"unapproved arithmetic shape")
    started=monotonic()
    p=run(["prlimit",f"--as={CAP}:{CAP}","--",str(args.binary.resolve())],
          input=f"{m} {x} {s} {d*d} {d}\n",capture_output=True,text=True,timeout=120)
    duration=monotonic()-started
    peak=getrusage(RUSAGE_CHILDREN).ru_maxrss
    need(p.returncode==0 and not p.stderr,f"numeric process failed: {p.returncode}, {peak} KiB, {p.stderr!r}")
    lines=p.stdout.splitlines()
    need(len(lines)>=3,"incomplete numeric output")
    tag,n,degree,groups,tail,g,h=lines[-1].split()
    need((tag,int(n),int(degree),int(groups),int(tail))==("END",d*d,d,d,0),"wrong parsed shape")
    g,val=int(g),int(h,16)
    need(0<=val<m and gcd(val,m)==g,"wrong actual gcd")
    hits=[]
    for line in lines[2:-1]:
        tag,i,f=line.split()
        i,f=int(i),int(f)
        need(tag=="HIT" and 0<=i<d*d and gcd(x+s*i,m)==f>1,"false nonunit hit")
        hits.append([i,f])
    need(bool(hits)==(g!=1) and len({i for i,_ in hits})==len(hits),"missing or repeated hit")
    seams=[]
    for line,(lo,hi) in zip(lines[:2],((0,d),(d*d-d,d*d))):
        tag,u,v,residue=line.split()
        need((tag,int(u),int(v))==("SEAM",lo,hi),"wrong seam segments")
        seams.append(dict(indices=[lo,hi],first=x+s*lo,last=x+s*(hi-1),
                          product_sha256=sha(residue.encode())))
    value=dict(groups=d,tail=0,gcd=g,hits=hits,seams=seams,product_hex=h,product_sha256=sha(h.encode()))
    if g==1:
        check_eval(m,x,s,d,value,None)
    emit(dict(result=value,engine_seconds=duration,engine_peak_rss_kib=peak,cap_bytes=CAP))


def evaluate(args,m,x,s,d):
    command=[executable,"-B",str(ROOT/"first.py"),"worker","--binary",str(args.binary)]
    p=run(command,input=canonical(dict(m=m,x=x,s=s,d=d)),capture_output=True,timeout=130)
    need(p.returncode==0,p.stderr.decode(errors="replace"))
    return loads(p.stdout)


def inspect(a,m,b,r,binary=None):
    h=header(a,m,b)
    need(all(r[k]==v for k,v in h.items()),"wrong sealed tile identity")
    x,s=h["first"],h["step"]
    primary=check_eval(m,x,s,D,r["primary"],binary)
    q=r["quarters"]
    need([v["index_mod4"] for v in q]==list(range(4)) and 4*(D//2)**2==D**2,"incorrect retile support")
    value=prod(check_eval(m,x+j*s,4*s,D//2,v,binary) for j,v in enumerate(q))%m
    need(value==primary,"complete retile product differs")
    return value


def save(path,r):
    with NamedTemporaryFile(dir=path.parent,prefix=".unsealed-",delete=False) as f:
        temp=Path(f.name)
        f.write(canonical(r))
        f.flush()
        fsync(f.fileno())
    try:
        path.hardlink_to(temp)
    finally:
        temp.unlink()


def main(args):
    if args.mode=="worker":
        worker(args)
        return
    read_pinned("public.py")
    read_pinned("progression_seams.cpp")
    a,m,b=scope()
    if args.mode=="scope":
        emit(b)
    elif args.mode=="plan":
        emit(memory())
    elif args.mode=="verify":
        raw=args.out.read_bytes()
        record=loads(raw)
        need(raw==canonical(record),"receipt is not canonical")
        val=inspect(a,m,b,record,args.binary)
        emit(dict(covered_lane_mod17=2,covered=[record["indices"]],gcd=gcd(val,m),
                  receipt_sha256=sha(raw),whole_branch_gcd=None,signed_window_status="unresolved"))
    else:
        check=memory()
        emit(check)
        need(check["admitted"] and not args.out.exists()
             and not args.out.with_suffix(".unsealed.json").exists(),"unsafe or duplicate tile")
        h=header(a,m,b)
        record=dict(**h,quarters=[])
        for j in range(-1,4):
            x,s,d=(h["first"],h["step"],D) if j<0 else (h["first"]+j*h["step"],4*h["step"],D//2)
            data=evaluate(args,m,x,s,d)
            r=data.pop("result")
            emit(dict(role="primary" if j<0 else str(j),degree=d,gcd=r["gcd"],**data))
            if j<0:
                record["primary"]=r
            else:
                record["quarters"].append(dict(index_mod4=j,**r))
            if r["gcd"]!=1:
                save(args.out.with_suffix(".unsealed.json"),record)
                emit(dict(stop="nonunit",factors=[dict(term=x+i*s,gcd=f) for i,f in r["hits"]]))
                return
        inspect(a,m,b,record)
        save(args.out,record)
        emit(dict(receipt_sha256=sha(args.out.read_bytes()),product_sha256=record["primary"]["product_sha256"],gcd=1))


if __name__=="__main__":
    p=ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=("scope","plan","verify","run","worker"))
    p.add_argument("--binary",type=Path)
    p.add_argument("--out",type=Path)
    main(p.parse_args())
