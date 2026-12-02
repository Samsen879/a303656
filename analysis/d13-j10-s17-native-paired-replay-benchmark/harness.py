#!/usr/bin/env python3
"""Bounded three-engine s=17 comparisons and a verified scan-only candidate."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from io import BytesIO
from math import gcd, prod
from pathlib import Path
from resource import RUSAGE_CHILDREN, RUSAGE_SELF, getrusage
from subprocess import run
from types import SimpleNamespace
from zipfile import ZipFile
import runpy
import struct
from time import perf_counter_ns

derive=runpy.run_path(str(Path(__file__).with_name("derive_six_scan.py")))["derive"]

ARCHIVE="68c2ab5b9cb0cdf1b19d8a81eb0f065bf63fe48533468eac4905866eb5885340"
DRIVER="c4b4a4d11b7a31dcb13ac1b17caa65e47a5d7118074c43c883dc8665749ede6f"
PUBLIC_DRIVER="f91038147bd12b4572702e46295c0fc56b6b30eb2748db94cd8c148fa0ec7d6a"
RANK="0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52"
SIX="9d284cbc06bb26ad5a3cf89473605b6a442bced7b6f3a24c32ae48ceca3479d6"
PINS={
    "previous": "6e300cbd144a01a8bc6991086776aaac6d9b2fd3aea394760436f7d4273da6bf",
    "legacy_source": "f882f65610fe05f9fffa3a17b6dcb2bb88fbf1bbe6b1532baf635d117c5a2608",
    "packed_source": "3450173ca69e7abf0540b755894f055c9e1db3ea558735df027b8d24eaaad50f",
    "band_source": "95bda0fb96ec5d267a90582b3561256a52797f7090561911ea5e0536d079247c",
    "six_source": SIX,
}
SAMPLES=(0,1,137,617,987,1234,1679,1852,2311,2467,2468)
# Eight full clips, plus two full clips and the literal final clip.
GROUPS=(SAMPLES[:8],SAMPLES[8:])
ENGINES=("packed","six","eight","six_scan")
STOP=b"\xff"*8+b"\x00"
WORD=323323
CLIP_LIMIT=1<<32

def sha(data):
    return sha256(data).hexdigest()

def micros(start):
    return (perf_counter_ns()-start)//1000

def inputs(a):
    assert sha(a.driver.read_bytes())==(PUBLIC_DRIVER if a.archive.is_dir() else DRIVER)
    assert not a.archive.is_file() or sha(a.archive.read_bytes())==ARCHIVE
    for k,digest in PINS.items():
        assert sha(getattr(a,k).read_bytes())==digest
    assert a.six_scan_source.read_bytes()==derive(a.six_source.read_bytes())
    d=runpy.run_path(str(a.driver))
    base,source,budget=d["frozen"](a)
    if a.archive.is_dir():
        raw=(a.archive/"exact.json").read_bytes()
    else:
        with ZipFile(a.archive) as z:
            raw=z.read("exact.json")
    assert sha(raw)==RANK
    rank=d["read_raw"](raw)
    prior=d["read_raw"](a.previous.read_bytes())
    assert [(w["key"],w["gcd"],w["status"]) for w in prior["whole_windows"]]==[([193,1],"1","excluded")]
    rows=[w for w in rank["windows"] if w["key"] in ([17,1],[17,17])]
    assert [w["key"] for w in rows]==[[17,1],[17,17]]
    assert all(w["clips"]==2469 and w["cover"]["blocks"]==[31] for w in rows)
    plan=dict(phase=10,kind="bounded s17 sample only",rank_sha256=RANK,stock_blocks=base["stock_blocks"],
              engine_source_sha256=PINS|{"six_scan_source":sha(a.six_scan_source.read_bytes())},
              anchors=base["anchors"],literal_control=base["literal_control"],rows=rows,
              samples=list(SAMPLES),batches=list(map(list,GROUPS)))
    return d,plan,source,budget

def normalize_atoms(atoms,M):
    assert all(0<t<64 and n>0 and 0<=p<M for t,(n,p) in atoms.items())
    return [[t,n,format(p,"x")] for t,(n,p) in sorted(atoms.items())]

def quotient_frames(raw,engine,count):
    """Strictly parse the multi-job native stream and its numerical atom footer."""
    name={"six":b"J ","eight":b"K ","six_scan":b"X "}[engine]
    frames=[]
    here=0
    for i in range(count):
        marker=raw.index(b"BIN\n",here)
        head=raw[here:marker].splitlines()
        assert head
        assert any(l.startswith(name+str(i).encode()+b" ") for l in head)
        begin=marker+4
        end=raw.index(STOP,begin)
        payload=raw[begin:end]
        assert len(payload)%9==0
        here=end+len(STOP)
        next_job=raw.find(b"\n"+name,here)
        last=len(raw) if next_job<0 else next_job+1
        footer=raw[here:last].splitlines()
        assert footer and footer[0].startswith(b"R ")
        info=tuple(map(int,footer[0].split()[1:]))
        atoms={}
        for line in footer[1:]:
            a,t,n,p=line.split()
            assert a==b"A" and int(t) not in atoms
            atoms[int(t)]=(int(n),int(p,16))
        assert len(payload)//9==sum(n for n,_ in atoms.values())
        frames.append((payload,atoms,info,[x.decode().split() for x in head]))
        here=last
    assert here==len(raw)
    return frames

def measured(command,request,engine,count):
    started=perf_counter_ns()
    proc=run([str(command.resolve())],input=request.encode(),capture_output=True,check=True)
    native=micros(started)
    started=perf_counter_ns()
    frames=quotient_frames(proc.stdout,engine,count)
    return frames,native,micros(started)

def setup_cost(a,helpers,k,g,job,ordered,M):
    h,lo,_,_=job
    req=k["request"]([(h,lo,lo,[])],ordered,g,False,M)
    packed=[]
    for _ in range(5):
        (raw,atoms,info,text),t=packed_call(a,helpers,g,h,(h,lo,lo,[]),M)
        assert not raw and not atoms and not text and info[:3]==(0,0,0)
        packed.append(t)
    observations={"packed":packed}
    for name in ("six","eight","six_scan"):
        query=req
        if name=="six_scan":
            # The scan-only engine accepts an empty, valid scan job.
            query=k["request"]([(h,lo,lo,[])],ordered,g,True,M)
        times=[]
        for _ in range(5):
            start=perf_counter_ns()
            p=run([str(getattr(a,name).resolve())],input=query.encode(),capture_output=True,check=True)
            times.append(micros(start))
            if name=="six_scan":
                (raw,atoms,info,head),=quotient_frames(p.stdout,name,1)
                assert (raw,atoms,info)==(b"",{},(6,0,0,0))
            else:
                assert b"BIN\n" not in p.stdout and p.stdout.splitlines()
        observations[name]=times
    return observations

def packed_call(a,helpers,g,h,j,M):
    _,lo,hi,starts=j
    q=helpers["clip_req"](g,h,lo,hi,starts,M)
    started=perf_counter_ns()
    raw,atoms,info,text,dt=g["binary_result"](a.packed.resolve(),q)
    assert not text
    return (raw,atoms,info,text),micros(started)

def independent_scalar(raw,h,j,expected):
    _,lo,hi,starts=j
    a,b,_=h["native"]
    gate=list(h["gates"].items())
    last={x%WORD:x-WORD for x in starts}
    counts=Counter()
    physical_sha=sha256()
    started=perf_counter_ns()
    for x,t in struct.iter_unpack("<QB",raw):
        lane=x%WORD
        assert lo<=x<=hi and last[lane]<x and t==h["tags"][x%323]
        last[lane]=x
        u=a+b*x
        assert all(u%p in allowed for p,allowed in gate)
        physical_sha.update(u.to_bytes(16,"little")+bytes((t,)))
        counts[t]+=1
    assert counts==Counter(expected)
    return physical_sha.hexdigest(),micros(started)

def compare_clip(a,d,h,helpers,k,g,row,clip,M):
    clip_index,u,e=d["endpoints"](row,clip)
    lo,hi=clip_index
    started=perf_counter_ns()
    j=k["job"](h,lo,hi,g)
    ordered=[(p,h["gates"][p]) for p in row["order"]]
    req=k["request"]([j],ordered,g,True,M)
    prefix=g["counts_in"](j[-1],hi+1,WORD)
    words=sum(1+((hi-x)//WORD)//256 for x in j[-1])
    assert 0<prefix<=CLIP_LIMIT
    prepare=micros(started)
    frames={}
    times={}
    # Rotate the order across samples to distribute first-run effects.
    rotation=(SAMPLES.index(clip)+int(row["key"][1]==17))%len(ENGINES)
    for name in ENGINES[rotation:]+ENGINES[:rotation]:
        if name=="packed":
            frames[name],times[name]=packed_call(a,helpers,g,h,j,M)
        else:
            (one,),t,parse=measured(getattr(a,name),req,name,1)
            frames[name]=one
            times[name]=t+parse
    packed,ap,ip,_=frames["packed"]
    six,asix,isix,ts=frames["six"]
    eight,ae,ie,te=frames["eight"]
    fast,af,iff,tf=frames["six_scan"]
    assert packed==six==eight==fast and ap==asix==ae==af
    shape,[(v,work,by_mask)]=helpers["output_meta"](te)
    shape6,[(v6,work6,by_mask6)]=helpers["ref_rank"](k,ts)
    assert shape==row["shape"] and v==v6 and by_mask==by_mask6
    assert v[0]==prefix and ip[:3]==(prefix,words,v[3])
    assert ie[:3]==(8,v[3],v[3]) and isix==iff==(6,v[2],v[3],0)
    assert tf==[ts[0],["X","0",str(prefix)]] and len(packed)==9*v[3]
    counts={t:f[3] for t,f in by_mask.items() if f[3]}
    assert counts=={t:n for t,(n,_) in ap.items()}
    phys,scalar=independent_scalar(packed,h,j,counts)
    atoms=normalize_atoms(ap,M)
    product=prod(v[1] for v in ap.values())%M
    rec=dict(key=row["key"],clip=clip,index=clip_index,u=u,e=e,cover=row["cover"]["blocks"],
             visits=v,packed_words=words,eight_work=work,six_work=work6,
             terminal=len(packed)//9,stream_sha256=sha(packed),physical_u_tag_sha256=phys,
             atoms=atoms,product=format(product,"x"),sample_gcd=format(gcd(product,M),"x"))
    return rec,dict(prepare_us=prepare,engine_us=times,packed_inner_scan_us=ip[3],scalar_and_physical_hash_us=scalar),j,packed

def batch_check(a,k,g,row,jobs,receipts,references,M):
    ordered=[(p,jobs[0][0]["gates"][p]) for p in row["order"]]
    started=perf_counter_ns()
    request=k["request"](jobs,ordered,g,True,M)
    result={"request_us":micros(started)}
    for engine in ("six","eight","six_scan"):
        frames,wall,parse=measured(getattr(a,engine),request,engine,len(jobs))
        for (raw,atoms,info,head),r,want in zip(frames,receipts,references,strict=True):
            assert raw==want and sha(raw)==r["stream_sha256"] and normalize_atoms(atoms,M)==r["atoms"]
            v=r["visits"]
            assert info[:3]==((8,v[3],v[3]) if engine=="eight" else (6,v[2],v[3]))
        result[engine]=dict(native_us=wall,parse_us=parse)
    return result

def experiment(a,d,plan,source,budget):
    begin=perf_counter_ns()
    helpers,k,g,products,blocks=d["native"](a,plan,source,budget)
    setup_native=micros(begin)
    rows={(w["s"],w["phase"]):w for w in g["windows"]}
    out=[]; metrics=[]
    for row in plan["rows"]:
        key=tuple(row["key"])
        t=perf_counter_ns()
        h=d["row_model"](g,k,rows[key],row,products)
        prepare_row=micros(t)
        M=products[tuple(row["cover"]["blocks"])]
        assert M.bit_length()==3635
        by={}; time_by={}; jobs={}; references={}
        for clip in SAMPLES:
            by[clip],time_by[clip],jobs[clip],references[clip]=compare_clip(a,d,h,helpers,k,g,row,clip,M)
            print("SAMPLE",key,clip,by[clip]["terminal"],by[clip]["stream_sha256"],time_by[clip],flush=True)
        ordered=[(p,h["gates"][p]) for p in row["order"]]
        empty=setup_cost(a,helpers,k,g,jobs[0],ordered,M)
        batches=[]
        for group in GROUPS:
            el=[by[i] for i in group]
            b=batch_check(a,k,g,row,[jobs[i] for i in group],el,[references[i] for i in group],M)
            batches.append(dict(clips=list(group),total_terminal=sum(x["terminal"] for x in el),engine_us=b))
        out.extend(by.values())
        metrics.append(dict(key=row["key"],prepare_row_us=prepare_row,clips=time_by,
                            empty_request_us=empty,batches=batches))
    rss=[getrusage(which).ru_maxrss for which in (RUSAGE_SELF,RUSAGE_CHILDREN)]
    assert sum(rss)<=512*1024
    data=dict(plan_sha256=d["digest"](d["canonical"](plan)),samples=out,stock=blocks,
              status="sample_only",whole_gcd=None)
    live=dict(native_setup_us=setup_native,signs=metrics,rss_kib=rss,
              aggregate_address_space_cap_mib=448,total_us=micros(begin))
    d["immutable"](a.out/"exact.json",d["canonical"](data))
    d["immutable"](a.out/"metrics.json",d["canonical"](live))
    print("COMPLETE_SAMPLE",len(out),sum(r["terminal"] for r in out),sha(d["canonical"](data)),rss,flush=True)

def capture(a,d,plan,source,budget):
    """Persist the original packed bytes on exactly the already compared clips."""
    data=d["read_raw"]((a.out/"exact.json").read_bytes())
    assert data["plan_sha256"]==sha(d["canonical"](plan)) and data["whole_gcd"] is None
    refs={(tuple(x["key"]),x["clip"]):x for x in data["samples"]}
    assert len(refs)==len(plan["rows"])*len(SAMPLES)
    helpers,k,g,products,blocks=d["native"](a,plan,source,budget)
    assert blocks==data["stock"]
    actual={(w["s"],w["phase"]):w for w in g["windows"]}
    streams=a.out/"streams"
    streams.mkdir(exist_ok=True)
    for row in plan["rows"]:
        key=tuple(row["key"])
        h=d["row_model"](g,k,actual[key],row,products)
        M=products[tuple(row["cover"]["blocks"])]
        for clip in SAMPLES:
            r=refs[key,clip]
            index,u,e=d["endpoints"](row,clip)
            assert (index,u,e)==(r["index"],r["u"],r["e"])
            j=k["job"](h,*index,g)
            (raw,atoms,info,_),_=packed_call(a,helpers,g,h,j,M)
            assert sha(raw)==r["stream_sha256"] and normalize_atoms(atoms,M)==r["atoms"]
            assert info[:3]==(r["visits"][0],r["packed_words"],r["terminal"])
            d["immutable"](streams/f"17-{key[1]}-{clip:04d}.bin",raw)
    print("CAPTURED",len(refs),flush=True)

def main():
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("freeze","run","capture"))
    for name in ("archive","budget","driver","previous","out","antecedent","native-source",
                 "legacy","legacy-source","packed","packed-source","eight","band-source",
                 "six","six-source","six-scan","six-scan-source"):
        p.add_argument("--"+name,required=True,type=Path)
    a=p.parse_args()
    a.bands=a.eight
    d,plan,source,budget=inputs(a)
    if a.action=="freeze":
        a.out.mkdir(exist_ok=True)
        d["immutable"](a.out/"plan.json",d["canonical"](plan))
        print("FROZEN",sha(d["canonical"](plan)),SAMPLES,flush=True)
    else:
        assert (a.out/"plan.json").read_bytes()==d["canonical"](plan)
        (capture if a.action=="capture" else experiment)(a,d,plan,source,budget)

if __name__=="__main__":
    main()
