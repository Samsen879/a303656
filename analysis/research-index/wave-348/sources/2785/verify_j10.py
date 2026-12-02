#!/usr/bin/env python3
"""Exact j=10 workload and strictly bounded native comparisons."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod, ceil
from pathlib import Path
from resource import RUSAGE_CHILDREN, RUSAGE_SELF, getrusage
import struct
from subprocess import run
from time import perf_counter
from types import SimpleNamespace
from zipfile import ZipFile

BUDGET = "0acab91312e4fb7a5622a459c51ac16b94ededa2d67779c8326d502444733008"
NATIVE = "47707411375aa5ff717852354758957cabe6366a5413e6138dc6919bc2d64cd6"
CLOSURE = "c1d423f133ae7951995c0d33ff2d584cd21e16199d31d8c7295298d395fda7dc"
PROJECTED = 548784123887840
WIDTH = 1<<39
VISITS = 1<<32


def digest(x):
    return sha256(x).hexdigest()


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def native_setup(a):
    old = a.antecedent.read_bytes()
    assert digest(old)==CLOSURE
    closure = loads(old)
    assert closure["unique_clips"]==3556
    assert [(w["key"],w["terminal"],w["whole_gcd"],w["status"])
            for w in closure["windows"]]==[
            ([1,1],310876106,"1","excluded"),([1,17],310870792,"1","excluded")]
    if a.budget.is_dir():
        helper=(a.budget/"verify_j11_budget.py").read_bytes()
    else:
        assert digest(a.budget.read_bytes())==BUDGET
        with ZipFile(a.budget) as archive:
            helper=archive.read("verify_j11_budget.py")
    assert digest(helper)=="d608a6eb21adf7ea06e57a0210100645d3eda3ad0ee31db0eb434ed143a73d90"
    k={"__name__":"pinned_j11_helpers"}
    exec(compile(helper,"<frozen j11 helpers>","exec"),k)
    raw=(a.native_source/"verify_qp3_j12_full.py").read_bytes()
    assert digest(raw)==NATIVE
    text=raw.decode()
    setup=text[:text.index("ap=argparse.ArgumentParser")]
    body=text[text.index("def pinned("):text.index("# The inherited native checker")]
    assert body.count("PHASE=12\n")==body.count("==6775112640595")==1
    body=body.replace("PHASE=12\n","PHASE=10\n").replace("==6775112640595",f"=={PROJECTED}")
    g={"args":SimpleNamespace(inputs=a.native_source/"inputs",packed_binary=a.packed,wheel_binary=a.wheel6)}
    exec(compile(setup+body,"<pinned j10 setup>","exec"),g)
    assert g["PHASE"]==10 and g["THREE"]==3**21
    control=g["nonunit_control"]()
    assert control==g["frozen"]["control"]
    return k,g,control


def exact_words(starts,n,width,W):
    """Sum the packed-word charge across every clip without iterating clips."""
    assert all(0<=x<min(W,n) for x in starts)
    count,_=divmod(n,width)
    q,_=divmod(width,W)
    words=0
    for x in starts:
        initial=(count*width-1-x)//W+1
        carry=initial-count*q
        assert 0<=carry<=count
        end=(n-1-x)//W+1-initial
        assert end>=0
        words+=count*((q+255)//256)+(carry if q%256==0 else 0)+(end+255)//256
    return words


def scalar_words(starts,n,width,W):
    z=0
    for lo in range(0,n,width):
        hi=min(lo+width,n)
        for x in starts:
            hits=(hi-1-x)//W-(lo-1-x)//W
            assert hits>=0
            z+=(hits+255)//256
    return z


def word_controls():
    checked=0
    # Both aligned and unaligned clips with q=0, 255, 256, 257, 512.
    for W in (1,3,17):
        for q in (0,1,255,256,257,512):
            for r in sorted(set((1%W,(W-1)%W))):
                w=q*W+r
                if not w:
                    continue
                for tail in (0,1,w-1):
                    n=3*w+tail
                    starts=list(range(min(W,n)))
                    assert exact_words(starts,n,w,W)==scalar_words(starts,n,w,W)
                    checked+=1
    return checked


def output_meta(lines):
    shape=None
    rows=[]
    for entry in lines:
        name,*rest=entry
        values=list(map(int,rest))
        if name=="C":
            assert shape is None
            shape=values
        elif name=="K":
            assert values[0]==len(rows) and len(values)==9
            rows.append((values[1:5],values[5:],{}))
        else:
            assert name=="U" and len(values)==5
            t=values[0]
            assert t not in rows[-1][2]
            rows[-1][2][t]=values[1:]
    assert shape is not None
    for totals,work,tags in rows:
        assert totals==[sum(row[i] for row in tags.values()) for i in range(4)]
        bands,log,actual,cache=work
        assert 0<=cache<=bands and 0<=actual<=log
        assert log-actual==cache*((shape[1]+63)//64)
    return shape,rows


def rank_process(binary,src):
    begin=perf_counter()
    p=run([binary],input=src,text=True,capture_output=True,check=True)
    return [line.split() for line in p.stdout.splitlines()],perf_counter()-begin


def ref_rank(k,lines):
    shape,ranks=k["parse_ranks"](lines)
    terminals=k["parse_terminal_ranks"](lines)
    out=[]
    for (six,tags),([terminal,bands,words],mt) in zip(ranks,terminals,strict=True):
        assert set(mt)==set(tags)
        out.append((six+[terminal],[bands,words],{t:r+[mt[t]] for t,r in tags.items()}))
    return shape,out


def folded(atoms,M):
    return prod(v for _,v in atoms.values())%M


def clip_req(g,h,lo,hi,starts,M):
    lines=g["packed_request"](h,lo,hi,starts).splitlines()
    a,b,_=h["native"]
    assert lines[1]==f'{a} {b} {g["R1"]}'
    lines[1]=f"{a} {b} {M}"
    return "\n".join(lines)+"\n"


def verify_scan(a,g,k,h,row,lo,hi,ordered,small):
    j=k["job"](h,lo,hi,g)
    W=g["ALIGNED"]
    starts=j[-1]
    M=g["R1"] if small else prod(g["mods"][i] for i in row["cover"]["blocks"])
    # Native contract. No scan is allowed above a single frozen clip.
    assert hi-lo<WIDTH and g["counts_in"](starts,hi+1,W)<=VISITS
    src=k["request"]([j],ordered,g,True,M)
    op=g["binary_result"]
    pb,B,ib,mb,tb=op(a.packed,clip_req(g,h,lo,hi,starts,M))
    p6,A6,i6,m6,t6=op(a.wheel6,src)
    p8,A8,i8,m8,t8=op(a.bands,src)
    other=ordered[:3]+[ordered[4],ordered[3]]+ordered[5:]
    pa,AA,ia,ma,ta=op(a.bands,k["request"]([j],other,g,True,M))
    assert not mb and pb==p6==p8==pa and B==A6==A8==AA
    _,[(rt,rw,mt)]=ref_rank(k,m6)
    regular,[(n8,w8,mt8)]=output_meta(m8)
    alternate,[(na,wa,mta)]=output_meta(ma)
    assert regular!=alternate and n8==rt and mt8==mt
    assert na[0]==rt[0] and na[2:]==rt[2:]
    assert i6[:3]==(6,rt[2],rt[3]) and i8[:3]==ia[:3]==(8,rt[3],rt[3])
    words=sum(1+((hi-x)//W)//256 for x in starts)
    assert ib[:3]==(rt[0],words,rt[3]) and len(pb)==9*rt[3]
    assert w8[:2]==rw and w8[2]==w8[1] and w8[3]==0
    if small:
        assert lo==0 and hi+1==h["native"][2]
        assert rt[3]==row["terminal"] and rt[0]==row["visits"][0] and words==row["visits"][3]
        # Independently reconstruct the stock-cover reduction for the
        # complete small control from the raw full-stock atom residues.
        cover=prod(g["mods"][i] for i in row["cover"]["blocks"])
        pc,AC,ic,_,_=op(a.bands,k["request"]([j],other,g,True,cover))
        assert pc==pb and ic[:3]==ia[:3] and AC=={t:(n,p%cover) for t,(n,p) in B.items()}
    aa,b,n=h["native"]
    e=[g["F"]*h["key"][0]*(aa+b*x) for x in (lo,hi)]
    assert g["EL"]<=e[0]<=e[1]<=g["EU"]
    expected_prefix={x%W:x-W for x in starts}
    for x,t in struct.iter_unpack("<QB",pb):
        at=x%W
        assert lo<=x<=hi and t==h["tags"][x%323]
        assert expected_prefix[at]<x
        expected_prefix[at]=x
    value=folded(B,M)
    exact=dict(key=h["key"],index=[lo,hi],e=e,complete=(lo==0 and hi+1==n),
               visits=rt,packed_words=words,terminal=rt[3],
               modulus_bits=M.bit_length(),gcd=format(gcd(value,M),"x"),
               product=format(value,"x"),stream_sha256=digest(pb),
               atom_sha256=digest(canonical([[t,n,format(p,"x")] for t,(n,p) in sorted(B.items())])),
               normal_shape=regular,alternate_shape=alternate,normal_work=w8,alternate_work=wa)
    times=dict(packed=tb,six=t6,eight=t8,eight_alternate=ta)
    print("J10_CONTROL",exact["key"],exact["complete"],rt[0],rt[3],exact["gcd"],
          exact["stream_sha256"],{k:round(t,6) for k,t in times.items()},flush=True)
    return exact,times


def main():
    begin=perf_counter()
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("native_source",type=Path)
    ap.add_argument("legacy")
    ap.add_argument("packed")
    ap.add_argument("wheel6")
    ap.add_argument("bands")
    ap.add_argument("--budget",type=Path,required=True)
    ap.add_argument("--antecedent",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True)
    ap.add_argument("--expect",type=Path)
    a=ap.parse_args()
    assert __debug__
    k,g,negative=native_setup(a)
    word_cases=word_controls()
    products=k["support_data"](g)
    groups=defaultdict(list)
    windows={}
    for r in g["windows"]:
        h=g["prepare"](r)
        groups[h["key"][0]].append(h)
        windows[tuple(h["key"])]=h
    assert len(groups)==37 and len(windows)==74
    physical_starts=sum(len(h["starts"]) for h in windows.values())
    Q=20157877
    full_band_bound=sum(h["after_prefix"] for h in windows.values())//Q+2*physical_starts
    assert full_band_bound<10000000
    print("J10_NATIVE",PROJECTED,physical_starts,full_band_bound,negative,flush=True)
    rows={}
    rank_timing={}
    checks=[]
    since=perf_counter()
    for s,pair in sorted(groups.items()):
        assert len(pair)==2
        order=sorted(((p,pair[0]["gates"][p]) for p in g["extra"]),
                     key=lambda x:(Fraction(len(x[1]),x[0]),x[0]))
        jobs=[k["job"](h,0,h["native"][2]-1,g) for h in pair]
        src=k["request"](jobs,order,g,False)
        new,new_wall=rank_process(a.bands,src)
        shape,got=output_meta(new)
        assert shape[:2]==[Q,50688] and len(got)==2
        if s in (1,193,1326817):
            old,old_wall=rank_process(a.wheel6,src)
            osh,ort=ref_rank(k,old)
            assert osh[:2]==shape[:2]
            for (n,work,marks),(old_n,old_work,old_marks) in zip(got,ort,strict=True):
                assert n==old_n and work[:2]==old_work and marks==old_marks
            checks.append(s)
            rank_timing[str(s)]=[old_wall,new_wall]
            print("J10_RANK_COMPARE",s,[round(old_wall,6),round(new_wall,6)],
                  [sum(x[1][i] for x in got) for i in range(1,4)],flush=True)
        for h,(counts,work,tags) in zip(pair,got,strict=True):
            assert counts[0]==h["after_prefix"] and work[0]<=counts[0]//Q+2*len(h["starts"])
            a0,b,n=h["native"]
            assert b==32*3**21
            c=len(h["starts"])
            width=min(WIDTH,g["ALIGNED"]*(VISITS//c)) if c else WIDTH
            assert width>0 and c*((width+g["ALIGNED"]-1)//g["ALIGNED"])<=VISITS
            words=exact_words(h["starts"],n,width,g["ALIGNED"])
            if n<=4*width:
                assert words==scalar_words(h["starts"],n,width,g["ALIGNED"])
            key=tuple(h["key"])
            rows[key]=dict(key=list(key),native=h["native"],physical=h["physical"],
                rank4=counts[1],rank6=counts[2],terminal=counts[3],visits=[counts[0],counts[1],counts[2],words],
                rank_work=work,clip_width=width,clips=(n+width-1)//width,order=[p for p,_ in order],
                shape=shape,cover=k["cover"](h,g,products),
                masks=[[t,*v] for t,v in sorted(tags.items())])
    rank_total=perf_counter()-since
    assert checks==[1,193,1326817]
    assert sum(r["visits"][0]==0 for r in rows.values())==5
    totals=[sum(r["visits"][i] for r in rows.values()) for i in range(4)]
    work_totals=[sum(r["rank_work"][i] for r in rows.values()) for i in range(4)]
    terminals=sum(r["terminal"] for r in rows.values())
    usable=sum(r["clips"] for r in rows.values() if r["terminal"])
    print("J10_EXACT_RANK",len(rows),usable,totals,terminals,work_totals,
          [round(rank_total,6)],flush=True)

    candidates=[(r["visits"][0],key) for key,r in rows.items() if r["terminal"] and r["clips"]==1]
    _,small=min(candidates)
    controls=[((1,1),"first"),((1,1),"middle"),((1,17),"first"),((1,17),"middle"),
              ((769,1),"first"),((13073,17),"first"),(small,"complete")]
    assert len(controls)==7
    certs,scantimes=[],[]
    for key,which in controls:
        r,h=rows[key],windows[key]
        n,w=r["native"][2],r["clip_width"]
        j={"first":0,"middle":n//(2*w),"complete":0}[which]
        lo,hi=j*w,min(n-1,(j+1)*w-1)
        order=[(p,h["gates"][p]) for p in r["order"]]
        date,times=verify_scan(a,g,k,h,r,lo,hi,order,which=="complete")
        certs.append(date)
        scantimes.append(times)
    assert sum(c["complete"] for c in certs)==1
    assert sum(c["visits"][0] for c in certs)<=7*VISITS
    assert certs[-1]["gcd"]=="1"
    ranks_by_cover=defaultdict(lambda:[0,0,0])
    for r in rows.values():
        b=tuple(r["cover"]["blocks"])
        if r["terminal"]:
            p=ranks_by_cover[b]
            p[0]+=1
            p[1]+=r["terminal"]
            p[2]+=r["clips"]
    def is_wide(r):
        return r["cover"]["modulus_bits"]>10000
    strata={name:[r for r in rows.values() if r["terminal"] and is_wide(r)==flag]
            for name,flag in (("small",False),("wide",True))}
    rates={}
    for name,engines in (("old_dual",("packed","six")),
                         ("eight_same_baseline",("packed","eight")),
                         ("six_plus_eight_alternate",("six","eight_alternate"))):
        groups={}
        total_est=[0.0,0.0]
        for stratum,group in strata.items():
            sample=[sum(t[side] for side in engines)/c["visits"][0]
                    for c,t in zip(certs[:-1],scantimes[:-1],strict=True)
                    if (c["modulus_bits"]>10000)==(stratum=="wide")]
            count=sum(w["visits"][0] for w in group)
            interval=[min(sample)*count,max(sample)*count]
            for i in range(2):
                total_est[i]+=interval[i]
            high=max(sample)*VISITS
            # Round up to a 0.05s grid and include 0.10s per clip for
            # orchestration. These are sampled bounds for planning.
            planning_ms=ceil((high+0.10)*20)*50
            groups[stratum]=dict(windows=len(group),clips=sum(w["clips"] for w in group),
                sample_engine_seconds=interval,high_full_clip_seconds=high,
                planning_clip_ms=planning_ms)
        rates[name]=dict(sample_engine_seconds=total_est,strata=groups)
    exact=dict(phase=10,native_count=74,ordinary_17_19=PROJECTED,terminal_total=terminals,
               visits=totals,word_rank_work=work_totals,nonempty_clips=usable,
               full_band_bound=full_band_bound,physical_starts=physical_starts,
               reference_rank_multipliers=checks,anchors=[1694572635,337744603],
               literal_control=negative,closed_j11_receipt_sha256=CLOSURE,
               rank_by_cover=[[list(k0),*values] for k0,values in sorted(ranks_by_cover.items())],
               scalar_word_control_count=word_cases,controls=certs,
               windows=[rows[key] for key in sorted(rows)])
    raw=canonical(exact)
    if a.expect:
        assert a.expect.read_bytes()==raw
    rss=[getrusage(RUSAGE_SELF).ru_maxrss,getrusage(RUSAGE_CHILDREN).ru_maxrss]
    metrics=dict(total_wall=perf_counter()-begin,rank_wall=rank_total,peak_kib=rss,
                 representative_full_rank_timings=rank_timing,scan_wall=scantimes,
                 projected_scheduling=rates)
    a.out.mkdir()
    (a.out/"exact.json").write_bytes(raw)
    (a.out/"metrics.json").write_bytes(canonical(metrics))
    print("J10_EXACT_SHA",digest(raw),flush=True)
    print("J10_SCHEDULING",dumps(rates,sort_keys=True),"RSS",rss,flush=True)


if __name__=="__main__":
    main()
