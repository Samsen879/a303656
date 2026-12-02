"""Independent complete-window fold for Wave 347, without the upstream merger."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
SRC=HERE/"sources"
NATIVE=SRC/"native-inputs"
F=44207255603145529268429377537
EL=6052340913597920775225260228174851431103096879347420921089
EU=6182504721181719864649965336131991909024182184542026695705
PINS={(1,1):(310876106,4),(1,17):(310870792,5)}


def digest(a):
    return sha256(a).hexdigest()


def raw(v):
    return (json.dumps(v,separators=(",",":"),sort_keys=True)+"\n").encode()


def parse(p):
    b=p.read_bytes()
    v=json.loads(b)
    assert raw(v)==b,p
    return v


def domain():
    planpath=SRC/"2781/plan.json"
    actual=digest(planpath.read_bytes())
    assert actual=="d1ce9d2799bf08099566708fb4e156ea6e99f9558d91d4892ba7a76c9cea0450"
    plan=parse(planpath)
    rank=parse(NATIVE/"exact.json")
    rmap={tuple(x["key"]):x for x in rank["windows"]}
    merged=parse(SRC/"2781/merged.json")
    assert merged["plan_sha256"]==actual and merged["unique_clips"]==3556
    assert digest(raw(merged))=="c1d423f133ae7951995c0d33ff2d584cd21e16199d31d8c7295298d395fda7dc"
    stocks={i:int(s,16) for i,s in plan["stock"]}
    total=prod(stocks.values())
    for b,order,nb,h in rank["residual_blocks"]:
        m=stocks[b]
        assert m.bit_length()==nb and digest(f"{m:x}".encode())==h
        assert gcd(m,total//m)==1 and pow(3,order,m)==1
        for d in range(2,order+1):
            if order%d==0 and all(d%k for k in range(2,isqrt(d)+1)):
                assert gcd(pow(3,order//d,m)-1,m)==1
        assert (order%9==0)==(b!=31)
    assert total.bit_length()==35505 and stocks[31].bit_length()==3635
    for row,w in zip(plan["windows"],merged["windows"],strict=True):
        key=tuple(row["key"])
        expected,r=PINS[key]
        assert row==rmap[key] and row["key"]==w["key"]
        a,b,n=row["native"]
        assert b==32*3**23 and b%9==0 and a%9==r and F*a%96==key[1]
        assert F*(a-b)<EL<=F*a<=F*(a+b*(n-1))<=EU<F*(a+b*n)
        assert row["cover"]["blocks"]==[31] and all(31 in edge for edge in row["cover"]["edges"])
        assert row["clip_width"]==2**39 and (n+2**39-1)//2**39==row["clips"]==1778
        assert w["whole_gcd"]=="1" and not w["missing"] and w["complete"] and w["status"]=="excluded"
        assert w["terminal"]==expected==row["terminal_rank"]==sum(x[1] for x in w["atoms"])
    assert len(rmap)==74 and sum(w["terminal_rank"] for w in rmap.values())==783068071
    zero={k for k,v in rmap.items() if not v["terminal_rank"]}
    old2={tuple(x["key"]) for x in rank["controls"] if x["complete_window"] and x["gcd"]=="1"}
    old4={tuple(x["key"]) for x in parse(NATIVE/"2766-merged.json")["windows"] if x["status"]=="excluded"}
    old61={tuple(x["key"]) for x in parse(NATIVE/"2771-compact.json")["windows"] if x["status"]=="excluded"}
    sets=[zero,old2,old4,old61,set(PINS)]
    assert [len(s) for s in sets]==[5,2,4,61,2] and set.union(*sets)==set(rmap)
    assert [sum(rmap[k]["terminal_rank"] for k in s) for s in sets]==[0,107006,2974064,158240103,621746898]
    print("fixed-U low-s qp3 j11 cumulative partition: 5 + 2 + 4 + 61 + 2 = 74 windows")
    return actual,stocks[31],plan,merged


def coverage(clips,needed):
    runs=[]
    for k in range(needed):
        if k in clips:
            continue
        if runs and runs[-1][1]==k:
            runs[-1][1]+=1
        else:
            runs.append([k,k+1])
    return runs


def load_spools(parts):
    loaded={k:{} for k in PINS}
    for part in parts:
        assert part.is_dir()
        for p in part.glob("*.clip.json"):
            frame=parse(p)
            r=frame["receipt"]
            key=tuple(r["key"])
            k=r["clip"]
            assert p.name==f"{key[0]}-{key[1]}-{k:05d}.clip.json"
            assert k not in loaded[key],f"duplicated {key,k}"
            loaded[key][k]=(p,frame)
    return loaded


def check_fold(loaded,plan_hash,M,plan,published):
    result=[]
    for row in plan["windows"]:
        key=tuple(row["key"])
        a,b,n=row["native"]
        clips=loaded[key]
        missing=coverage(clips,row["clips"])
        assert not missing and len(clips)==1778,(key,missing)
        visits=[0]*4
        counts=Counter()
        by_mask=defaultdict(lambda:1)
        stock_product,start,prev_u,prev_e=1,0,None,None
        commitments=[]
        for i,(p,frame) in sorted(clips.items()):
            rec=frame["receipt"]
            assert digest(raw(rec))==frame["receipt_sha256"]
            assert rec["plan_sha256"]==plan_hash and rec["cover"]==[31]
            lo,end=i*2**39,min(n,(i+1)*2**39)
            assert lo==start and lo<end and rec["index"]==[lo,end-1]
            u=[a+b*lo,a+b*(end-1)]
            e=[F*x for x in u]
            assert rec["u"]==u and rec["e"]==e and EL<=e[0]<=e[1]<=EU
            if i:
                assert (u[0],e[0])==(prev_u+b,prev_e+F*b)
            start,prev_u,prev_e=end,u[1],e[1]
            assert rec["stream_bytes"]==9*rec["terminal"]
            x,y=rec["stream_sha256"]
            assert x==y and len(x)==64 and len(bytes.fromhex(x))==32
            atom_hash=digest(raw(rec["atoms"]))
            assert rec["atom_sha256"]==[atom_hash,atom_hash]
            single=1
            for tag,c,s in rec["atoms"]:
                assert tag==32 and c>0 and 0<=int(s,16)<M
                single=single*int(s,16)%M
                by_mask[tag]=by_mask[tag]*int(s,16)%M
                counts[tag]+=c
            assert sum(z[1] for z in rec["atoms"])==rec["terminal"]
            assert single==int(rec["product"],16) and gcd(single,M)==int(rec["gcd"],16)
            visits=[i+j for i,j in zip(visits,rec["visits"],strict=True)]
            stock_product=stock_product*single%M
            commitments.append([i,digest(raw(frame)),x])
        assert start==n and prev_u==a+b*(n-1) and prev_e==F*prev_u
        assert counts==Counter({m:c for m,_,_,_,c in row["masks"]}) and visits==row["visits"]
        g=gcd(stock_product,M)
        assert prod(by_mask.values())%M==stock_product and g==1
        result.append(dict(key=list(key),cover=[31],modulus_bits=M.bit_length(),clips=len(clips),
                           expected_clips=row["clips"],missing=[],visits=visits,
                           terminal=sum(counts.values()),expected_terminal=row["terminal_rank"],
                           complete=True,status="excluded",whole_gcd=f"{g:x}",whole_product=f"{stock_product:x}",
                           atoms=[[m,counts[m],f"{by_mask[m]:x}"] for m in sorted(counts)],
                           clip_commitment_sha256=digest(raw(commitments))))
        print("signed fold", key, "clips",len(clips),"terminal",sum(counts.values()),
              "gcd",g,"commitment",result[-1]["clip_commitment_sha256"])
    complete=dict(schema=plan["schema"],plan_sha256=plan_hash,unique_clips=sum(x["clips"] for x in result),windows=result)
    assert raw(complete)==raw(published)
    print("byte-identical complete j11 two-sign merge",digest(raw(complete)))


if __name__=="__main__":
    assert __debug__
    p=ArgumentParser()
    p.add_argument("--spools",nargs="+",type=Path)
    p.add_argument("--drop-last",action="store_true")
    a=p.parse_args()
    plan_hash,modulus,plan,published=domain()
    if a.spools:
        fold=load_spools(a.spools)
        check_fold(fold,plan_hash,modulus,plan,published)
        if a.drop_last:
            reduced=load_spools(a.spools[:-1])
            got={k:coverage(v,1778) for k,v in reduced.items()}
            assert got=={(1,1):[],(1,17):[[1500,1778]]}
            print("missing-scope control excludes completion of (1,17); absent [1500,1778)")
