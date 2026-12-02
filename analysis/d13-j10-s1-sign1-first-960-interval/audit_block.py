#!/usr/bin/env python3
"""Refold the bounded (1,1) interval receipts from exact pinned inputs."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
from json import dumps, loads
from math import gcd, prod
from pathlib import Path

RANK="0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52"
SAMPLE="08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850"
SIGN1="322e793b01c7425d4dd783f49299423cd29eca58303bf5df33d47e4c086f6b05"
SIGN17="8cb680899646f330aa3cc4ac49adb00a58283f38849c8cfb9290ae3a3079166f"
F=44207255603145529268429377537
LOW=6052340913597920775225260228174851431103096879347420921089
HIGH=6182504721181719864649965336131991909024182184542026695705
PROBES=(0,137,479,480,719,959)
ALT=(0,479,480,959)

def dig(b):
    return sha256(b).hexdigest()

def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()

def decode(raw,pin=None):
    assert pin is None or dig(raw)==pin
    v=loads(raw)
    assert canonical(v)==raw
    return v

def read(path,pin=None):
    return decode(path.read_bytes(),pin)

def intervals(indices):
    acc=[]
    for i in indices:
        if acc and acc[-1][1]==i:
            acc[-1][1]+=1
        else:
            acc.append([i,i+1])
    return acc

def stock(plan,data):
    result={}
    for (i,x),(j,_,bits,sha) in zip(data,plan["stock_blocks"],strict=True):
        assert i==j and dig(x.encode())==sha
        result[i]=int(x,16)
        assert result[i].bit_length()==bits
    full=prod(result.values())
    assert len(result)==6 and full.bit_length()==35505
    assert all(gcd(x,full//x)==1 for x in result.values())
    return result

def bounds(row,i):
    a,b,n=row["native"]
    c=row["clip_width"]
    x=[i*c,min(n,(i+1)*c)-1]
    u=[a+b*j for j in x]
    e=[F*q for q in u]
    assert x[0]<=x[1] and LOW<=e[0]<=e[1]<=HIGH and all(q%96==1 for q in e)
    return x,u,e

def clip(row,r,blocks,value,packed,plan_sha):
    assert r["role"]=="whole" and r["key"]==[1,1] and r["plan_sha256"]==plan_sha
    assert r["cover"]==list(blocks) and r["modulus_bits"]==value.bit_length()
    i=r["clip"]
    assert (r["index"],r["u"],r["e"])==bounds(row,i)
    h0,h1=r["stream_hashes"]
    assert h0==h1 and len(bytes.fromhex(h0))==32
    assert len(bytes.fromhex(r["physical_u_tag_sha256"]))==32
    assert len(r["eight_work"])==4 and r["eight_work"][1]==r["eight_work"][2] and r["eight_work"][3]==0
    v=r["visits"]
    assert len(v)==4 and 0<=r["terminal"]<=v[2]<=v[1]<=v[0]<=1<<32
    atoms={}
    assert r["atom_hashes"]==[dig(canonical(r["atoms"]))]*2
    for tag,n,h in r["atoms"]:
        residue=int(h,16)
        assert tag==32 and tag not in atoms and n>0 and 0<=residue<value and format(residue,"x")==h
        atoms[tag]=n,residue
    assert sum(n for n,_ in atoms.values())==r["terminal"]
    assert r["terminal_bytes"]==9*r["terminal"]
    q=prod(p for _,p in atoms.values())%value
    assert (r["product"],r["gcd"])==(format(q,"x"),format(gcd(q,value),"x"))
    detail=dict(stream_sha256=h0,atom_sha256=r["atom_hashes"][0],prime_words=v[3],terminal=r["terminal"])
    assert r["packed_reference"]==(detail if packed else None)
    return q,atoms

def prep(a,plan,row):
    raw=(a.spools/"preflight.json").read_bytes()
    p=decode(raw,plan["preflight_sha256"])
    assert p["key"]==[1,1] and p["rank_sha256"]==RANK and p["cover"]==row["cover"]
    m=stock(plan,p["stock"])
    edges=[set(e) for e in row["cover"]["edges"]]
    groups={key for size in range(1,len(m)+1) for key in combinations(sorted(m),size)
            if all(set(key)&e for e in edges)}
    minimal=sorted(k for k in groups if not any(set(t)<set(k) for t in groups))
    assert minimal==[(30,33),(31,)]
    assert p["minimal_covers"]==[dict(blocks=list(k),modulus_bits=prod(m[i] for i in k).bit_length()) for k in minimal]
    assert min(groups,key=lambda k:(prod(m[i] for i in k),k))==(31,)
    leaves=[bounds(row,i) for i in (0,16000)]
    assert p["literal_whole_bounds"]==dict(zip(("index","u","e"),[[x[0],y[1]] for x,y in zip(*leaves)]))
    assert [r["clip"] for r in p["primary"]]==list(PROBES)
    assert [r["clip"] for r in p["alternate"]]==list(ALT)
    main={r["clip"]:r for r in p["primary"]}
    for r in p["primary"]:
        clip(row,r,(31,),m[31],True,None)
    for r in p["alternate"]:
        clip(row,r,(30,33),m[30]*m[33],True,None)
        q=main[r["clip"]]
        for name in ("index","u","e","terminal","stream_hashes","physical_u_tag_sha256"):
            assert r[name]==q[name]
    slow=max(r["primary_pair_us"] for r in p["primary"])
    assert p["sampling_cost"]==dict(serial_pair_clip_us=slow,contention_factor=2,setup_budget_s=60)
    half=min(480,810_000_000//(2*slow)//8*8)
    assert 32<=half<=480 and plan["clip_ranges"]==[[0,half],[half,2*half]]
    packed=sorted({i for i in PROBES if i<2*half}|{0,half-1,half,2*half-1})
    assert plan["packed_reference_clips"]==packed
    return p,m,main

def lane(a,row,plan,psha,lane,lo,hi,m,main):
    root=a.spools/f"worker-{lane}"
    names={p.name for p in root.glob("whole-*.json")}
    assert names<={f"whole-1-1-{i:05d}.json" for i in range(lo,hi)}
    if names:
        assert stock(plan,read(root/"stocks.json"))==m
    present=[]
    commitments=[]
    counts=Counter()
    per=defaultdict(lambda:1)
    visit=[0]*4
    val=1
    packed=[]
    for i in range(lo,hi):
        name=f"whole-1-1-{i:05d}.json"
        if name not in names:
            continue
        raw=(root/name).read_bytes()
        box=decode(raw)
        r=box["receipt"]
        assert r["clip"]==i and box["sha256"]==dig(canonical(r))
        q,atoms=clip(row,r,(31,),m[31],i in plan["packed_reference_clips"],psha)
        if r["packed_reference"] is not None:
            packed.append(i)
        if i in main:
            source={k:v for k,v in main[i].items() if k not in ("primary_pair_us","timings_us")}
            assert r==dict(source,plan_sha256=psha)
        val=val*q%m[31]
        for tag,(n,x) in atoms.items():
            counts[tag]+=n
            per[tag]=per[tag]*x%m[31]
        visit=[x+y for x,y in zip(visit,r["visits"],strict=True)]
        present.append(i)
        commitments.append([i,dig(raw),r["stream_hashes"][0]])
    assert val==prod(per.values())%m[31]
    missing=sorted(set(range(lo,hi))-set(present))
    r=dict(assigned_clips=[lo,hi],sealed_ranges=intervals(present),missing_ranges=intervals(missing),
           verified_clips=len(present),terminal=sum(counts.values()),visits=visit,
           per_mask_products=[[t,counts[t],format(per[t],"x")] for t in sorted(counts)],
           covered_product=format(val,"x"),interval_gcd=None if missing else format(gcd(val,m[31]),"x"),
           packed_reference_clips=packed,commitment_sha256=dig(canonical(commitments)),
           assigned_e_bounds=[bounds(row,lo)[-1][0],bounds(row,hi-1)[-1][1]])
    return r,present,val

def audit(a):
    if a.sample.is_dir():
        assert dig((a.sample/"evidence/plan.json").read_bytes())=="422ab6514462b3f5ad99f6e1dbd9fb2095c7d4684e8e82c342c9462b9e169d1a"
        assert dig((a.sample/"evidence/exact.json").read_bytes())=="8c6d025f1d43af0c890b59543489beb2af98c02703bbcd18133ff99389509114"
    else:
        assert dig(a.sample.read_bytes())==SAMPLE
    for path,pin,sign,terminal in ((a.prior_sign1,SIGN1,1,473179263),(a.prior_sign17,SIGN17,17,473174391)):
        old=read(path,pin)
        w,=old["whole_windows"]
        assert old["whole_excluded"]==1 and (w["key"],w["clips"],w["terminal"],w["gcd"],w["missing"],w["status"])==(
            [17,sign],2469,terminal,"1",[],"excluded")
    rank=read(a.rank,RANK)
    row=next(w for w in rank["windows"] if w["key"]==[1,1])
    raw=(a.spools/"plan.json").read_bytes()
    plan=decode(raw)
    psha=dig(raw)
    assert plan["whole_windows"]==[row] and plan["phase"]==10 and plan["rank_sha256"]==RANK
    assert plan["prior_sign1_sha256"]==SIGN1 and plan["prior_sign17_sha256"]==SIGN17
    assert plan["sampled_harness_sha256"]==SAMPLE and plan["reference_only"]==[]
    assert (plan["anchors"],plan["literal_control"])==(rank["anchors"],rank["literal_control"])
    assert row["clips"]==16001 and row["cover"]["edges"]==[[30,31],[31,33]]
    pre,m,primary=prep(a,plan,row)
    assert stock(plan,read(a.fold/"stocks.json"))==m
    results=[lane(a,row,plan,psha,i,lo,hi,m,primary) for i,(lo,hi) in enumerate(plan["clip_ranges"])]
    left,right=[r[0] for r in results]
    assert left["assigned_e_bounds"][1]+F*row["native"][1]==right["assigned_e_bounds"][0]
    present=results[0][1]+results[1][1]
    assert present==sorted(set(present))
    last=plan["clip_ranges"][-1][1]
    missing=sorted(set(range(16001))-set(present))
    assert missing[-(16001-last):]==list(range(last,16001))
    orig_raw=(a.fold/"result.json").read_bytes()
    orig=decode(orig_raw)
    w,=orig["whole_windows"]
    assert orig["whole_excluded"]==0 and orig["plan_sha256"]==psha
    assert (w["key"],w["status"],w["gcd"],w["expected_clips"],w["clips"],w["missing"])==(
        [1,1],"open",None,16001,len(present),missing)
    combined=results[0][2]*results[1][2]%m[31]
    complete=len(present)==last
    out=dict(key=[1,1],phase=10,plan_sha256=psha,preflight_sha256=plan["preflight_sha256"],
             whole_fold_sha256=dig(orig_raw),whole_status="open",whole_gcd=None,
             whole_clips=16001,verified_clips=len(present),whole_missing_ranges=intervals(missing),
             block_status="complete" if complete else "open",block_range=[0,last],
             block_missing_ranges=intervals([i for i in missing if i<last]),
             covered_product=format(combined,"x"),block_gcd=format(gcd(combined,m[31]),"x") if complete else None,
             verified_terminal=left["terminal"]+right["terminal"],intervals=[left,right],
             cover=row["cover"],minimal_covers=pre["minimal_covers"],
             untouched_key=[1,17])
    print(canonical(out).decode(),end="")

if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    for n in ("rank","sample","prior-sign1","prior-sign17","spools","fold"):
        p.add_argument("--"+n,type=Path,required=True)
    audit(p.parse_args())
