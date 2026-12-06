#!/usr/bin/env python3
"""Independently refold both (193,1) interval spools without running an engine."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from zipfile import ZipFile

ARCHIVE="68c2ab5b9cb0cdf1b19d8a81eb0f065bf63fe48533468eac4905866eb5885340"
RANK="0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52"
INITIAL="05697830e8bf1ee2c00f222c4a544f39fc024427ffda6a0d6a120e76e3287242"
ADVANCE="7d634498b1277b02d23151451b18de0d0fb6b0a2eeacb3afd989d4471a436258"
THREE="f1439d42b76c82c2f22eb404f3cff4f531cca31e4510add277bfa2ffa21aea7d"
PLAN="a3f0cda1c85788919e37ffb0d28f8952e0518784e738984bc7cdeccaeab07138"
KEY=(193,1)
CLIPS=1059
RANGES=((0,530),(530,1059))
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
        assert dig(path.read_bytes())==ARCHIVE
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
    before=set()
    for path,expected,count in ((a.initial,INITIAL,8),(a.advance,ADVANCE,52),(a.three,THREE,3)):
        receipt=read(path,expected)
        assert receipt["phase"]==10 and receipt["whole_excluded"]==count
        keys={key(w) for w in receipt["whole_windows"]
              if w["status"]=="excluded" and w["gcd"]=="1" and w["missing"]==[]}
        assert len(keys)==count and not before&keys
        before|=keys
    previous_control=[(key(x),x["gcd"]) for x in rank["controls"] if x["complete"]]
    assert previous_control==[((1326817,17),"1")]
    before.add(previous_control[0][0])
    assert len(before)==64
    table={key(w):w for w in rank["windows"]}
    assert len(table)==74 and KEY not in before
    empty=sorted(k for k,row in table.items() if row["terminal"]==0)
    outside=sorted(set(table)-before-{KEY}-set(empty))
    return rank,table,empty,[[*k,table[k]["clips"]] for k in outside]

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
                commitment_sha256=dig(canonical(commitments)))
    return record,acc,counts,work,missing,commitments

def audit(a):
    rank,table,empty,outside=scope(a)
    plan=read(a.spools/"plan.json",PLAN)
    a.plan=plan
    assert plan["phase"]==rank["phase"]==10 and plan["clip_ranges"]==list(map(list,RANGES))
    assert plan["whole_windows"]==[table[KEY]] and plan["reference_only"]==[]
    assert (plan["anchors"],plan["literal_control"])==(rank["anchors"],rank["literal_control"])
    assert outside==[[1,1,16001],[1,17,16001],[17,1,2469],[17,17,2469]]
    row=table[KEY]
    assert row["cover"]["blocks"]==[29,30] and row["cover"]["modulus_bits"]==2363
    assert row["terminal"]==202953843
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
    assert modulus.bit_length()==2363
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
        assert expected["cover"]==row["cover"]["blocks"] and expected["modulus_bits"]==2363
        assert expected["e_bounds"]==[a0["assigned_e_bounds"][0],a1["assigned_e_bounds"][1]]
        assert expected["clip_commitment_sha256"]==commitment
        assert expected["product"]==format(through,"x")
    assert (expected["status"],expected["gcd"])==(status,quotient)
    assert result["whole_excluded"]==int(status=="excluded")
    compact=dict(phase=10,key=list(KEY),plan_sha256=PLAN,whole_fold_sha256=dig(result_raw),
                 status=status,whole_gcd=quotient,declared_clips=CLIPS,verified_clips=present,
                 missing_ranges=runs(missing),verified_terminal=terminal,
                 clip_commitment_sha256=commitment,intervals=[a0,a1],
                 prior_whole_excluded=64,rank_empty=empty,outside_nonempty=outside,
                 outside_clips=sum(w[-1] for w in outside))
    print(canonical(compact).decode(),end="")

if __name__=="__main__":
    assert __debug__
    parser=ArgumentParser(description=__doc__)
    for name in ("rank","initial","advance","three","spools","fold"):
        parser.add_argument("--"+name,type=Path,required=True)
    audit(parser.parse_args())
