#!/usr/bin/env python3
"""Cold fold for the frozen tail and one conditionally admitted next block."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

R = run_path(str(Path(__file__).with_name("resume17.py")))
A,P = R["A"],R["P"]
canonical,decode,sha = (A[k] for k in ("canonical","decode","sha"))
KEY,TAIL,NEXT,CAL_CLIPS,HARD,TARGET,BATCH = (R[k] for k in ("KEY","TAIL","NEXT","CAL_CLIPS","HARD","TARGET","BATCH"))


def read(path):
    return decode(path.read_bytes())


def optional(path):
    return read(path) if path.is_file() else None


def receipt_helper(prior):
    with ZipFile(prior) as z:
        source=z.read("audit_sign17.py")
    assert sha(source)=="9c80e2debfaa64c2d63d396d932ecc2d35b3b9849c144c178e1fa65b998b03eb"
    helper={"__name__":"pinned_receipt_verifier","__file__":str(Path(__file__).with_name("audit_sign17.py"))}
    exec(compile(source,"<pinned original receipt checks>","exec"),helper)
    return helper


def stage(a,name,span,plan,left,block,starts,h,charge):
    root=a.spools/name
    lo,hi=span
    assert (root/"plan.json").read_bytes()==canonical(plan)
    ph=sha(canonical(plan))
    if name=="tail":
        assert ph==A["PLAN"]
    row=plan["whole_windows"][0]
    names=sorted(p.name for p in (root/"clips").glob("whole-*.json"))
    count=len(names)
    assert count<=hi-lo and names==[f"whole-1-17-{i:05d}.json" for i in range(lo,lo+count)]
    cal=optional(root/"calibration.json")
    metrics=optional(root/"metrics.json")
    if cal:
        assert name=="next" and count>=CAL_CLIPS and cal["range"]==[lo,lo+CAL_CLIPS]
        times=cal["batch_us"]
        assert len(times)==CAL_CLIPS//BATCH and min(times)>0 and charge<cal["elapsed_us"]<HARD*10**6
        want=R["project"](cal["elapsed_us"],max(times[1:]),hi-lo-CAL_CLIPS,R["PACKED_US"])
        assert cal["projected_us"]==want and cal["admitted"]==(want<TARGET*10**6 and P["fits_rss"](cal["rss_kib"]))
    if name=="next" and count>CAL_CLIPS:
        assert cal and cal["admitted"]
    if metrics:
        vals=metrics["batch_us"]
        assert metrics["verified"]==count==len(vals)*BATCH
        assert all(t>0 for t in vals) and metrics["max_batch_us"]==max(vals,default=0)
        assert charge<metrics["elapsed_us"]<HARD*10**6 and P["fits_rss"](metrics["rss_kib"])
        assert all(v>=0 for v in metrics["phase_us"]) and len(metrics["phase_us"])==4
        assert (metrics["stop"]=="finished")== (count==hi-lo)
        if count<hi-lo:
            assert metrics["stop"] in ("deadline_or_rss","forecast_or_rss")
        if cal:
            assert cal["batch_us"]==vals[:CAL_CLIPS//BATCH] and cal["elapsed_us"]<=metrics["elapsed_us"]
    by_tag,per=Counter(),defaultdict(lambda:1)
    term,value,included,packed=0,1,[],[]
    joined=sha256()
    for i,file in enumerate(names,lo):
        raw=(root/"clips"/file).read_bytes()
        box=decode(raw)
        q=box["receipt"]
        assert box["sha256"]==sha(canonical(q))
        t,r=h["verify_receipt"](row,plan,ph,block,q,i)
        x,y=q["index"]
        lengths=[1+(y-j)//P["WORD"] for s in starts if (j:=x+(s-x)%P["WORD"])<=y]
        assert sum(lengths)==q["visits"][0] and sum((v+255)//256 for v in lengths)==q["visits"][3]
        assert left["index"][1]+1==x and left["e"][1]+plan["route"]["exponent_stride"]==q["e"][0]
        left=q
        if i==a.omit:
            continue
        included.append(i)
        term+=t
        value=value*r%block
        for tag,c,num in q["atoms"]:
            by_tag[tag]+=c
            per[tag]=per[tag]*int(num,16)%block
        if q["packed_reference"]:
            packed.append(i)
        joined.update(bytes.fromhex(sha(raw)))
    assert term==sum(by_tag.values()) and value==prod(per.values())%block
    out=dict(assigned_range=span,plan_sha256=ph,sealed_ranges=h["intervals"](included),
             verified_clips=len(included),verified_terminal=term,covered_product=format(value,"x"),
             covered_product_gcd=format(gcd(block,value),"x"),packed_reference_clips=packed,
             per_mask_products=[[t,by_tag[t],format(per[t],"x")] for t in sorted(by_tag)],
             receipts_sha256=joined.hexdigest(),calibration=cal,metrics=metrics)
    return out,included,count,value


def audit(a):
    old,frozen,proof,route,stocks=A["check"](a)
    if a.predecessor_only:
        print(canonical(old).decode(),end="")
        return
    assert read(a.spools/"archive_authentication.json")==proof
    identity=read(a.spools/"run_identity.json")
    assert (identity["key"],identity["tail"],identity["permitted_next"],identity["hard_seconds"],
            identity["forecast_seconds"],identity["serial_workers"],identity["frozen_plan_sha256"])==(
        KEY,TAIL,NEXT,HARD,TARGET,1,A["PLAN"])
    bins=identity["executables_sha256"]
    assert set(bins)=={"legacy","packed","eight","six","six_scan"} and all(len(bytes.fromhex(h))==32 for h in bins.values())
    charge=identity["startup_charge_us"]
    if charge:
        startup=a.spools.parent/"evidence_startup"
        first=read(startup/"wave.json")
        assert first["return_code"]==1 and 0<first["elapsed_us"]<charge<HARD*10**6
        assert charge>=first["elapsed_us"]+10**6 and not list(startup.rglob("whole-*.json"))
        assert read(startup/"archive_authentication.json")==proof
    h=receipt_helper(a.prior)
    assert read(a.spools/"signed_route.json")==route and read(a.spools/"stocks.json")==stocks
    block=h["verify_stock"](stocks,frozen["stock_blocks"])[31]
    row=frozen["whole_windows"][0]
    seam=[old["last_included"],*[P["named_bounds"](row,i) for i in (2336,2399,2400,3439,3440)]]
    assert read(a.spools/"seams.json")==seam
    for left,right in zip(seam[::2],seam[1::2],strict=True):
        assert left["index"][1]+1==right["index"][0]
        assert left["e"][1]+frozen["route"]["exponent_stride"]==right["e"][0]
    base,step,n=row["native"]
    gates={p:set(rs) for p,rs in route["gate_data"] if p in (7,11,13,17,19)}
    tags=dict(route["tags"])
    starts=[i for i in range(P["WORD"]) if i%323 in tags and all((base+step*i)%p in rs for p,rs in gates.items())]
    assert len(starts)==route["starts"]==2304 and sha(canonical(starts))==route["starts_sha256"]
    assert sum(1+(n-1-i)//P["WORD"] for i in starts)==route["prefix_visits"]
    tail=stage(a,"tail",TAIL,frozen,seam[0],block,starts,h,charge)
    parts=[tail]
    admission=optional(a.spools/"next_decision.json")
    new_plan=(a.spools/"next"/"plan.json").is_file()
    if admission:
        metrics=tail[0]["metrics"]
        assert tail[2]==64 and metrics["stop"]=="finished"
        assert metrics["elapsed_us"]<=admission["elapsed_us"]<HARD*10**6
        assert admission==R["decision"](admission["elapsed_us"],metrics)
        end=read(a.spools/"tail/clips/whole-1-17-02399.json")["receipt"]
        assert end["plan_sha256"]==A["PLAN"] and end["packed_reference"]
        assert new_plan==admission["admitted"]
    else:
        assert not new_plan
    if new_plan:
        parts.append(stage(a,"next",NEXT,R["next_plan"](frozen),seam[2],block,starts,h,charge))
        cal=parts[1][0]["calibration"]
        if cal:
            assert cal["elapsed_us"]>admission["elapsed_us"]
    wave=optional(a.spools/"wave.json")
    if wave:
        assert charge<wave["elapsed_us"]<=HARD*10**6
        assert all(p[0]["metrics"] is None or p[0]["metrics"]["elapsed_us"]<=wave["elapsed_us"] for p in parts)
    assert len(list(a.spools.rglob("whole-*.json")))==sum(p[2] for p in parts)
    included=list(range(2336))+[i for p in parts for i in p[1]]
    assert included==sorted(set(included))
    assert a.omit is None or 2336<=a.omit<2336+sum(p[2] for p in parts)
    missing=sorted(set(range(P["WHOLE"]))-set(included))
    assert missing
    product=int(old["covered_product"],16)*prod(p[3] for p in parts)%block
    counts,per=Counter(),defaultdict(lambda:1)
    for q in (old,*[p[0] for p in parts]):
        for t,c,v in q["per_mask_products"]:
            counts[t]+=c
            per[t]=per[t]*int(v,16)%block
    term=sum(counts.values())
    assert term==old["verified_terminal"]+sum(p[0]["verified_terminal"] for p in parts)
    assert product==prod(per.values())%block
    out=dict(key=KEY,phase=10,archive_authentication=proof,tail=tail[0],next_decision=admission,
             next=parts[1][0] if len(parts)==2 else None,verified_clips=len(included),verified_terminal=term,
             sealed_ranges=h["intervals"](included),whole_clips=P["WHOLE"],whole_status="open",
             whole_gcd=None,whole_excluded=False,whole_missing_ranges=h["intervals"](missing),
             covered_product=format(product,"x"),covered_product_gcd=format(gcd(product,block),"x"),
             per_mask_products=[[t,counts[t],format(per[t],"x")] for t in sorted(counts)],
             packed_reference_clips=old["packed_reference_clips"]+[i for p in parts for i in p[0]["packed_reference_clips"]],
             last_included=P["named_bounds"](row,included[-1]),route=frozen["route"],seams=seam,
             startup_charge_us=charge,wave=wave,omitted_control_clip=a.omit,j10_ledger=old["j10_ledger"])
    print(canonical(out).decode(),end="")


if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    for n in ("rank","sample","ledger","prior","second","spools"):
        p.add_argument("--"+n,required=True,type=Path)
    p.add_argument("--omit",type=int)
    p.add_argument("--predecessor-only",action="store_true")
    audit(p.parse_args())
