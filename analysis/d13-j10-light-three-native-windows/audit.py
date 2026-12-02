#!/usr/bin/env python3
"""Independently refold three signed-window receipt spools."""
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
PLAN="9d5c0b87f070ff1311562b3e6de95165858c9b90f07252af4c88c0dfb8f7b1b8"
KEYS=((769,1),(97,1),(97,17))
CLIPS=(266,395,395)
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
    for path,expected,count in ((a.initial,INITIAL,8),(a.advance,ADVANCE,52)):
        receipt=read(path,expected)
        assert receipt["phase"]==10 and receipt["whole_excluded"]==count
        keys={key(w) for w in receipt["whole_windows"]
              if w["status"]=="excluded" and w["gcd"]=="1" and w["missing"]==[]}
        assert len(keys)==count and not before&keys
        before|=keys
    previous_control=[(key(x),x["gcd"]) for x in rank["controls"] if x["complete"]]
    assert previous_control==[((1326817,17),"1")]
    before.add(previous_control[0][0])
    assert len(before)==61
    table={key(w):w for w in rank["windows"]}
    assert len(table)==74 and not before&set(KEYS)
    empty=sorted(k for k,row in table.items() if row["terminal"]==0)
    outside=sorted(set(table)-before-set(KEYS)-set(empty))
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

def window(a,lane,row,stock,expected):
    s,sign=key(row)
    clips=CLIPS[lane]
    modulus=prod(stock[i] for i in row["cover"]["blocks"])
    assert modulus.bit_length()==row["cover"]["modulus_bits"]
    x0,step,native_count=row["native"]
    lo,hi=row["physical"]
    assert step==32*3**21 and (lo,hi)==((L+F*s-1)//(F*s),H//(F*s))
    assert x0-step<lo<=x0<=x0+step*(native_count-1)<=hi<x0+step*native_count
    width=row["clip_width"]
    assert clips==row["clips"]==(native_count+width-1)//width
    spool=a.spools/f"worker-{lane}"
    names={p.name for p in spool.glob("whole-*.json")}
    assert names<={f"whole-{s}-{sign}-{i:05d}.json" for i in range(clips)}
    if names:
        assert stock_table(a.plan,spool/"stocks.json")==stock
    commitments=[]
    present,missing=[],[]
    counts=Counter()
    work=Counter()
    masks=defaultdict(lambda:1)
    acc=1
    for i in range(clips):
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
    assert (expected["key"],expected["clips"],expected["expected_clips"],expected["missing"])==([s,sign],len(present),clips,missing)
    terminal=sum(counts.values())
    confirmation=dict(key=[s,sign],declared_clips=clips,verified_clips=len(present),
                      completed_ranges=runs(present),missing_ranges=runs(missing),
                      terminal=terminal,physical_index_bounds=[0,native_count-1],
                      cover=row["cover"]["blocks"],gcd=None,status="open",
                      spool_sha256=dig(canonical(commitments)))
    if not missing:
        assert [work[i] for i in range(4)]==row["visits"]==expected["visits"]
        assert counts==Counter({t:n for t,*_,n in row["masks"] if n})
        assert counts==Counter(dict(expected["atom_counts"]))
        assert terminal==row["terminal"]==expected["terminal"]
        quotient=gcd(acc,modulus)
        status="excluded" if quotient==1 else "nonunit_requires_localization"
        assert expected["cover"]==row["cover"]["blocks"]
        assert expected["modulus_bits"]==modulus.bit_length()
        assert expected["e_bounds"]==[F*s*x0,F*s*(x0+step*(native_count-1))]
        assert confirmation["spool_sha256"]==expected["clip_commitment_sha256"]
        assert (expected["product"],expected["gcd"],expected["status"])==(format(acc,"x"),format(quotient,"x"),status)
        confirmation.update(gcd=expected["gcd"],status=status,e_bounds=expected["e_bounds"])
    else:
        assert expected["status"]=="open" and expected["gcd"] is None
    return confirmation

def audit(a):
    rank,table,empty,outside=scope(a)
    plan=read(a.spools/"plan.json",PLAN)
    a.plan=plan
    assert rank["phase"]==plan["phase"]==10
    assert [key(w) for w in plan["whole_windows"]]==list(KEYS)
    assert all(w==table[key(w)] for w in plan["whole_windows"])
    assert (plan["anchors"],plan["literal_control"])==(rank["anchors"],rank["literal_control"])
    result_raw=(a.fold/"result.json").read_bytes()
    result=decode(result_raw)
    assert result["phase"]==10 and result["plan_sha256"]==PLAN and result["reference_only"]==[]
    stock=stock_table(plan,a.fold/"stocks.json")
    rows=[window(a,i,w,stock,expected) for i,(w,expected) in
          enumerate(zip(plan["whole_windows"],result["whole_windows"],strict=True))]
    excluded=sum(x["status"]=="excluded" for x in rows)
    assert result["whole_excluded"]==excluded
    compact=dict(phase=10,plan_sha256=PLAN,whole_fold_sha256=dig(result_raw),new_whole_excluded=excluded,
                 prior_whole_excluded=61,rank_empty=empty,outside_nonempty=outside,
                 outside_clips=sum(w[-1] for w in outside),windows=rows)
    print(canonical(compact).decode(),end="")

if __name__=="__main__":
    assert __debug__
    parser=ArgumentParser(description=__doc__)
    for name in ("rank","initial","advance","spools","fold"):
        parser.add_argument("--"+name,type=Path,required=True)
    audit(parser.parse_args())
