#!/usr/bin/env python3
"""Frozen j=10 initial batch, independent packed controls and exact merge."""
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from io import BytesIO
from json import dumps, loads
from math import gcd, prod
import os
from pathlib import Path
import resource
import struct
import sys
from tempfile import NamedTemporaryFile
from time import perf_counter
from zipfile import ZipFile

ANCESTRY="68c2ab5b9cb0cdf1b19d8a81eb0f065bf63fe48533468eac4905866eb5885340"
RANK="0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52"
JOBS="59439862d95f39e6acee34dd1c8988108fba8bb2756aec22913a934b9bd9e164"
PACKED="3450173ca69e7abf0540b755894f055c9e1db3ea558735df027b8d24eaaad50f"
BANDS="95bda0fb96ec5d267a90582b3561256a52797f7090561911ea5e0536d079247c"
F=44207255603145529268429377537
EL=6052340913597920775225260228174851431103096879347420921089
EU=6182504721181719864649965336131991909024182184542026695705
W=323323
MAX_WIDTH=1<<39
MAX_VISITS=1<<32
AS_CAP=224*1024**2
KEYS=((1326817,1),(1260097,1),(1260097,17),(1268081,1),(1268081,17),
      (693617,17),(443713,1),(149873,17))


def digest(x):
    return sha256(x).hexdigest()


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def read_raw(raw):
    obj=loads(raw)
    assert raw==canonical(obj)
    return obj


def immutable(path,raw):
    if path.exists():
        assert path.read_bytes()==raw
        return
    with NamedTemporaryFile(dir=path.parent,prefix=".pending-",delete=False) as f:
        t=Path(f.name)
        try:
            f.write(raw)
            f.flush()
            os.fsync(f.fileno())
            try:
                os.link(t,path)
            except FileExistsError:
                assert path.read_bytes()==raw
            fd=os.open(path.parent,os.O_DIRECTORY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
        finally:
            t.unlink(missing_ok=True)


def frozen(a):
    if a.archive.is_dir():
        assert a.budget.is_dir()
        ranked=(a.archive/"exact.json").read_bytes()
        jobs=(a.archive/"jobs.json").read_bytes()
        source=(a.archive/"verify_j10.py").read_bytes()
        expected_band=(a.archive/"band_worker.cpp").read_bytes()
        prior_raw=(a.budget/"exact.json").read_bytes()
        assert digest(source)=="56d4df0a60bed777d1215fdde910ee84981c8a15e6064a3f591ff33cb3b126cb"
        assert digest(prior_raw)=="5c5c56c0a47667ddd36ce32460e1443bd13d1fdfb87d5799c6b85bac73c1f7f2"
        budget_hash=None
    else:
        raw=a.archive.read_bytes()
        assert digest(raw)==ANCESTRY
        with ZipFile(BytesIO(raw)) as z:
            ranked=z.read("exact.json")
            jobs=z.read("jobs.json")
            source=z.read("verify_j10.py")
            budget=z.read("D13_fixed_U_qp3_j11_budget.zip")
            expected_band=z.read("band_worker.cpp")
        budget_hash=digest(budget)
        with ZipFile(BytesIO(budget)) as z:
            prior_raw=z.read("exact.json")
            nested=z.read("D13_fixed_U_qp3_j12_public_source.zip")
        with ZipFile(BytesIO(nested)) as z:
            assert digest(z.read("packed_binary.cpp"))==PACKED
    assert digest(expected_band)==BANDS
    assert digest(ranked)==RANK and digest(jobs)==JOBS
    e=read_raw(ranked)
    prior=read_raw(prior_raw)
    all_rows={tuple(r["key"]):r for r in e["windows"]}
    assert e["phase"]==10 and len(all_rows)==74
    assert len(KEYS)==len(set(KEYS)) and (1326817,17) not in KEYS
    plan_rows=[all_rows[key] for key in sorted(KEYS)]
    assert all(r["terminal"]>0 for r in plan_rows) and sum(r["clips"] for r in plan_rows)==9
    controls=[{"window":all_rows[key],"clips":[0,all_rows[key]["clips"]-1]}
              for key in ((1,1),(1,17))]
    plan=dict(phase=10,kind="initial packed plus quotient batch",rank_sha256=RANK,
              measured_jobs_sha256=JOBS,archive_sha256=ANCESTRY,
              engine_source_sha256={"packed":PACKED,"eight_bands":BANDS},
              stock_blocks=prior["residual_blocks"],anchors=e["anchors"],
              literal_control=e["literal_control"],whole_windows=plan_rows,reference_only=controls)
    return plan,source,budget_hash


def native(a,plan,source,budget_hash):
    setter=resource.setrlimit
    setter(resource.RLIMIT_AS,(AS_CAP,AS_CAP))

    def limit(kind,limits):
        if kind==resource.RLIMIT_AS:
            limits=tuple(min(v,AS_CAP) if v>=0 else AS_CAP for v in limits)
        setter(kind,limits)

    resource.setrlimit=limit
    if budget_hash is not None:
        assert digest(a.budget.read_bytes())==budget_hash
    assert digest(a.packed_source.read_bytes())==PACKED
    assert digest(a.band_source.read_bytes())==BANDS
    helpers={"__name__":"sealed_j10_helpers"}
    exec(compile(source,"<pinned j10 helpers>","exec"),helpers)
    argv=sys.argv
    try:
        # The inherited literal-norm control passes the legacy kernel as argv[2].
        sys.argv=[argv[0],str(a.native_source),str(Path(a.legacy).resolve())]
        a.wheel6=a.bands
        k,g,negative=helpers["native_setup"](a)
    finally:
        sys.argv=argv
    assert (g["PHASE"],g["F"],g["EL"],g["EU"],g["ALIGNED"])==(10,F,EL,EU,W)
    assert plan["literal_control"]==negative
    products=k["support_data"](g)
    blocks=[[i,format(m,"x")] for i,m in sorted(g["mods"].items())]
    validate_stocks(blocks,plan)
    return helpers,k,g,products,blocks


def validate_stocks(blocks,plan):
    assert len(blocks)==len(plan["stock_blocks"])==6
    values={}
    for (i,hex_m),(idx,_,width,sha) in zip(blocks,plan["stock_blocks"],strict=True):
        assert i==idx and digest(hex_m.encode())==sha
        m=int(hex_m,16)
        assert m.bit_length()==width and format(m,"x")==hex_m
        values[i]=m
    total=prod(values.values())
    assert total.bit_length()==35505 and all(gcd(m,total//m)==1 for m in values.values())
    return values


def endpoints(row,clip):
    a,b,n=row["native"]
    s,sign=row["key"]
    width=row["clip_width"]
    assert b==32*3**21 and 0<=clip<row["clips"]
    lo=clip*width
    hi=min(n-1,(clip+1)*width-1)
    assert 0<=lo<=hi<n and hi-lo<MAX_WIDTH
    f=F*s
    L,U=row["physical"]
    assert (L,U)==((EL+f-1)//f,EU//f)
    assert a-b<L<=a<=a+b*(n-1)<=U<a+b*n
    u=[a+b*x for x in (lo,hi)]
    e=[f*x for x in u]
    assert EL<=e[0]<=e[1]<=EU and {x%96 for x in e}=={sign}
    return [lo,hi],u,e


def scalar_packed_controls(a,g):
    out=[]
    for size in (1,2,63,64,65,127,128,129,191,192,193,255,256,257):
        step=323323
        lo=5*MAX_WIDTH+size
        start=lo+step-1
        stop=start+(size-1)*step
        hi=stop+(step-1 if size%2 else 0)
        # Test both a fully occupied lane and an independently masked
        # lane. The mask includes the first and last admissible indices.
        for primes in ([],[7,11,89]):
            allowed={p:{start%p,stop%p} for p in primes}
            A,B,M,tag=37,283,65537,32
            lines=[f"{lo} {hi} {step} 1 {len(primes)} 0",f"{A} {B} {M}",f"{start} {tag}"]
            lines.extend(f"{p} {len(S)} "+" ".join(map(str,sorted(S))) for p,S in allowed.items())
            stream,atoms,stats,meta,_=g["binary_result"](a.packed,"\n".join(lines)+"\n")
            expected=[x for x in range(start,hi+1,step) if all(x%p in s for p,s in allowed.items())]
            raw=b"".join(struct.pack("<QB",x,tag) for x in expected)
            residue=prod(A+B*x for x in expected)%M
            assert stream==raw and atoms=={tag:(len(expected),residue)} and not meta
            assert expected[0]==start and expected[-1]==stop
            assert stats[:3]==(size,(size+255)//256,len(expected))
            out.append([size,len(primes),len(expected),digest(stream),residue])
    return out


def row_model(g,k,actual,row,products):
    h=g["prepare"](actual)
    assert h["key"]==row["key"] and h["native"]==row["native"] and h["physical"]==row["physical"]
    assert h["after_prefix"]==row["visits"][0] and k["cover"](h,g,products)==row["cover"]
    return h


def calculate(a,plan_hash,row,clip,role,h,helpers,k,g,M):
    index,u,e=endpoints(row,clip)
    lo,hi=index
    j=k["job"](h,lo,hi,g)
    starts=j[-1]
    ordered=[(p,h["gates"][p]) for p in row["order"]]
    op=g["binary_result"]
    raw,A,ia,ma,tpacked=op(a.packed,helpers["clip_req"](g,h,lo,hi,starts,M))
    alt,B,ib,mb,tband=op(a.bands,k["request"]([j],ordered,g,True,M))
    assert raw==alt and A==B and not ma
    shape,[(v,_,by_mask)]=helpers["output_meta"](mb)
    prefix=g["counts_in"](starts,hi+1,W)
    words=sum(1+((hi-x)//W)//256 for x in starts)
    assert 0<prefix<=MAX_VISITS and shape==row["shape"]
    assert ia[:3]==(prefix,words,len(raw)//9) and ib[:3]==(8,len(raw)//9,len(raw)//9)
    assert v[0]==prefix and v[3]==len(raw)//9

    last={x%W:x-W for x in starts}
    ac=Counter()
    a0,b,_=row["native"]
    for x,t in struct.iter_unpack("<QB",raw):
        key=x%W
        assert lo<=x<=hi and last[key]<x and t==h["tags"][x%323]
        last[key]=x
        physical=a0+b*x
        assert all(physical%p in mask for p,mask in h["gates"].items())
        ac[t]+=1
    assert dict(ac)=={t:f[3] for t,f in by_mask.items() if f[3]}
    assert dict(ac)=={t:n for t,(n,_) in A.items()}
    gprod=prod(v for n,v in A.values())%M
    aa=[[t,n,format(v,"x")] for t,(n,v) in sorted(A.items())]
    ba=[[t,n,format(v,"x")] for t,(n,v) in sorted(B.items())]
    rec=dict(plan_sha256=plan_hash,role=role,key=row["key"],clip=clip,index=index,u=u,e=e,
             cover=row["cover"]["blocks"],modulus_bits=M.bit_length(),visits=v[:3]+[words],
             terminal=v[3],terminal_bytes=len(raw),stream_hashes=[digest(raw),digest(alt)],
             atom_hashes=[digest(canonical(aa)),digest(canonical(ba))],atoms=aa,
             product=format(gprod,"x"),gcd=format(gcd(gprod,M),"x"))
    return rec,[tpacked,tband]


def tag_name(role,key,i):
    return f"{role}-{key[0]}-{key[1]}-{i:05d}.json"


def declarations(plan):
    for row in plan["whole_windows"]:
        for i in range(row["clips"]):
            yield row,i,"whole"
    for role in plan["reference_only"]:
        for i in role["clips"]:
            yield role["window"],i,"control"


def hash_string(s):
    return len(s)==64 and all(c in "0123456789abcdef" for c in s)


def verify_record(f,plan_hash,row,i,role,stock):
    raw=f.read_bytes()
    box=read_raw(raw)
    r=box["receipt"]
    assert box["sha256"]==digest(canonical(r)) and r["plan_sha256"]==plan_hash
    assert r["key"]==row["key"] and r["clip"]==i and r["role"]==role
    assert [r["index"],r["u"],r["e"]]==list(endpoints(row,i))
    assert row["cover"]["blocks"]==r["cover"]
    M=prod(stock[j] for j in r["cover"])
    assert r["modulus_bits"]==M.bit_length()
    a,b=r["stream_hashes"]
    assert a==b and hash_string(a) and r["terminal_bytes"]==9*r["terminal"]
    assert r["atom_hashes"]==[digest(canonical(r["atoms"]))]*2
    atoms={}
    for t,n,x in r["atoms"]:
        p=int(x,16)
        assert 0<t<64 and n>0 and 0<=p<M and format(p,"x")==x and t not in atoms
        atoms[t]=(n,p)
    assert r["terminal"]==sum(n for n,_ in atoms.values())
    p=prod(v for _,v in atoms.values())%M
    assert r["product"]==format(p,"x") and r["gcd"]==format(gcd(p,M),"x")
    return r,atoms,p,M,digest(raw)


def fold(a,plan):
    stored=(a.out/"plan.json").read_bytes()
    assert stored==canonical(plan)
    psha=digest(stored)
    stock=validate_stocks(read_raw((a.out/"stocks.json").read_bytes()),plan)
    readings={}
    expected_names=set()
    controls=[]
    for row,i,role in declarations(plan):
        stem=tag_name(role,row["key"],i)
        expected_names.add(stem)
        f=a.out/"spool"/stem
        if f.is_file():
            v=verify_record(f,psha,row,i,role,stock)
            if role=="control":
                r,_,_,_,pin=v
                controls.append(dict(key=r["key"],clip=i,index=r["index"],e=r["e"],
                    terminal=r["terminal"],stream_sha256=r["stream_hashes"][0],receipt_sha256=pin))
            else:
                readings.setdefault(tuple(row["key"]),{})[i]=v
    assert {p.name for p in (a.out/"spool").glob("*.json")}<=expected_names
    whole=[]
    for row in plan["whole_windows"]:
        seen=readings.get(tuple(row["key"]),{})
        missing=[i for i in range(row["clips"]) if i not in seen]
        short=dict(key=row["key"],clips=len(seen),expected_clips=row["clips"],missing=missing)
        if missing:
            whole.append(dict(short,status="open",gcd=None))
            continue
        counts,products=Counter(),{}
        visits=[0]*4
        capture=[]
        first=0
        last_u=last_e=None
        ustep=row["native"][1]
        estep=F*row["key"][0]*ustep
        independent=1
        M=prod(stock[i] for i in row["cover"]["blocks"])
        for i in range(row["clips"]):
            r,atoms,p,mod,pin=seen[i]
            assert mod==M and r["index"][0]==first
            first=r["index"][1]+1
            if last_u is not None:
                assert r["u"][0]==last_u+ustep and r["e"][0]==last_e+estep
            last_u,last_e=r["u"][1],r["e"][1]
            independent=independent*p%M
            for t,(n,v) in atoms.items():
                counts[t]+=n
                products[t]=products.get(t,1)*v%M
            visits=[j+k for j,k in zip(visits,r["visits"],strict=True)]
            capture.append([i,pin,r["stream_hashes"][0]])
        terminal=sum(counts.values())
        assert first==row["native"][2] and visits==row["visits"] and terminal==row["terminal"]
        assert dict(counts)=={t:n for t,_,_,_,n in row["masks"] if n}
        assert independent==prod(products.values())%M
        d=gcd(independent,M)
        whole.append(dict(short,status="excluded" if d==1 else "nonunit_requires_localization",
            gcd=format(d,"x"),cover=row["cover"]["blocks"],modulus_bits=M.bit_length(),
            terminal=terminal,visits=visits,product=format(independent,"x"),
            atom_counts=sorted([t,n] for t,n in counts.items()),
            e_bounds=[F*row["key"][0]*row["native"][0],last_e],
            clip_commitment_sha256=digest(canonical(capture))))
    result=dict(phase=10,plan_sha256=psha,whole_windows=whole,reference_only=controls,
                whole_excluded=sum(x["status"]=="excluded" for x in whole))
    immutable(a.out/"result.json",canonical(result))
    print("J10_INITIAL_FOLD",digest(canonical(result)),result["whole_excluded"],
          [(r["key"],r["clips"],r.get("terminal"),r["gcd"]) for r in whole],
          [(z["key"],z["clip"],z["terminal"]) for z in controls],flush=True)


def run(a,plan,source,budget_hash):
    begin=perf_counter()
    raw=(a.out/"plan.json").read_bytes()
    assert raw==canonical(plan)
    psha=digest(raw)
    helpers,k,g,products,blocks=native(a,plan,source,budget_hash)
    immutable(a.out/"stocks.json",canonical(blocks))
    scalar=scalar_packed_controls(a,g)
    immutable(a.out/"packed_scalar_controls.json",canonical(scalar))
    l={(r["s"],r["phase"]):r for r in g["windows"]}
    live={}
    seconds=[0.0,0.0]
    a.out.joinpath("spool").mkdir(exist_ok=True)
    for row,i,role in declarations(plan):
        if perf_counter()-begin>660:
            break
        key=tuple(row["key"])
        if key not in live:
            live[key]=row_model(g,k,l[key],row,products)
        M=products[tuple(row["cover"]["blocks"])]
        r,dt=calculate(a,psha,row,i,role,live[key],helpers,k,g,M)
        box=dict(receipt=r,sha256=digest(canonical(r)))
        immutable(a.out/"spool"/tag_name(role,key,i),canonical(box))
        seconds=[x+y for x,y in zip(seconds,dt,strict=True)]
        print("J10_INITIAL_CLIP",role,list(key),i,r["terminal"],r["gcd"],box["sha256"],flush=True)
    rss=[resource.getrusage(who).ru_maxrss for who in (resource.RUSAGE_SELF,resource.RUSAGE_CHILDREN)]
    assert sum(rss)<=512*1024
    m=dict(wall_seconds=perf_counter()-begin,engine_seconds=seconds,peak_kib=rss,
           combined_address_space_cap_mib=448,packed_scalar_controls=len(scalar))
    immutable(a.out/"metrics.json",canonical(m))
    fold(a,plan)
    print("J10_INITIAL_METRICS",m,flush=True)


def main():
    assert __debug__
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("action",choices=("freeze","run","fold"))
    ap.add_argument("--archive",required=True,type=Path)
    ap.add_argument("--out",required=True,type=Path)
    for name in ("native-source","packed-source","band-source","budget","antecedent"):
        ap.add_argument("--"+name,type=Path)
    for name in ("legacy","packed","bands"):
        ap.add_argument("--"+name)
    a=ap.parse_args()
    plan,source,budget_hash=frozen(a)
    if a.action=="freeze":
        a.out.mkdir(exist_ok=True)
        raw=canonical(plan)
        immutable(a.out/"plan.json",raw)
        print("J10_INITIAL_FROZEN",digest(raw),KEYS,flush=True)
    elif a.action=="fold":
        fold(a,plan)
    else:
        run(a,plan,source,budget_hash)


if __name__=="__main__":
    main()
