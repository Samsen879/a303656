"""Refold the two (193,1) receipt ranges and the split omission without native execution."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
from itertools import combinations, groupby
from json import dumps, loads
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
EVIDENCE = ROOT / "sources/2804"
INHERITED = ROOT / "sources/inherited/sources"
OLD = INHERITED / "wave-350/sources"
RANK = OLD / "wave-348/sources/2785"
ANCESTORS = (OLD / "wave-348/sources/2787/evidence/result.json",
             OLD / "2795/evidence/result.json",
             INHERITED / "2799/evidence/fold/result.json")
ARCHIVE = "0dafb2091010bdea0876bfe6e71a32cc95b515e8fc03f2eb0c4657e4ade3da4d"
RESULT = "6e300cbd144a01a8bc6991086776aaac6d9b2fd3aea394760436f7d4273da6bf"
PLAN = "a3f0cda1c85788919e37ffb0d28f8952e0518784e738984bc7cdeccaeab07138"
OMISSION = "cc5478f8e4e8ac50385cc6721cdc4dc11d8e630f6985f70c52e56f3475a9a2c4"
KEY = (193,1)
RANGES = ((0,530),(530,1059))
FACTOR = 44207255603145529268429377537 * KEY[0]
LOW = 6052340913597920775225260228174851431103096879347420921089
HIGH = 6182504721181719864649965336131991909024182184542026695705


def digest(raw):
    return sha256(raw).hexdigest()


def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()


def read(raw, pin=None):
    assert pin is None or digest(raw)==pin
    value = loads(raw)
    assert canonical(value)==raw
    return value


def keyed(rows):
    table = {tuple(r["key"]):r for r in rows}
    assert len(table)==len(rows)
    return table


def runs(indices):
    out=[]
    for _,group in groupby(enumerate(indices),key=lambda t:t[1]-t[0]):
        values=[i for _,i in group]
        out.append([values[0],values[-1]+1])
    return out


def endpoints(row, left, right):
    first,step,size=row["native"]
    width=row["clip_width"]
    index=[left*width,min(right*width,size)-1]
    u=[first+step*i for i in index]
    e=[FACTOR*x for x in u]
    assert LOW<=e[0]<=e[1]<=HIGH and all(x%96==KEY[1] for x in e)
    return index,u,e


def parse_clip(raw,i,row,modulus):
    box=read(raw)
    r=box["receipt"]
    assert box["sha256"]==digest(canonical(r))
    assert (r["role"],r["plan_sha256"],r["clip"],tuple(r["key"]))==("whole",PLAN,i,KEY)
    assert r["cover"]==row["cover"]["blocks"] and r["modulus_bits"]==modulus.bit_length()
    assert (r["index"],r["u"],r["e"])==endpoints(row,i,i+1)
    left,right=r["stream_hashes"]
    assert left==right and len(bytes.fromhex(left))==32
    atoms=r["atoms"]
    assert r["atom_hashes"]==[digest(canonical(atoms))]*2
    tags=[t for t,_,_ in atoms]
    assert tags==sorted(set(tags))
    count=Counter()
    residues={}
    for tag,n,h in atoms:
        x=int(h,16)
        assert 0<tag<64 and n>0 and 0<=x<modulus and f"{x:x}"==h
        count[tag]=n
        residues[tag]=x
    terminal=sum(count.values())
    p=prod(residues.values())%modulus
    assert [r["terminal"],r["terminal_bytes"],r["product"],r["gcd"]]==[terminal,9*terminal,f"{p:x}",f"{gcd(p,modulus):x}"]
    assert len(r["visits"])==4 and all(n>=0 for n in r["visits"])
    return (r,count,residues,p,[i,digest(raw),left])


def fold_group(row, loaded, modulus, left, right):
    present=sorted(loaded)
    assert set(present)<=set(range(left,right))
    missing=sorted(set(range(left,right))-loaded.keys())
    counts=Counter()
    by_mask=defaultdict(lambda:1)
    clip_products=[]
    visits=[0]*4
    commitments=[]
    previous=None
    step=row["native"][1]
    for i in present:
        r,count,residues,p,commit=loaded[i]
        if previous is not None and i==previous["clip"]+1:
            assert r["index"][0]==previous["index"][1]+1
            assert r["u"][0]==previous["u"][1]+step
            assert r["e"][0]==previous["e"][1]+FACTOR*step
        previous=r
        counts.update(count)
        for tag,x in residues.items():
            by_mask[tag]=by_mask[tag]*x%modulus
        clip_products.append(p)
        visits=[a+b for a,b in zip(visits,r["visits"],strict=True)]
        commitments.append(commit)
    clip_fold=prod(clip_products)%modulus
    assert clip_fold==prod(by_mask.values())%modulus
    index,_,e=endpoints(row,left,right)
    terminal=sum(counts.values())
    summary=dict(assigned_clips=[left,right],verified_clips=len(present),
                 completed_ranges=runs(present),missing_ranges=runs(missing),
                 assigned_index_bounds=index,assigned_e_bounds=e,
                 terminal=terminal,covered_mask_counts=sorted(counts.items()),
                 cover=row["cover"]["blocks"],product=f"{clip_fold:x}",
                 interval_gcd=None if missing else f"{gcd(clip_fold,modulus):x}",
                 commitment_sha256=digest(canonical(commitments)))
    return summary,counts,visits,clip_fold,commitments,missing


def folded_outputs(row, parsed, modulus, empty, outside):
    lane0,lane1=[fold_group(row,g,modulus,l,r) for g,(l,r) in zip(parsed,RANGES,strict=True)]
    a,c0,w0,p0,h0,m0=lane0
    b,c1,w1,p1,h1,m1=lane1
    assert a["assigned_index_bounds"][0]==0 and b["assigned_index_bounds"][1]==row["native"][2]-1
    assert b["assigned_index_bounds"][0]==a["assigned_index_bounds"][1]+1
    assert b["assigned_e_bounds"][0]==a["assigned_e_bounds"][1]+FACTOR*row["native"][1]
    if not m0 and not m1:
        x=parsed[0][529][0]
        y=parsed[1][530][0]
        assert y["index"][0]==x["index"][1]+1 and y["e"][0]==x["e"][1]+FACTOR*row["native"][1]

    missing=m0+m1
    counts=c0+c1
    terminal=sum(counts.values())
    visits=[x+y for x,y in zip(w0,w1,strict=True)]
    committed=digest(canonical(h0+h1))
    summary=dict(key=list(KEY),clips=len(h0)+len(h1),expected_clips=1059,missing=missing,
                 status="open",gcd=None)
    if not missing:
        expected=Counter({t:n for t,*_,n in row["masks"] if n})
        assert counts==expected and terminal==row["terminal"] and visits==row["visits"]
        product=p0*p1%modulus
        whole_gcd=gcd(product,modulus)
        summary.update(status="excluded" if whole_gcd==1 else "nonunit_requires_localization",gcd=f"{whole_gcd:x}",
                       product=f"{product:x}",terminal=terminal,visits=visits,
                       atom_counts=sorted(counts.items()),cover=row["cover"]["blocks"],
                       modulus_bits=modulus.bit_length(),e_bounds=[a["assigned_e_bounds"][0],b["assigned_e_bounds"][1]],
                       clip_commitment_sha256=committed)
    result=canonical(dict(phase=10,plan_sha256=PLAN,reference_only=[],whole_windows=[summary],
                          whole_excluded=int(summary["status"]=="excluded")))
    compact=canonical(dict(phase=10,key=list(KEY),plan_sha256=PLAN,whole_fold_sha256=digest(result),
                           status=summary["status"],whole_gcd=summary["gcd"],declared_clips=1059,
                           verified_clips=summary["clips"],missing_ranges=runs(missing),verified_terminal=terminal,
                           clip_commitment_sha256=committed,intervals=[a,b],prior_whole_excluded=64,
                           rank_empty=empty,outside_nonempty=outside,outside_clips=sum(r[-1] for r in outside)))
    return result,compact


def replay(archive,pin_output=None):
    assert digest(archive.read_bytes())==ARCHIVE
    raw_rank=(RANK/"exact.json").read_bytes()
    rank=read(raw_rank)
    plan=read((EVIDENCE/"evidence/plan.json").read_bytes(),PLAN)
    previous=[f.read_bytes() for f in ANCESTORS]
    assert plan["excluded_antecedents"]==[digest(b) for b in previous]
    assert plan["rank_sha256"]==digest(raw_rank)
    assert plan["measured_jobs_sha256"]==digest((RANK/"jobs.json").read_bytes())
    assert plan["phase"]==rank["phase"]==10 and plan["reference_only"]==[]
    assert plan["clip_ranges"]==list(map(list,RANGES))
    assert plan["anchors"]==rank["anchors"]==[1694572635,337744603]
    assert plan["literal_control"]==rank["literal_control"]
    assert rank["literal_control"][1:]==[7776,55432752090077377]
    catalog=keyed(rank["windows"])
    assert len(catalog)==74 and sum(w["terminal"] for w in catalog.values())==7047693864
    assert sum(w["clips"] for w in catalog.values() if w["terminal"])==39623
    row=catalog[KEY]
    assert plan["whole_windows"]==[row] and row["terminal"]==202953843
    first,step,size=row["native"]
    width=row["clip_width"]
    lo,hi=row["physical"]
    assert (lo,hi)==((LOW+FACTOR-1)//FACTOR,HIGH//FACTOR) and step==32*3**21
    assert first-step<lo<=first<=first+step*(size-1)<=hi<first+step*size
    assert row["clips"]==(size+width-1)//width==1059
    past=set()
    for data,count in zip(previous,(8,52,3),strict=True):
        prior=read(data)
        windows=keyed(prior["whole_windows"])
        assert prior["phase"]==10 and prior["whole_excluded"]==len(windows)==count
        assert not past & windows.keys()
        assert all(w["status"]=="excluded" and w["gcd"]=="1" and not w["missing"] for w in windows.values())
        past.update(windows)
    controls=keyed([w for w in rank["controls"] if w["complete"]])
    assert set(controls)=={(1326817,17)} and not past & controls.keys()
    past.update(controls)
    empty=sorted(k for k,w in catalog.items() if w["terminal"]==0)
    assert len(past)==64 and len(empty)==5 and not past & set(empty) and KEY not in past
    outside=[[s,t,catalog[s,t]["clips"]] for s,t in sorted(catalog.keys()-past-set(empty)-{KEY})]
    assert outside==[[1,1,16001],[1,17,16001],[17,1,2469],[17,17,2469]]

    stock_raw=(EVIDENCE/"evidence/fold/stocks.json").read_bytes()
    stock_hex=dict(read(stock_raw))
    stock={k:int(h,16) for k,h in stock_hex.items()}
    full=prod(stock.values())
    budget_raw=(OLD/"wave-348/sources/native/2764/exact.json").read_bytes()
    assert plan["stock_blocks"]==read(budget_raw)["residual_blocks"] and full.bit_length()==35505
    assert list(stock)==[29,30,31,32,33,35]
    for k,order,bits,sha in plan["stock_blocks"]:
        p=stock[k]
        assert p.bit_length()==bits and digest(stock_hex[k].encode())==sha and gcd(p,full//p)==1
        assert pow(3,order,p)==1
        for q in range(2,order+1):
            if order%q==0 and all(q%d for d in range(2,isqrt(q)+1)):
                assert gcd(pow(3,order//q,p)-1,p)==1
    control=controls[1326817,17]
    earlier_product=int(control["product"],16)
    assert control["gcd"]=="1" and 0<=earlier_product<full and gcd(earlier_product,full)==1
    assert control["modulus_bits"]==full.bit_length()
    assert control["index"]==[0,catalog[1326817,17]["native"][2]-1]
    edges=row["cover"]["edges"]
    assert edges==[[29,30],[29,33],[30,32]]
    chosen=tuple(row["cover"]["blocks"])
    covers=(ks for k in range(1,len(stock)+1) for ks in combinations(stock,k)
            if all(set(ks).intersection(edge) for edge in edges))
    assert edges and chosen==min(covers,key=lambda ks:(prod(stock[k] for k in ks),ks))==(29,30)
    modulus=prod(stock[k] for k in chosen)
    assert modulus.bit_length()==row["cover"]["modulus_bits"]==2363
    assert row["cover"]["native_mod9"]==first%9

    raw_clips=[]
    with ZipFile(archive) as src:
        names=src.namelist()
        assert len(names)==len(set(names))==1083
        for n in ("evidence/plan.json","evidence/fold/result.json","evidence/fold/stocks.json","compact.json",
                  "evidence/omission530/result.json","evidence/omission530/compact.json",
                  "evidence/wave-0-000.json"):
            assert src.read(n)==(EVIDENCE/n).read_bytes()
        for n,data in zip(("initial_result.json","advance_result.json","three_result.json"),previous,strict=True):
            assert src.read(n)==data
        nested=src.read("D13_fixed_U_qp3_j10_cached_bands.zip")
        assert digest(nested)==plan["archive_sha256"]
        with ZipFile(BytesIO(nested)) as zr:
            assert zr.read("exact.json")==raw_rank and zr.read("jobs.json")==(RANK/"jobs.json").read_bytes()
            assert digest(zr.read("band_worker.cpp"))==plan["engine_source_sha256"]["eight_bands"]
            assert digest(zr.read("sealed_j11_s1.json"))==rank["closed_j11_receipt_sha256"]
            with ZipFile(BytesIO(zr.read("D13_fixed_U_qp3_j11_budget.zip"))) as zb:
                assert zb.read("exact.json")==budget_raw
                with ZipFile(BytesIO(zb.read("D13_fixed_U_qp3_j12_public_source.zip"))) as zn:
                    assert digest(zn.read("packed_binary.cpp"))==plan["engine_source_sha256"]["packed"]
        members={}
        for lane,(left,right) in enumerate(RANGES):
            prefix=f"evidence/worker-{lane}"
            assert src.read(f"{prefix}/stocks.json")==stock_raw
            clips={}
            for i in range(left,right):
                path=f"{prefix}/whole-{KEY[0]}-{KEY[1]}-{i:05d}.json"
                raw=src.read(path)
                clips[i]=raw
                members[path]=digest(raw)
            raw_clips.append(clips)
        assert len(members)==1059 and members.keys()=={n for n in names if "/whole-" in n}
    pins=canonical(dict(archive_sha256=ARCHIVE,result_sha256=RESULT,members=members))
    if pin_output is not None:
        pin_output.write_bytes(pins)
    assert pins==(ROOT/"indices/native-receipts.json").read_bytes()

    parsed=[{i:parse_clip(raw,i,row,modulus) for i,raw in clips.items()} for clips in raw_clips]
    result,compact=folded_outputs(row,parsed,modulus,empty,outside)
    assert digest(result)==RESULT and result==(EVIDENCE/"evidence/fold/result.json").read_bytes()
    assert compact==(EVIDENCE/"compact.json").read_bytes()
    assert [w["terminal"] for w in read(compact)["intervals"]]==[101605652,101348191]
    assert read(result)["whole_excluded"]==1
    partial=[parsed[0],parsed[1].copy()]
    partial[1].pop(530)
    omitted,short=folded_outputs(row,partial,modulus,empty,outside)
    assert digest(omitted)==OMISSION and omitted==(EVIDENCE/"evidence/omission530/result.json").read_bytes()
    assert short==(EVIDENCE/"evidence/omission530/compact.json").read_bytes()
    assert [r["interval_gcd"] for r in read(short)["intervals"]]==["1",None]
    assert read(omitted)["whole_windows"]==[dict(key=[193,1],clips=1058,expected_clips=1059,
                                             missing=[530],gcd=None,status="open")]
    print("Independent exact whole fold:",RESULT)
    print("530 + 529 adjacent clips, 101605652 + 101348191 terminal addresses, both interval gcds and whole gcd 1")
    print("Omit clip 530: 1058 present, first interval gcd 1, second and whole gcd null, exact result:",OMISSION)
    print("Fixed j10: 74 windows, 65 nonempty excluded, five empty, four nonempty open (36940 clips)")
    print("Open keys:",[r[:2] for r in outside])


if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument("archive",type=Path)
    p.add_argument("--write-pins",type=Path)
    a=p.parse_args()
    replay(a.archive,a.write_pins)
