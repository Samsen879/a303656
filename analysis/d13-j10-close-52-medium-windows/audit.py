#!/usr/bin/env python3
"""Read-only audit of the disjoint j=10 terminal receipts and their scope."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from json import dumps, loads
from math import gcd, prod
from pathlib import Path
from zipfile import ZipFile

RANK_ARCHIVE="68c2ab5b9cb0cdf1b19d8a81eb0f065bf63fe48533468eac4905866eb5885340"
RANK="0c8c35419738761524413d84f8f146609fe2962bc8c500039ab818be6f77fa52"
PRIOR="05697830e8bf1ee2c00f222c4a544f39fc024427ffda6a0d6a120e76e3287242"
PLAN="ae54f7000229727ae39152e0291185402584deb35f0a641cfc7d3e5f9b1adc43"
F=44207255603145529268429377537
L=6052340913597920775225260228174851431103096879347420921089
H=6182504721181719864649965336131991909024182184542026695705

def hash_of(raw):
    return sha256(raw).hexdigest()

def canonical(value):
    return (dumps(value,sort_keys=True,separators=(",",":"))+"\n").encode()

def read(path,expected_hash=None):
    raw=path.read_bytes()
    if expected_hash is not None:
        assert hash_of(raw)==expected_hash
    value=loads(raw)
    assert raw==canonical(value)
    return value

def key(row):
    return tuple(row["key"])

def audit(a):
    raw=(a.archive/"exact.json").read_bytes()
    assert hash_of(raw)==RANK
    rank=loads(raw)
    plan=read(a.evidence/"plan.json",PLAN)
    selection=read(a.evidence/"selection.json")
    result=read(a.evidence/"result.json")
    old=read(a.prior,PRIOR)
    assert rank["phase"]==plan["phase"]==result["phase"]==10
    assert result["plan_sha256"]==selection["plan_sha256"]==PLAN
    assert plan["rank_sha256"]==RANK and selection["prior_result_sha256"]==PRIOR
    assert (plan["anchors"],plan["literal_control"])==(rank["anchors"],rank["literal_control"])
    legacy={key(w) for w in old["whole_windows"] if w["status"]=="excluded"}
    assert len(legacy)==8
    controls=[w for w in rank["controls"] if w["complete"]]
    assert [(key(w),w["gcd"]) for w in controls]==[((1326817,17),"1")]
    legacy.add(key(controls[0]))
    assert legacy==set(map(tuple,selection["excluded_prior_keys"]))
    declared={key(row):row for row in plan["whole_windows"]}
    catalog={key(row):row for row in rank["windows"]}
    folded={key(row):row for row in result["whole_windows"]}
    all_jobs=[(s,sign,n) for lane in selection["workers"] for s,sign,n in lane]
    assert len(catalog)==74 and len(folded)==len(declared)==len(all_jobs)==52
    assert {(s,sign) for s,sign,_ in all_jobs}==declared.keys()==folded.keys()
    assert all(declared[s,sign]["clips"]==n for s,sign,n in all_jobs)
    assert len(set(declared)&legacy)==0
    assert [sum(n for _,_,n in lane) for lane in selection["workers"]]==[255,303]
    assert all(row==catalog[k] and row["terminal"]>0 for k,row in declared.items())
    stocks={}
    for (i,h),(j,_,bits,digest) in zip(read(a.evidence/"stocks.json"),plan["stock_blocks"],strict=True):
        assert i==j and hash_of(h.encode())==digest
        stocks[i]=int(h,16)
        assert stocks[i].bit_length()==bits
    full_stock=prod(stocks.values())
    assert len(stocks)==6 and full_stock.bit_length()==35505
    assert all(gcd(full_stock//b,b)==1 for b in stocks.values())
    completed,partial,nonunit=[],[],[]
    terminal_total=0
    for lane,allocation in enumerate(selection["workers"]):
        spool=a.evidence/f"worker-{lane}"
        assert read(spool/"stocks.json")==read(a.evidence/"stocks.json")
        expected=set()
        for s,sign,last_clip in allocation:
            w=declared[s,sign]
            summary=folded[s,sign]
            begin,step,size=w["native"]
            physical_lo,physical_hi=w["physical"]
            assert step==32*3**21 and (physical_lo,physical_hi)==((L+F*s-1)//(F*s),H//(F*s))
            assert begin-step<physical_lo<=begin<=begin+step*(size-1)<=physical_hi<begin+step*size
            assert last_clip==(size+w["clip_width"]-1)//w["clip_width"]
            stock=prod(stocks[i] for i in w["cover"]["blocks"])
            counts=Counter()
            work=Counter()
            mask_products=defaultdict(lambda:1)
            commitment=[]
            through=1
            missing=[]
            for i in range(last_clip):
                filename=f"whole-{s}-{sign}-{i:05d}.json"
                expected.add(filename)
                path=spool/filename
                if not path.is_file():
                    missing.append(i)
                    continue
                box=read(path)
                r=box["receipt"]
                assert box["sha256"]==hash_of(canonical(r))
                assert (r["key"],r["clip"],r["role"],r["plan_sha256"])==([s,sign],i,"whole",PLAN)
                assert r["cover"]==w["cover"]["blocks"] and r["modulus_bits"]==stock.bit_length()
                start=i*w["clip_width"]
                stop=min(size,start+w["clip_width"])-1
                lo,hi=begin+step*start,begin+step*stop
                assert r["index"]==[start,stop] and r["u"]==[lo,hi]
                assert r["e"]==[F*s*lo,F*s*hi] and L<=r["e"][0]<=r["e"][1]<=H
                assert all(e%96==sign for e in r["e"])
                left,right=r["stream_hashes"]
                assert left==right and len(bytes.fromhex(left))==32
                atoms=r["atoms"]
                assert r["atom_hashes"]==[hash_of(canonical(atoms))]*2
                assert [t for t,_,_ in atoms]==sorted(set(t for t,_,_ in atoms))
                chunk_count=0
                chunk_product=1
                for tag,n,h in atoms:
                    z=int(h,16)
                    assert 1<=tag<=63 and n>0 and 0<=z<stock and format(z,"x")==h
                    counts[tag]+=n
                    mask_products[tag]=mask_products[tag]*z%stock
                    chunk_count+=n
                    chunk_product=chunk_product*z%stock
                assert chunk_count==r["terminal"] and r["terminal_bytes"]==9*chunk_count
                assert (r["product"],r["gcd"])==(format(chunk_product,"x"),format(gcd(chunk_product,stock),"x"))
                through=through*chunk_product%stock
                work.update(dict(enumerate(r["visits"])))
                commitment.append([i,hash_of(path.read_bytes()),left])
            assert summary["missing"]==missing and summary["clips"]==last_clip-len(missing)
            if missing:
                assert summary["status"]=="open" and summary["gcd"] is None
                partial.append([s,sign,missing])
                continue
            assert list(map(work.get, range(4)))==w["visits"]==summary["visits"]
            assert counts==Counter({t:n for t,*_,n in w["masks"] if n})
            assert counts==Counter(dict(summary["atom_counts"]))
            assert sum(counts.values())==w["terminal"]==summary["terminal"]
            assert through==prod(mask_products.values())%stock==int(summary["product"],16)
            assert summary["gcd"]==format(gcd(through,stock),"x")
            assert summary["cover"]==w["cover"]["blocks"] and summary["modulus_bits"]==stock.bit_length()
            assert summary["e_bounds"]==[F*s*begin,F*s*(begin+step*(size-1))]
            assert summary["clip_commitment_sha256"]==hash_of(canonical(commitment))
            if gcd(through,stock)==1:
                assert summary["status"]=="excluded"
                completed.append((s,sign))
            else:
                assert summary["status"]=="nonunit_requires_localization"
                nonunit.append((s,sign))
            terminal_total+=w["terminal"]
        assert {p.name for p in spool.glob("whole-*.json")} <= expected
    assert result["whole_excluded"]==len(completed)
    zero=sorted(k for k,w in catalog.items() if w["terminal"]==0)
    untreated=sorted(k for k in catalog if k not in declared and k not in legacy and k not in zero)
    print("RESULT",hash_of((a.evidence/"result.json").read_bytes()))
    print("EXCLUDED",len(completed),sorted(completed))
    print("COMPLETE_NONUNIT",nonunit,"OPEN_CLIPS",partial,"COMPLETE_TERMINAL",terminal_total)
    print("RANK_EMPTY",zero)
    print("UNTOUCHED_NONEMPTY",[(k,catalog[k]["clips"]) for k in untreated])
    print("PRIOR_EXCLUSIONS",len(legacy))

if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument("--archive",type=Path,required=True)
    p.add_argument("--evidence",type=Path,required=True)
    p.add_argument("--prior",type=Path,required=True)
    audit(p.parse_args())
