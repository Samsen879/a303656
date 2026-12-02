#!/usr/bin/env python3
"""Independently refold both (17,17) interval spools without running an engine."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from zipfile import ZipFile

ARCHIVE="68c2ab5b9cb0cdf1b19d8a81eb0f065bf63fe48533468eac4905866eb5885340"
RANK="0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52"
SAMPLE="08e4e53af969862b47affcb5c73bfba075ad0166021f5cc2a0207a17850c5850"
SAMPLE_EXACT="8c6d025f1d43af0c890b59543489beb2af98c02703bbcd18133ff99389509114"
PLAN="8bf740a8e97db4d6e92c2d19798eee9bc62ebeabbd8a3cd076b4765cc2209cfb"
PRIOR_SIGN1="322e793b01c7425d4dd783f49299423cd29eca58303bf5df33d47e4c086f6b05"
KEY=(17,17)
CLIPS=2469
RANGES=((0,1232),(1232,2469))
PACKED=(0,1231,1232,2468)
F=44207255603145529268429377537
L=6052340913597920775225260228174851431103096879347420921089
H=6182504721181719864649965336131991909024182184542026695705

def dig(raw):
    return sha256(raw).hexdigest()

def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()

def decode(raw,expected=None):
    assert expected is None or dig(raw)==expected
    value=loads(raw)
    assert canonical(value)==raw
    return value

def read(path,expected=None):
    return decode(path.read_bytes(),expected)

def key(row):
    return tuple(row["key"])

def ranks(path):
    if path.is_dir():
        raw=(path/"exact.json").read_bytes()
    else:
        raw=path.read_bytes()
        if dig(raw)!=RANK:
            assert dig(raw)==ARCHIVE
            with ZipFile(path) as z:
                raw=z.read("exact.json")
    return decode(raw,RANK)

def runs(indices):
    out=[]
    for i in indices:
        if out and out[-1][1]==i:
            out[-1][1]=i+1
        else:
            out.append([i,i+1])
    return out

def scope(a):
    rank=ranks(a.rank)
    prior=read(a.prior_sign1,PRIOR_SIGN1)
    w,=prior["whole_windows"]
    assert prior["phase"]==10 and prior["whole_excluded"]==1
    assert (w["key"],w["clips"],w["expected_clips"],w["terminal"],w["missing"],w["gcd"],w["status"])==(
        [17,1],2469,2469,473179263,[],"1","excluded")
    if a.sample.is_dir():
        raw=(a.sample/"evidence/exact.json").read_bytes()
    else:
        assert dig(a.sample.read_bytes())==SAMPLE
        with ZipFile(a.sample) as z:
            raw=z.read("evidence/exact.json")
    exact=decode(raw,SAMPLE_EXACT)
    assert exact["status"]=="sample_only" and exact["whole_gcd"] is None
    controls={r["clip"]:r for r in exact["samples"] if r["key"]==[17,17]}
    assert len(controls)==11
    table={key(w):w for w in rank["windows"]}
    assert len(table)==74 and table[KEY]["clips"]==CLIPS
    return rank,table[KEY],controls

def stock_table(plan,path):
    stock={}
    data=read(path)
    for (i,h),(j,_,bits,digest) in zip(data,plan["stock_blocks"],strict=True):
        assert i==j and dig(h.encode())==digest
        stock[i]=int(h,16)
        assert stock[i].bit_length()==bits
    all_stocks=prod(stock.values())
    assert len(stock)==6 and all_stocks.bit_length()==35505
    assert all(gcd(x,all_stocks//x)==1 for x in stock.values())
    return stock

def interval(a,lane,row,stock,modulus):
    s,sign=key(row)
    left,right=RANGES[lane]
    x0,step,native_count=row["native"]
    width=row["clip_width"]
    spool=a.spools/f"worker-{lane}"
    names={p.name for p in spool.glob("whole-*.json")}
    assert names<={f"whole-{s}-{sign}-{i:05d}.json" for i in range(left,right)}
    if names:
        assert stock_table(a.plan,spool/"stocks.json")==stock
    commitments=[]
    present,missing=[],[]
    counts=Counter()
    work=Counter()
    masks=defaultdict(lambda:1)
    acc=1
    packed_seen=[]
    sampled_seen=[]
    for i in range(left,right):
        name=f"whole-{s}-{sign}-{i:05d}.json"
        if name not in names:
            missing.append(i)
            continue
        path=spool/name
        raw=path.read_bytes()
        box=decode(raw)
        r=box["receipt"]
        assert box["sha256"]==dig(canonical(r))
        assert (r["key"],r["clip"],r["role"],r["plan_sha256"])==([s,sign],i,"whole",PLAN)
        start=i*width
        stop=min(native_count,start+width)-1
        u=[x0+step*start,x0+step*stop]
        e=[F*s*z for z in u]
        assert (r["index"],r["u"],r["e"])==([start,stop],u,e)
        assert L<=e[0]<=e[1]<=H and all(z%96==sign for z in e)
        assert r["cover"]==row["cover"]["blocks"] and r["modulus_bits"]==modulus.bit_length()
        h0,h1=r["stream_hashes"]
        assert h0==h1 and len(bytes.fromhex(h0))==32
        atoms=r["atoms"]
        assert r["atom_hashes"]==[dig(canonical(atoms))]*2
        assert len(bytes.fromhex(r["physical_u_tag_sha256"]))==32
        assert len(r["eight_work"])==4
        assert r["eight_work"][1]==r["eight_work"][2] and r["eight_work"][3]==0
        if i in PACKED:
            p=r["packed_reference"]
            assert p==dict(stream_sha256=h0,atom_sha256=r["atom_hashes"][0],
                           prime_words=r["visits"][3],terminal=r["terminal"])
            packed_seen.append(i)
        else:
            assert r["packed_reference"] is None
        if i in a.controls:
            past=a.controls[i]
            assert (h0,r["physical_u_tag_sha256"],atoms,e)==(
                past["stream_sha256"],past["physical_u_tag_sha256"],past["atoms"],past["e"])
            sampled_seen.append(i)
        assert [t for t,_,_ in atoms]==sorted(set(t for t,_,_ in atoms))
        part_count=0
        part_product=1
        for tag,count,hex_value in atoms:
            v=int(hex_value,16)
            assert 1<=tag<=63 and count>0 and 0<=v<modulus and format(v,"x")==hex_value
            part_count+=count
            part_product=part_product*v%modulus
            counts[tag]+=count
            masks[tag]=masks[tag]*v%modulus
        assert part_count==r["terminal"] and r["terminal_bytes"]==9*part_count
        assert (r["product"],r["gcd"])==(format(part_product,"x"),format(gcd(part_product,modulus),"x"))
        work.update(dict(enumerate(r["visits"])))
        acc=acc*part_product%modulus
        present.append(i)
        commitments.append([i,dig(raw),h0])
    assert acc==prod(masks.values())%modulus
    terminal=sum(counts.values())
    assigned=[left*width,min(native_count,right*width)-1]
    assigned_e=[F*s*(x0+step*i) for i in assigned]
    record=dict(assigned_clips=[left,right],verified_clips=len(present),
                completed_ranges=runs(present),missing_ranges=runs(missing),
                assigned_index_bounds=assigned,assigned_e_bounds=assigned_e,
                terminal=terminal,covered_mask_counts=sorted(map(list,counts.items())),
                cover=row["cover"]["blocks"],product=format(acc,"x"),
                interval_gcd=format(gcd(acc,modulus),"x") if not missing else None,
                packed_reference_clips=packed_seen,matching_prior_sample_clips=sampled_seen,
                commitment_sha256=dig(canonical(commitments)))
    return record,acc,counts,work,missing,commitments

def audit(a):
    rank,row,a.controls=scope(a)
    plan=read(a.spools/"plan.json",PLAN)
    a.plan=plan
    assert plan["phase"]==rank["phase"]==10 and plan["clip_ranges"]==list(map(list,RANGES))
    assert plan["whole_windows"]==[row] and plan["reference_only"]==[]
    assert plan["packed_reference_clips"]==list(PACKED)
    assert plan["sampled_harness_sha256"]==SAMPLE and plan["sampled_exact_sha256"]==SAMPLE_EXACT
    assert plan["prior_sign1_sha256"]==PRIOR_SIGN1
    assert plan["native_engines"]==["scan_only_six","standard_eight"]
    assert (plan["anchors"],plan["literal_control"])==(rank["anchors"],rank["literal_control"])
    assert row["cover"]["blocks"]==[31] and row["cover"]["modulus_bits"]==3635
    assert row["terminal"]==473174391
    x0,step,native_count=row["native"]
    lo,hi=row["physical"]
    fact=F*KEY[0]
    assert step==32*3**21 and (lo,hi)==((L+fact-1)//fact,H//fact)
    assert x0-step<lo<=x0<=x0+step*(native_count-1)<=hi<x0+step*native_count
    width=row["clip_width"]
    assert CLIPS==row["clips"]==(native_count+width-1)//width
    result_raw=(a.fold/"result.json").read_bytes()
    result=decode(result_raw)
    assert result["phase"]==10 and result["plan_sha256"]==PLAN and result["reference_only"]==[]
    expected,=result["whole_windows"]
    stock=stock_table(plan,a.fold/"stocks.json")
    modulus=prod(stock[i] for i in row["cover"]["blocks"])
    assert modulus.bit_length()==3635
    a0,b0,c0,w0,m0,h0=interval(a,0,row,stock,modulus)
    a1,b1,c1,w1,m1,h1=interval(a,1,row,stock,modulus)
    assert a0["assigned_index_bounds"][0]==0 and a1["assigned_index_bounds"][-1]==native_count-1
    assert a0["assigned_index_bounds"][-1]+1==a1["assigned_index_bounds"][0]
    assert a0["assigned_e_bounds"][-1]+fact*step==a1["assigned_e_bounds"][0]
    missing=m0+m1
    present=len(h0)+len(h1)
    assert (expected["key"],expected["clips"],expected["expected_clips"],expected["missing"])==(
        list(KEY),present,CLIPS,missing)
    status="open"
    quotient=None
    terminal=a0["terminal"]+a1["terminal"]
    commitment=dig(canonical(h0+h1))
    if not missing:
        assert present==CLIPS and terminal==row["terminal"]==expected["terminal"]
        assert [w0[i]+w1[i] for i in range(4)]==row["visits"]==expected["visits"]
        assert c0+c1==Counter({t:n for t,*_,n in row["masks"] if n})
        assert c0+c1==Counter(dict(expected["atom_counts"]))
        through=b0*b1%modulus
        quotient=format(gcd(through,modulus),"x")
        status="excluded" if quotient=="1" else "nonunit_requires_localization"
        assert expected["cover"]==row["cover"]["blocks"] and expected["modulus_bits"]==3635
        assert expected["e_bounds"]==[a0["assigned_e_bounds"][0],a1["assigned_e_bounds"][1]]
        assert expected["clip_commitment_sha256"]==commitment
        assert expected["product"]==format(through,"x")
    assert (expected["status"],expected["gcd"])==(status,quotient)
    assert result["whole_excluded"]==int(status=="excluded")
    compact=dict(phase=10,key=list(KEY),plan_sha256=PLAN,whole_fold_sha256=dig(result_raw),
                 status=status,whole_gcd=quotient,declared_clips=CLIPS,verified_clips=present,
                 missing_ranges=runs(missing),verified_terminal=terminal,
                 clip_commitment_sha256=commitment,intervals=[a0,a1],
                 packed_reference_clips=a0["packed_reference_clips"]+a1["packed_reference_clips"],
                 sample_archive_sha256=SAMPLE,prior_sign1_sha256=PRIOR_SIGN1,
                 untouched_keys=[[1,1],[1,17]])
    print(canonical(compact).decode(),end="")

if __name__=="__main__":
    assert __debug__
    parser=ArgumentParser(description=__doc__)
    for name in ("rank","sample","prior-sign1","spools","fold"):
        parser.add_argument("--"+name,type=Path,required=True)
    audit(parser.parse_args())
