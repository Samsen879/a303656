"""Independent fold of published j10 receipts and single-clip omission test."""
from collections import Counter,defaultdict
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parent
E=ROOT/"sources/2787/evidence"
R=ROOT/"sources/2785/exact.json"
F=44207255603145529268429377537
EL=6052340913597920775225260228174851431103096879347420921089
EU=6182504721181719864649965336131991909024182184542026695705
PLAN="87399f164b892281f3042c840aebf236413b489c647ca78dc24b94b63034be0c"
RESULT="05697830e8bf1ee2c00f222c4a544f39fc024427ffda6a0d6a120e76e3287242"


def raw(v):
    return (json.dumps(v,sort_keys=True,separators=(",",":"))+"\n").encode()


def sha(v):
    return sha256(v).hexdigest()


def load(p):
    b=p.read_bytes(); x=json.loads(b)
    assert raw(x)==b,p
    return x


def receipts(rank,plan,stocks):
    out={}
    rankmap={tuple(r["key"]):r for r in rank["windows"]}
    a={tuple(w["key"]):w for w in plan["whole_windows"]}
    b={tuple(z["window"]["key"]):(z["window"],z["clips"]) for z in plan["reference_only"]}
    assert not set(a).intersection(b)
    keys={**a,**{k:w for k,(w,_) in b.items()}}
    for p in (E/"spool").glob("*.json"):
        frame=load(p); r=frame["receipt"]
        k=tuple(r["key"]); i=r["clip"]; w=keys[k]
        assert w==rankmap[k]
        assert sha(raw(r))==frame["sha256"] and r["plan_sha256"]==PLAN
        assert r["role"]==("whole" if k in a else "control")
        assert p.name==f"{r['role']}-{k[0]}-{k[1]}-{i:05d}.json"
        assert k in a or i in b[k][1]
        x,step,n=w["native"]
        width=w["clip_width"]
        lo,hi=i*width,min(n,(i+1)*width)-1
        assert 0<=lo<=hi<n and r["index"]==[lo,hi] and step==32*3**21
        u=[x+step*lo,x+step*hi]; e=[F*k[0]*v for v in u]
        assert (u,e)==(r["u"],r["e"]) and EL<=e[0]<=e[1]<=EU
        assert F*k[0]*x%96==k[1]
        cover=set(w["cover"]["blocks"])
        assert set(r["cover"])==cover and all(cover.intersection(z) for z in w["cover"]["edges"])
        M=prod(stocks[j] for j in cover)
        assert r["modulus_bits"]==M.bit_length()
        assert r["stream_hashes"][0]==r["stream_hashes"][1] and len(bytes.fromhex(r["stream_hashes"][0]))==32
        assert r["terminal_bytes"]==9*r["terminal"]
        assert r["atom_hashes"]==[sha(raw(r["atoms"]))]*2
        assert r["terminal"]==sum(h for _,h,_ in r["atoms"])
        p0=prod(int(z,16) for _,_,z in r["atoms"])%M
        assert int(r["product"],16)==p0 and int(r["gcd"],16)==gcd(p0,M)
        assert (k,i) not in out
        out[k,i]=(r,M,sha(raw(frame)))
    assert len(out)==13
    return out


def fold(plan,R,exclude=()):
    whole=[];controls=[]
    for w in plan["whole_windows"]:
        k=tuple(w["key"])
        present=[i for i in range(w["clips"]) if (k,i) in R and (k,i) not in exclude]
        omitted=sorted(set(range(w["clips"]))-set(present))
        basic=dict(key=list(k),clips=len(present),expected_clips=w["clips"],missing=omitted)
        if omitted:
            whole.append(dict(basic,status="open",gcd=None))
            continue
        counts=Counter();prods=defaultdict(lambda:1); visits=[0]*4; cap=[]
        p=1;next_index=0
        x,d,n=w["native"]; elo=ehi=None
        for i in present:
            r,M,h=R[k,i]
            assert r["index"][0]==next_index
            if i:
                assert r["e"][0]==ehi+F*k[0]*d
            else:
                elo=r["e"][0]
            next_index=r["index"][1]+1; ehi=r["e"][1]
            p=p*int(r["product"],16)%M
            for t,c,z in r["atoms"]:
                counts[t]+=c
                prods[t]=prods[t]*int(z,16)%M
            visits=[v+b for v,b in zip(visits,r["visits"],strict=True)]
            cap.append([i,h,r["stream_hashes"][0]])
        assert next_index==n and sum(counts.values())==w["terminal"]
        assert counts==Counter({a:e for a,_,_,_,e in w["masks"] if e}) and visits==w["visits"]
        assert p==prod(prods.values())%M and gcd(p,M)==1
        whole.append(dict(basic,status="excluded",gcd="1",cover=w["cover"]["blocks"],modulus_bits=M.bit_length(),
                          terminal=sum(counts.values()),visits=visits,product=f"{p:x}",
                          atom_counts=[list(a) for a in sorted(counts.items())],e_bounds=[elo,ehi],
                          clip_commitment_sha256=sha(raw(cap))))
    for c in plan["reference_only"]:
        k=tuple(c["window"]["key"])
        for i in c["clips"]:
            r,M,h=R[k,i]
            controls.append(dict(key=list(k),clip=i,index=r["index"],e=r["e"],terminal=r["terminal"],
                                 stream_sha256=r["stream_hashes"][0],receipt_sha256=h))
    return dict(phase=10,plan_sha256=PLAN,whole_windows=whole,reference_only=controls,
                whole_excluded=sum(r["status"]=="excluded" for r in whole))


def main():
    rank=load(R);plan=load(E/"plan.json");pub=load(E/"result.json")
    assert sha(raw(plan))==PLAN and sha(raw(pub))==RESULT
    assert rank["phase"]==plan["phase"]==pub["phase"]==10
    stocks={j:int(v,16) for j,v in load(E/"stocks.json")}
    allstock=prod(stocks.values())
    for j,order,bits,h in plan["stock_blocks"]:
        p=stocks[j]
        assert gcd(p,allstock//p)==1 and p.bit_length()==bits and sha(f"{p:x}".encode())==h
        assert pow(3,order,p)==1
        assert all(gcd(pow(3,order//d,p)-1,p)==1 for d in range(2,order+1)
                   if order%d==0 and all(d%c for c in range(2,isqrt(d)+1)))
    Rr=receipts(rank,plan,stocks)
    full=fold(plan,Rr)
    assert raw(full)==raw(pub) and full["whole_excluded"]==8
    assert sum(w["terminal"] for w in full["whole_windows"])==433091
    assert sum(w["clips"] for w in full["whole_windows"])==9
    drop=fold(plan,Rr,{((149873,17),1)})
    row=next(x for x in drop["whole_windows"] if x["key"]==[149873,17])
    assert row==dict(key=[149873,17],clips=1,expected_clips=2,missing=[1],status="open",gcd=None)
    assert drop["whole_excluded"]==7
    previous={tuple(x["key"]):x for x in rank["controls"] if x["complete"] and x["gcd"]=="1"}
    assert set(previous)=={(1326817,17)} and previous[1326817,17]["terminal"]==2120
    all_windows={tuple(x["key"]):x for x in rank["windows"]}
    assert len(all_windows)==74 and sum(x["clips"] for x in all_windows.values() if x["terminal"])==39623
    assert sum(x["terminal"] for x in all_windows.values())==7047693864
    nonempty={k for k,w in all_windows.items() if w["terminal"]}
    new={tuple(x["key"]) for x in full["whole_windows"]}
    assert not new.intersection(previous) and new|set(previous)<=nonempty
    k=(1326817,17)
    assert previous[k]["index"]==[0,all_windows[k]["native"][2]-1]
    prior_product=int(previous[k]["product"],16)
    assert previous[k]["modulus_bits"]==allstock.bit_length()==35505
    assert 0<=prior_product<allstock and gcd(prior_product,allstock)==1
    assert previous[k]["terminal"]==all_windows[k]["terminal"]
    assert len(nonempty)==69 and len(nonempty-new-set(previous))==60
    print("byte-identical independent fold",RESULT, "8 whole windows, 9 clips, 433091 terminals")
    print("omitted (149873,17) clip 1: open, null gcd, seven complete exclusions")
    print("j10 fixed ledger: 74 signed windows; 5 empty, 9 nonempty excluded, 60 nonempty remain")


if __name__=="__main__":
    main()
