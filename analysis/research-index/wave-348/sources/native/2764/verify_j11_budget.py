#!/usr/bin/env python3
"""Reconstruct the j=11 domain, count wheel workloads and run bounded controls."""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from json import dumps
from math import gcd, isqrt, prod
from pathlib import Path
from resource import RUSAGE_CHILDREN, RUSAGE_SELF, getrusage
from subprocess import run
from time import perf_counter
from types import SimpleNamespace
import sys

PIN="47707411375aa5ff717852354758957cabe6366a5413e6138dc6919bc2d64cd6"
WIDTH_CAP=1<<39
VISIT_CAP=1<<32


def load_native(path, packed, wheel):
    """Execute only the pinned native setup and reusable formulas."""
    raw=(path/"verify_qp3_j12_full.py").read_bytes()
    assert sha256(raw).hexdigest()==PIN
    code=raw.decode()
    setup=code[:code.index("ap=argparse.ArgumentParser")]
    body=code[code.index("def pinned("):code.index("# The inherited native checker")]
    assert body.count("PHASE=12\n")==body.count("==6775112640595")==1
    body=body.replace("PHASE=12\n","PHASE=11\n").replace("==6775112640595","==60976013765303")
    native={"args":SimpleNamespace(inputs=path/"inputs",packed_binary=packed,wheel_binary=wheel)}
    exec(compile(setup+body,"<pinned native j11 setup>","exec"),native)
    return native


def canonical(row):
    return (dumps(row,sort_keys=True,separators=(",",":"))+"\n").encode()


def job(h,lo,hi,g):
    starts=g["clip_old"](h["starts"],lo,hi,g["ALIGNED"])
    assert starts==g["clip_new"](h["starts"],lo,hi,g["ALIGNED"])
    return (h,lo,hi,starts)


def request(jobs,ordered,g,scan,modulus=None):
    a,b,_=jobs[0][0]["native"]
    d=b*g["ALIGNED"]
    modulus=g["R1"] if modulus is None else modulus
    lines=[f"{d} {modulus} {len(jobs)}"]
    lines.extend(f"{p} {len(S)} "+" ".join(map(str,sorted(S))) for p,S in ordered)
    for h,lo,hi,starts in jobs:
        a0,b0,_=h["native"]
        assert b0==b and h["gates"]==jobs[0][0]["gates"]
        lines.append(f"{a0} {b} {lo} {hi} {len(starts)} {int(scan)} {int(scan)}")
        lines.extend(f"{x} {h['tags'][x%323]}" for x in starts)
    return "\n".join(lines)+"\n"


def parse_ranks(lines):
    shape=[]
    ranks=[]
    for r in lines:
        if r[0]=="W":
            assert not shape
            shape=list(map(int,r[1:]))
        elif r[0]=="J":
            k,v,w,z=map(int,r[1:])
            assert k==len(ranks)
            ranks.append(([v,w,z],{}))
        elif r[0]=="M":
            t,v,w,z=map(int,r[1:])
            assert t not in ranks[-1][1]
            ranks[-1][1][t]=[v,w,z]
        else:
            assert r[0] in ("H","T")
    assert shape
    for totals,tags in ranks:
        assert totals==[sum(z[i] for z in tags.values()) for i in range(3)]
    return shape,ranks


def parse_terminal_ranks(lines):
    records=[]
    for r in lines:
        if r[0]=="H":
            k,n,bands,words=map(int,r[1:])
            assert k==len(records)
            records.append(([n,bands,words],{}))
        elif r[0]=="T":
            t,n=map(int,r[1:])
            assert t not in records[-1][1]
            records[-1][1][t]=n
    for totals,tags in records:
        assert sum(tags.values())==totals[0]
    return records


def independent_six_rank(j, ordered, g):
    """Direct quotient rank without the C++ bitset-band representation."""
    h,lo,hi,starts=j
    a,b,_=h["native"]
    step=g["ALIGNED"]
    d=b*step
    wheel=[0]
    Q=1
    for p,S in ordered[:4]:
        residues=[r*pow(d,-1,p)%p for r in S]
        iv=pow(Q,-1,p)
        wheel=sorted(x+Q*((y-x)*iv%p) for y in residues for x in wheel)
        Q*=p
    p,sp=ordered[4]
    q,sq=ordered[5]
    w=p*q
    mod=Q*w
    inv=pow(d,-1,mod)
    from bisect import bisect_left
    # Exact CRT of the two quotient digits qk, stored by residual pair.
    # Each physical r mod p*q gives a shifted copy of one small residue list.
    targets=sorted(y+p*((z-y)*pow(p,-1,q)%q)
        for a5 in sp for a6 in sq
        for y,z in [(a5*pow(d,-1,p)%p,a6*pow(d,-1,q)%q)])
    targets=sorted(x*pow(Q,-1,w)%w for x in targets)
    # independent_six_rank is used on short controls only. For every
    # prefix lane intersect its one or two partial Q bands directly.
    def count(qstart,n):
        answer=0
        while n:
            k,r=divmod(qstart,Q)
            span=min(Q-r,n)
            lower=bisect_left(wheel,r)
            upper=bisect_left(wheel,r+span)
            shift=k%w
            for i in range(lower,upper):
                want=(shift+wheel[i]*pow(Q,-1,w))%w
                ndx=bisect_left(targets,want)
                answer+=ndx<len(targets) and targets[ndx]==want
            qstart+=span
            n-=span
        return answer
    return sum(count((a+b*x)*inv%mod,1+(hi-x)//step) for x in starts)


def support_data(g):
    orders,stocks=g["orders"],g["mods"]
    blocks=sorted(orders)
    for i in blocks:
        n,M=orders[i],stocks[i]
        assert M>1 and gcd(M,g["R1"]//M)==1
        assert pow(3,n,M)==1
        prime_factors=[p for p in range(2,n+1) if n%p==0
                       and all(p%j for j in range(2,isqrt(p)+1))]
        assert prime_factors and all(gcd(pow(3,n//p,M)-1,M)==1 for p in prime_factors)
    products={}
    for mask in range(1<<len(blocks)):
        key=tuple(i for j,i in enumerate(blocks) if mask>>j&1)
        products[key]=prod(stocks[i] for i in key)
    return products


def cover(h,g,products):
    a,b,n=h["native"]
    # Height floors are already below the native physical lower endpoint.
    # The order congruences are constant along each genuine prefix lane.
    assert all(b*g["ALIGNED"]%M==0 and floor<h["physical"][0]
               for _,M,floor in g["original"])
    representatives={x%323:x for x in h["starts"]}
    edges={tuple(sorted(pair)) for x in representatives.values()
           for pair,M,_ in g["original"] if (a+b*x-1)%M==0}
    assert bool(edges)==bool(h["starts"])
    # A singleton or a same-block pair produces a loop. Every compatible
    # true u has an allocation in this graph, and hence meets any cover.
    selected=min((key for key in products
                  if all(set(key).intersection(edge) for edge in edges)),
                 key=lambda key:(products[key],key))
    if h["starts"] and a%9!=1:
        assert selected==(31,)
    if selected==(31,):
        assert all(31 in edge for edge in edges)
    return dict(blocks=list(selected),edges=[list(edge) for edge in sorted(edges)],
                modulus_bits=products[selected].bit_length(),native_mod9=a%9)


def model(windows,bench,R1):
    summaries={}
    for name,counter in (("bitset",3),("wheel4",1),("wheel6",2)):
        rates=[record["wall"][name]/record["visits"][counter]
               for record in bench if record["visits"][0]>1<<30]
        assert len(rates)>=4
        n=sum(row["visits"][counter] for row in windows)
        summaries[name]=[n,min(rates)*n,max(rates)*n]
    rss=[getrusage(RUSAGE_SELF).ru_maxrss,getrusage(RUSAGE_CHILDREN).ru_maxrss]
    return {"sample_rate_projection_seconds":summaries,"peak_kib":rss,
            "product_modulus_bits":R1.bit_length(),"planning_kind":"empirical sample-rate projection, not a guaranteed worst-case"}


def main():
    launch_time=perf_counter()
    ap=ArgumentParser(description=__doc__)
    ap.add_argument("native_source",type=Path)
    ap.add_argument("legacy")
    ap.add_argument("packed")
    ap.add_argument("wheel4")
    ap.add_argument("wheel6")
    ap.add_argument("--out",type=Path)
    ap.add_argument("--expect",type=Path,help="Compare all deterministic window and clip receipts")
    args=ap.parse_args()
    assert __debug__
    g=load_native(args.native_source,args.packed,args.wheel4)
    assert g["PHASE"]==11 and g["THREE"]==3**23
    control=g["nonunit_control"]()
    assert control==g["frozen"]["control"]
    print("J11_NATIVE",g["orders"],g["minprime"],control,flush=True)
    h0=[g["prepare"](r) for r in g["windows"]]
    products=support_data(g)
    groups=defaultdict(list)
    for h in h0:
        groups[h["key"][0]].append(h)
    assert len(groups)==37 and all(len(v)==2 for v in groups.values())
    start_count=sum(len(h["starts"]) for h in h0)
    quotient_band_cap=sum(h["after_prefix"] for h in h0)//20157877+2*start_count
    print("J11_RANK_CAP",start_count,quotient_band_cap,quotient_band_cap*792,flush=True)
    assert quotient_band_cap<5_000_000

    rank_start=perf_counter()
    widths={}
    ledger=[]
    ordered_by_s={}
    anchors={}
    for s,pair in sorted(groups.items()):
        ordered=sorted(((p,pair[0]["gates"][p]) for p in g["extra"]),
                       key=lambda x:(Fraction(len(x[1]),x[0]),x[0]))
        ordered_by_s[s]=ordered
        jobs=[job(h,0,h["native"][2]-1,g) for h in pair]
        src=request(jobs,ordered,g,False)
        old=run([args.wheel4],input=src,text=True,capture_output=True,check=True)
        new=run([args.wheel6],input=src,text=True,capture_output=True,check=True)
        shape,old_ranks=parse_ranks(line.split() for line in old.stdout.splitlines())
        lines6=[line.split() for line in new.stdout.splitlines()]
        shape6,new_ranks=parse_ranks(lines6)
        full_ranks=parse_terminal_ranks(lines6)
        assert shape==[428891,4224,20157877,50688]
        assert shape6[:2]==shape[2:] and len(shape6)==4
        for j,old_rank,new_rank,full_rank in zip(jobs,old_ranks,new_ranks,full_ranks,strict=True):
            h,lo,hi,starts=j
            a,b,n=h["native"]
            pre4,w4,w6=new_rank[0]
            assert pre4==h["after_prefix"] and old_rank[0][::2]==[pre4,w4]
            assert w6<=w4<=pre4 and set(old_rank[1])==set(new_rank[1])
            assert all(new_rank[1][t][:2]==v[::2] for t,v in old_rank[1].items())
            assert pre4==g["counts_in"](starts,hi+1,g["ALIGNED"])
            terminal,bands,words8=full_rank[0]
            assert set(full_rank[1])==set(new_rank[1])
            assert 0<=terminal<=w6 and words8<=792*bands
            assert bands<=pre4//20157877+2*len(starts)
            assert all(full_rank[1][t]<=z[2] for t,z in new_rank[1].items())
            count=len(starts)
            width=min(WIDTH_CAP,g["ALIGNED"]*(VISIT_CAP//count)) if count else WIDTH_CAP
            assert width>0 and count*((width+g["ALIGNED"]-1)//g["ALIGNED"])<=VISIT_CAP
            widths[tuple(h["key"])]=width
            anchors[tuple(h["key"])]=h
            # This is the exact charged bitset word count using original
            # j12 clip boundaries, with every start re-anchored at each clip.
            words=0
            for l0 in range(0,n,width):
                end=min(l0+width-1,n-1)
                ws=g["clip_old"](starts,l0,end,g["ALIGNED"])
                words+=sum(1+((end-x)//g["ALIGNED"])//256 for x in ws)
            ledger.append(dict(key=h["key"],physical=h["physical"],native=h["native"],
                ordinary_17_19=sum(h["stage"].values()),visits=[pre4,w4,w6,words],
                clip_width=width,clips=(n+width-1)//width,
                order=[p for p,_ in ordered],shape=shape6,cover=cover(h,g,products),
                terminal_rank=terminal,counted_bands=bands,counted_words=words8,
                masks=[[t,*z,full_rank[1][t]] for t,z in sorted(new_rank[1].items())]))
    rank_seconds=perf_counter()-rank_start
    assert len(anchors)==len(ledger)==74
    assert sum(row["ordinary_17_19"] for row in ledger)==60976013765303
    assert sum(row["visits"][0]==0 for row in ledger)==5
    declared_bench=[]
    for sign in (1,17):
        declared_bench.extend([((1,sign),"first"),((1,sign),"middle"),((1,sign),"last")])
    # One complete sparse nonempty lane and one inherited empty lane.
    sparse=min((r for r in ledger if r["visits"][0]),key=lambda z:(z["visits"][0],z["key"]))
    assert sparse["clips"]==1
    declared_bench.extend([((193,1),"first"),((40801,1),"first"),
                           (tuple(sparse["key"]),"first"),((577,17),"first")])
    print("J11_TERMINAL_RANK",*[sum(w[k] for w in ledger)
          for k in ("terminal_rank","counted_bands","counted_words")],flush=True)
    print("J11_PLAN",len(ledger),sum(row["clips"] for row in ledger),
          [sum(row["visits"][i] for row in ledger) for i in range(4)],
          sorted({tuple(row["order"]) for row in ledger}),flush=True)

    full_by_key={tuple(row["key"]):row for row in ledger}
    certs=[]
    measured=[]
    for key,where in declared_bench:
        h=anchors[key]
        n=h["native"][2]
        width=widths[key]
        clip={"first":0,"middle":(n//2)//width,"last":(n-1)//width}[where]
        lo=clip*width
        hi=min(n-1,lo+width-1)
        j=job(h,lo,hi,g)
        starts=j[-1]
        v=g["counts_in"](starts,hi+1,g["ALIGNED"])
        assert v<=VISIT_CAP
        ordered=ordered_by_s[key[0]]
        src=request([j],ordered,g,True)
        pa,A,ia,_,ta=g["binary_result"](args.packed,g["packed_request"](h,lo,hi,starts))
        pb,B,ib,mb,tb=g["binary_result"](args.wheel4,src)
        pc,C,ic,mc,tc=g["binary_result"](args.wheel6,src)
        assert pa==pb==pc and A==B==C
        _,ranks4=parse_ranks(row for row in mb if row[0] in ("W","J","M"))
        _,ranks6=parse_ranks(row for row in mc if row[0] in ("W","J","M"))
        assert ranks4[0][0][::2]==ranks6[0][0][:2]==[v,ib[1]]
        assert ia[0]==v and ia[1]==sum(1+((hi-x)//g["ALIGNED"])//256 for x in starts)
        assert ib[0]==2 and ic[0]==6 and ia[2]==ib[2]==ic[2]==len(pa)//9
        assert ranks6[0][0][2]==ic[1]
        ((rank8,bands8,words8),tags8),=parse_terminal_ranks(mc)
        assert rank8==ia[2]
        assert all(tags8[t]==(A[t][0] if t in A else 0) for t in tags8)
        assert words8<=792*bands8
        if v<1<<26:
            assert ic[1]==independent_six_rank(j,ordered,g)
        p=g["join_atoms"](A)
        d=gcd(p,g["R1"])
        a,b,_=h["native"]
        e=[g["F"]*key[0]*(a+b*i) for i in (lo,hi)]
        assert g["EL"]<=e[0]<=e[1]<=g["EU"]
        actual=g["audit_hits"](pa,a,b,key[0],d) if d>1 else []
        assert bool(actual)==(d>1)
        cert=dict(key=list(key),position=where,index=[lo,hi],e=e,
                  visits=[v,ib[1],ic[1],ia[1]],terminal=ia[2],
                  counted_bands=bands8,counted_words=words8,
                  stream_sha256=sha256(pa).hexdigest(),
                  atoms_sha256=sha256(canonical([[t,k,format(z,"x")] for t,(k,z) in sorted(A.items())])).hexdigest(),
                  product=format(p,"x"),gcd=format(d,"x"),actual=actual)
        timings={"bitset":ta,"wheel4":tb,"wheel6":tc}
        selected=full_by_key[key]["cover"]["blocks"]
        smaller=products[tuple(selected)]
        if (where=="first" and key in ((1,1),(1,17),(40801,1),(1326817,1))
                and 1<smaller<g["R1"]):
            small_request=request([j],ordered,g,True,smaller)
            pd,D,idata,_,td=g["binary_result"](args.wheel6,small_request)
            assert pa==pd and idata[:3]==ic[:3]
            assert D=={t:(k,z%smaller) for t,(k,z) in A.items()}
            product_small=prod(z for _,z in D.values())%smaller
            assert product_small==p%smaller
            req=g["packed_request"](h,lo,hi,starts).splitlines()
            assert req[1]==f'{a} {b} {g["R1"]}'
            req[1]=f"{a} {b} {smaller}"
            pe,E,ie,_,te=g["binary_result"](args.packed,"\n".join(req)+"\n")
            assert pe==pa and E==D and ie[:3]==ia[:3]
            timings.update(wheel6_cover=td,bitset_cover=te)
            cert["cover_check"]=dict(blocks=selected,modulus_bits=smaller.bit_length(),
                gcd=str(gcd(product_small,smaller)),product=format(product_small,"x"),
                atom_sha256=sha256(canonical([[t,k,format(z,"x")] for t,(k,z) in sorted(D.items())])).hexdigest())
            print("J11_COVER_CONTROL",key,selected,g["R1"].bit_length(),smaller.bit_length(),
                  cert["cover_check"]["gcd"],[round(x,5) for x in (te,td)],flush=True)
        cert["complete_window"]=(lo==0 and hi==n-1)
        if cert["complete_window"]:
            assert ia[2]==full_by_key[key]["terminal_rank"]
        certs.append(cert)
        measured.append(dict(key=list(key),position=where,visits=cert["visits"],
                             wall=timings))
        print("J11_CONTROL",key,where,cert["visits"],ia[2],cert["gcd"],
              cert["stream_sha256"],[round(x,5) for x in (ta,tb,tc)],flush=True)

    exact=dict(phase=11,native_count=74,ordinary_17_19=60976013765303,controls=certs,
               residual_blocks=[[i,g["orders"][i],g["mods"][i].bit_length(),
                   sha256(format(g["mods"][i],"x").encode()).hexdigest()] for i in sorted(g["orders"])],
               windows=ledger,anchors=[1694572635,337744603],nonsquare=control,
               full_rank_bound=[start_count,quotient_band_cap,quotient_band_cap*792],
               full_phase_status="ranked exactly; whole-phase divisor products not evaluated")
    b=canonical(exact)
    if args.expect is not None:
        assert b==args.expect.read_bytes()
    metrics=dict(benchmarks=measured,
                 rank_planning_wall=rank_seconds,total_wall=perf_counter()-launch_time,
                 **model(ledger,measured,g["R1"]))
    if args.out is not None:
        args.out.mkdir()
        (args.out/"exact.json").write_bytes(b)
        (args.out/"metrics.json").write_bytes(canonical(metrics))
    print("J11_EXACT_SHA",sha256(b).hexdigest(),flush=True)
    print("J11_BUDGET",dumps(metrics["sample_rate_projection_seconds"],sort_keys=True),metrics["peak_kib"],flush=True)


if __name__=="__main__":
    main()
