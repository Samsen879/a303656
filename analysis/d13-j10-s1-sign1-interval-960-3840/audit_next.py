#!/usr/bin/env python3
"""Refold two disjoint (1,1) plans without rebinding any receipt."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from zipfile import ZipFile

RANK="0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52"
SAMPLE="08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850"
SIGN1="322e793b01c7425d4dd783f49299423cd29eca58303bf5df33d47e4c086f6b05"
SIGN17="8cb680899646f330aa3cc4ac49adb00a58283f38849c8cfb9290ae3a3079166f"
F=44207255603145529268429377537
LOW=6052340913597920775225260228174851431103096879347420921089
HIGH=6182504721181719864649965336131991909024182184542026695705
PRED="507438b32d59ada78ea7e19755f6a6f403653a925fc5bf67229f76cad268af27"
PRED_CERT="40d6fefec5e914308710077d54a56363041223fe64938aa6ca2095ef6e848d4f"
PRED_PLAN="3530803d33b912012df181786f50bd94d718ae0399d644a0a3d33412d174f0a5"
NEW_PLAN="1e03bf54904b0b9cb49fc45e2f3699b67f818b7e0d28f0d7543e607f9acbdeb6"
RANGES=((960,2400),(2400,3840))
PACKED=(960,2399,2400,3839)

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

def collect(row,plan,psha,span,m,load_raw,actual,omit):
    lo,hi=span
    expected={f"whole-1-1-{i:05d}.json" for i in range(lo,hi)}
    assert actual<=expected
    total=1
    per=defaultdict(lambda:1)
    counts=Counter()
    work=[0]*4
    covered=[]
    checked_packed=[]
    hashes=[]
    for i in range(lo,hi):
        name=f"whole-1-1-{i:05d}.json"
        if name not in actual or i==omit:
            continue
        raw=load_raw(name)
        box=decode(raw)
        r=box["receipt"]
        assert r["clip"]==i and box["sha256"]==dig(canonical(r))
        want=i in plan["packed_reference_clips"]
        q,atoms=clip(row,r,(31,),m[31],want,psha)
        if want:
            checked_packed.append(i)
        total=total*q%m[31]
        for t,(n,v) in atoms.items():
            counts[t]+=n
            per[t]=per[t]*v%m[31]
        work=[u+v for u,v in zip(work,r["visits"],strict=True)]
        covered.append(i)
        hashes.append([i,dig(raw),r["stream_hashes"][0]])
    assert total==prod(per.values())%m[31]
    missing=sorted(set(range(lo,hi))-set(covered))
    detail=dict(assigned_clips=[lo,hi],verified_clips=len(covered),sealed_ranges=intervals(covered),
                missing_ranges=intervals(missing),terminal=sum(counts.values()),visits=work,
                per_mask_products=[[t,counts[t],format(per[t],"x")] for t in sorted(counts)],
                covered_product=format(total,"x"),interval_gcd=None if missing else format(gcd(total,m[31]),"x"),
                packed_reference_clips=checked_packed,commitment_sha256=dig(canonical(hashes)),
                e_bounds=[bounds(row,lo)[-1][0],bounds(row,hi-1)[-1][1]])
    return detail,covered,total,per

def audit(a):
    assert dig(a.sample.read_bytes())==SAMPLE
    pre_raw=a.predecessor.read_bytes()
    assert dig(pre_raw)==PRED
    rank=read(a.rank,RANK)
    row=next(w for w in rank["windows"] if w["key"]==[1,1])
    assert row["clips"]==16001 and row["cover"]==dict(blocks=[31],edges=[[30,31],[31,33]],modulus_bits=3635,native_mod9=4)
    a0,b,n=row["native"]
    low,high=row["physical"]
    assert b==32*3**21 and low==(LOW+F-1)//F and high==HIGH//F
    assert a0-b<low<=a0<=a0+b*(n-1)<=high<a0+b*n
    plan=read(a.spools/"plan.json",NEW_PLAN)
    assert plan["predecessor_sha256"]==PRED and plan["predecessor_certificate_sha256"]==PRED_CERT
    assert plan["sampled_harness_sha256"]==SAMPLE
    assert plan["phase"]==10 and plan["rank_sha256"]==RANK and plan["whole_windows"]==[row]
    assert plan["reference_only"]==[] and plan["clip_ranges"]==list(map(list,RANGES))
    assert plan["packed_reference_clips"]==list(PACKED)
    assert plan["native_engines"]==["scan_only_six","standard_eight"]
    assert plan["calibration_clips"]==32 and plan["forecast_limit_s"]==840 and plan["wave_guard_s"]==900
    assert (plan["anchors"],plan["literal_control"])==(rank["anchors"],rank["literal_control"])
    old_results=[]
    with ZipFile(a.predecessor) as z:
        for line in z.read("SHA256SUMS").decode().splitlines():
            pin,name=line.split("  ",1)
            assert dig(z.read(name))==pin
        assert z.read("rank.json")==a.rank.read_bytes()
        assert z.read("sampled_harness.zip")==a.sample.read_bytes()
        prior=decode(z.read("compact.json"),PRED_CERT)
        assert (prior["key"],prior["block_range"],prior["verified_clips"],prior["whole_gcd"],
                prior["whole_missing_ranges"],prior["block_gcd"])==([1,1],[0,960],960,None,[[960,16001]],"1")
        for name,pin,sign,terms in (("prior_sign1.json",SIGN1,1,473179263),
                                   ("prior_sign17.json",SIGN17,17,473174391)):
            old=decode(z.read(name),pin)
            w,=old["whole_windows"]
            assert old["whole_excluded"]==1 and (w["key"],w["clips"],w["terminal"],w["gcd"],w["missing"],w["status"])==(
                [17,sign],2469,terms,"1",[],"excluded")
        assert plan["prior_sign1_sha256"]==SIGN1 and plan["prior_sign17_sha256"]==SIGN17
        op=decode(z.read("evidence/plan.json"),PRED_PLAN)
        assert op["whole_windows"]==[row] and op["stock_blocks"]==plan["stock_blocks"]
        m=stock(op,decode(z.read("evidence/fold/stocks.json")))
        for i,span in enumerate(((0,480),(480,960))):
            pre=f"evidence/worker-{i}/"
            assert stock(op,decode(z.read(pre+"stocks.json")))==m
            names={name[len(pre):] for name in z.namelist() if name.startswith(pre+"whole-")}
            r=collect(row,op,PRED_PLAN,span,m,lambda name:z.read(pre+name),names,None)
            assert r[0]["verified_clips"]==480 and r[0]["interval_gcd"]=="1"
            check=prior["intervals"][i]
            for field in ("terminal","per_mask_products","covered_product","commitment_sha256"):
                assert r[0][field]==check[field]
            old_results.append(r)
    assert sum(r[0]["terminal"] for r in old_results)==prior["verified_terminal"]==167871523
    assert format(old_results[0][2]*old_results[1][2]%m[31],"x")==prior["covered_product"]
    new_results=[]
    for i,span in enumerate(RANGES):
        spool=a.spools/f"worker-{i}"
        names={p.name for p in spool.glob("whole-*.json")}
        if names:
            assert stock(plan,read(spool/"stocks.json"))==m
        new_results.append(collect(row,plan,NEW_PLAN,span,m,lambda name:(spool/name).read_bytes(),names,a.omit))
    if a.omit is not None:
        assert any(a.omit in range(lo,hi) for lo,hi in RANGES)
        assert any((a.spools/f"worker-{i}"/f"whole-1-1-{a.omit:05d}.json").is_file() for i in (0,1))
    parts=old_results+new_results
    for one,two in zip(parts,parts[1:]):
        assert one[0]["assigned_clips"][1]==two[0]["assigned_clips"][0]
        assert one[0]["e_bounds"][1]+F*b==two[0]["e_bounds"][0]
    included=[i for _,part,_,_ in parts for i in part]
    assert included==sorted(set(included))
    combined=prod(x[2] for x in parts)%m[31]
    tag_union=defaultdict(lambda:1)
    terminal_counts=Counter()
    for detail,_,_,tags in parts:
        for tag,count,_ in detail["per_mask_products"]:
            terminal_counts[tag]+=count
        for tag,v in tags.items():
            tag_union[tag]=tag_union[tag]*v%m[31]
    assert combined==prod(tag_union.values())%m[31]
    missing=sorted(set(range(16001))-set(included))
    terminal=sum(x[0]["terminal"] for x in parts)
    assert terminal==sum(terminal_counts.values())
    new=[x[0] for x in new_results]
    new_count=sum(x["verified_clips"] for x in new)
    status="complete" if new_count==2880 else "open"
    assert len(included)==960+new_count and len(included)<16001
    out=dict(key=[1,1],phase=10,plan_sha256=NEW_PLAN,predecessor_sha256=PRED,predecessor_certificate_sha256=PRED_CERT,
             cover=row["cover"],sealed_ranges=intervals(included),whole_missing_ranges=intervals(missing),
             whole_status="open",whole_gcd=None,whole_clips=16001,verified_clips=len(included),
             verified_terminal=terminal,covered_product=format(combined,"x"),
             covered_product_gcd=format(gcd(combined,m[31]),"x"),
             per_mask_products=[[t,terminal_counts[t],format(tag_union[t],"x")] for t in sorted(tag_union)],
             next_block_status=status,next_ranges=new,next_verified_clips=new_count,
             next_verified_terminal=sum(x["terminal"] for x in new),untouched_key=[1,17],omitted_control_clip=a.omit)
    print(canonical(out).decode(),end="")

if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    for n in ("rank","sample","predecessor","spools"):
        p.add_argument("--"+n,type=Path,required=True)
    p.add_argument("--omit",type=int)
    audit(p.parse_args())
