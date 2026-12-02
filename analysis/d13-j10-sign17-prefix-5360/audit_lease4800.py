#!/usr/bin/env python3
"""Cold cumulative and omission folds for a single admitted signed lease."""
from argparse import ArgumentParser
from collections import Counter,defaultdict
from hashlib import sha256
from math import gcd,prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

W=run_path(str(Path(__file__).with_name("lease4800.py")))
L,P=W["L"],W["P"]
canonical,decode,sha=(W[k] for k in ("canonical","decode","sha"))
START,MIN,MAX,CAL,BATCH,HARD,TARGET=(W[k] for k in ("START","MIN_CLIPS","MAX_CLIPS","CAL_CLIPS","BATCH","HARD","TARGET"))


def read(path):
    return decode(path.read_bytes())


def maybe(root,name):
    path=root/name
    return read(path) if path.is_file() else None


def helper(prior):
    with ZipFile(prior) as z:
        source=z.read("audit_sign17.py")
    assert sha(source)=="9c80e2debfaa64c2d63d396d932ecc2d35b3b9849c144c178e1fa65b998b03eb"
    h={"__name__":"pinned_receipt_checks","__file__":str(Path(__file__).with_name("audit_sign17.py"))}
    exec(compile(source,"<pinned original receipt checks>","exec"),h)
    return h


def audit(a):
    old,base,stocks,route,proof=L["check"](a)
    if a.predecessor_only:
        print(canonical(old).decode(),end="")
        return
    root=a.spools
    assert read(root/"archive_authentication.json")==proof
    ident=read(root/"run_identity.json")
    assert (ident["key"],ident["start"],ident["permitted_clips"],ident["serial_workers"],ident["hard_seconds"],
            ident["forecast_seconds"],ident["reference_archive_sha256"],ident["reference_certificate_sha256"])==(
        [1,17],START,[MIN,MAX],1,HARD,TARGET,L["THIRD"],L["CERT"])
    assert ident["authentication_address_space_mib"]==96
    assert 0<=ident["startup_charge_us"]<HARD*10**6
    bins=ident["executables_sha256"]
    assert set(bins)=={"legacy","packed","eight","six","six_scan"} and all(len(bytes.fromhex(v))==32 for v in bins.values())
    assert read(root/"stocks.json")==stocks and read(root/"signed_route.json")==route
    h=helper(a.prior)
    interval=h["intervals"]
    block=h["verify_stock"](stocks,base["stock_blocks"])[31]
    row=base["whole_windows"][0]
    a0,b,n=row["native"]
    tags=dict(route["tags"])
    gates={p:set(rs) for p,rs in route["gate_data"] if p in (7,11,13,17,19)}
    word=P["WORD"]
    starts=[i for i in range(word) if i%323 in tags and all((a0+b*i)%p in rs for p,rs in gates.items())]
    assert len(starts)==route["starts"]==2304 and sha(canonical(starts))==route["starts_sha256"]
    assert sum(1+(n-1-i)//word for i in starts)==route["prefix_visits"]
    lease=read(root/"lease.json")
    assert lease==W["choose"](lease["elapsed_us"],proof["measured"],lease["rss_kib"])
    assert 0<lease["elapsed_us"]<HARD*10**6
    plan_path=root/"plan.json"
    assert plan_path.is_file()==lease["admitted"]
    plan=W["plan_for"](base,lease) if lease["admitted"] else None
    ph=sha(canonical(plan)) if plan else None
    if plan:
        assert canonical(plan)==plan_path.read_bytes()
        assert plan["left_seam"]==old["last_included"]
        lo,hi=lease["assigned_range"]
        assert lo==START and MIN<=hi-lo<=MAX and lease["projected_us"]<TARGET*10**6
    else:
        lo=hi=START
    path=root/"clips"
    names=sorted(f.name for f in path.glob("whole-*.json"))
    count=len(names)
    assert count<=hi-lo and names==[f"whole-1-17-{i:05d}.json" for i in range(lo,lo+count)]
    assert count==len(list(root.rglob("whole-*.json")))
    assert a.omit is None or lo<=a.omit<lo+count
    cal,metrics,wave,end=(maybe(root,n) for n in ("calibration.json","metrics.json","wave.json","end_control.json"))
    if cal:
        batch=cal["batch_us"]
        assert cal["range"]==[lo,lo+CAL] and len(batch)==CAL//BATCH and min(batch)>0 and count>=CAL
        assert lease["elapsed_us"]<cal["elapsed_us"]<HARD*10**6
        want=W["project_cal"](cal["elapsed_us"],max(batch[1:]),hi-lo-CAL)
        assert cal["projected_us"]==want and cal["admitted"]==(want<TARGET*10**6 and P["fits_rss"](cal["rss_kib"]))
    if count>CAL:
        assert cal and cal["admitted"]
    if metrics:
        batch=metrics["batch_us"]
        assert metrics["verified"]==count==len(batch)*BATCH and all(v>0 for v in batch)
        assert metrics["max_batch_us"]==max(batch,default=0)
        assert (metrics["stop"]=="finished")==(count==hi-lo)
        if count<hi-lo:
            assert metrics["stop"] in ("deadline_or_rss","forecast_or_rss")
        assert P["fits_rss"](metrics["rss_kib"]) and lease["elapsed_us"]<metrics["elapsed_us"]<HARD*10**6
        if cal:
            assert cal["batch_us"]==batch[:CAL//BATCH] and cal["elapsed_us"]<=metrics["elapsed_us"]
    if wave:
        assert lease["elapsed_us"]<wave["elapsed_us"]<=HARD*10**6
        if metrics:
            assert metrics["elapsed_us"]<=wave["elapsed_us"]

    accounting=maybe(root,"guard_accounting.json")
    if accounting:
        here=Path(__file__)
        raw_charge=here.with_name("startup_charge.json").read_bytes()
        charge=decode(raw_charge)
        assert accounting["startup_charge_sha256"]==sha(raw_charge)
        assert accounting["earlier_source_sha256"]==sha(here.with_name("archive4800.py").read_bytes())
        assert accounting["recorded_anchor_ns"]==charge["anchor_ns"]
        assert accounting["recorded_startup_charge_us"]==charge["charged_us"]
        assert charge["charged_us"]==(charge["measured_at_ns"]-charge["anchor_ns"]+999)//1000+1_000_000
        assert wave and accounting["initial_preflight_native_clips"]==0
        assert accounting["recorded_startup_charge_us"]==ident["startup_charge_us"]
        assert accounting["earlier_anchor_ns"]<=accounting["recorded_anchor_ns"]
        extra=(accounting["recorded_anchor_ns"]-accounting["earlier_anchor_ns"]+999)//1000
        assert accounting["additional_charge_us"]==extra
        assert accounting["reconciled_elapsed_us"]==wave["elapsed_us"]+extra<HARD*10**6
        assert cal and accounting["reconciled_calibration_projected_us"]==cal["projected_us"]+extra<TARGET*10**6
        assert accounting["elapsed_at_observed_completion_us"]>=0
        assert max(accounting["reconciled_elapsed_us"],accounting["elapsed_at_observed_completion_us"])<HARD*10**6

    included,packed=[],[]
    terms,product=0,1
    counts,per=Counter(),defaultdict(lambda:1)
    joined=sha256()
    last=(None,None)
    seam=old["last_included"]
    for i,name in enumerate(names,lo):
        raw=(path/name).read_bytes()
        box=decode(raw)
        q=box["receipt"]
        assert box["sha256"]==sha(canonical(q))
        t,r=h["verify_receipt"](row,plan,ph,block,q,i)
        l,u=q["index"]
        lengths=[1+(u-j)//word for s in starts if (j:=l+(s-l)%word)<=u]
        assert sum(lengths)==q["visits"][0] and sum((v+255)//256 for v in lengths)==q["visits"][3]
        assert seam["index"][1]+1==l and seam["e"][1]+base["route"]["exponent_stride"]==q["e"][0]
        seam=q
        last=q,sha(raw)
        if i==a.omit:
            continue
        included.append(i)
        terms+=t
        product=product*r%block
        for tag,c,v in q["atoms"]:
            counts[tag]+=c
            per[tag]=per[tag]*int(v,16)%block
        if q["packed_reference"]:
            packed.append(i)
        joined.update(bytes.fromhex(sha(raw)))
    assert terms==sum(counts.values()) and product==prod(per.values())%block
    if end:
        q,rh=last
        assert q and (end["clip"],end["plan_sha256"],end["receipt_sha256"])==(q["clip"],ph,rh)
        assert lease["elapsed_us"]<end["elapsed_before_us"]<HARD*10**6
        if metrics:
            assert end["elapsed_before_us"]<=metrics["elapsed_us"]
        packed_end=dict(stream_sha256=q["stream_hashes"][0],atom_sha256=q["atom_hashes"][0],
                        prime_words=q["visits"][3],terminal=q["terminal"])
        if end["kind"]=="in_receipt":
            assert end["packed"]==q["packed_reference"]==packed_end
        elif end["kind"]=="sidecar":
            assert q["packed_reference"] is None and end["packed"]==packed_end
            assert end["elapsed_before_us"]+W["PACKED_US"]<(HARD-4)*10**6
            if q["clip"]!=a.omit:
                packed.append(q["clip"])
        else:
            assert end["kind"]=="unavailable_under_guard" and end["packed"] is None and q["packed_reference"] is None
    if count==hi-lo and count:
        assert end and end["kind"]=="in_receipt"
    all_clips=list(range(START))+included
    assert all_clips==sorted(set(all_clips))
    all_terms=old["verified_terminal"]+terms
    all_value=int(old["covered_product"],16)*product%block
    for tag,c,v in old["per_mask_products"]:
        counts[tag]+=c
        per[tag]=per[tag]*int(v,16)%block
    assert all_terms==sum(counts.values()) and all_value==prod(per.values())%block
    whole=P["WHOLE"]
    missing=interval(set(range(whole))-set(all_clips))
    assert missing
    stage=dict(assigned_range=lease["assigned_range"],plan_sha256=ph,sealed_ranges=interval(included),
               verified_clips=len(included),verified_terminal=terms,covered_product=format(product,"x"),
               covered_product_gcd=format(gcd(product,block),"x"),packed_reference_clips=packed,
               receipts_sha256=joined.hexdigest(),end_control=end,calibration=cal,metrics=metrics)
    out=dict(key=[1,17],phase=10,archive_authentication=proof,lease=lease,stage=stage,
               verified_clips=len(all_clips),verified_terminal=all_terms,sealed_ranges=interval(all_clips),
               whole_clips=whole,whole_status="open",whole_gcd=None,whole_excluded=False,
               whole_missing_ranges=missing,covered_product=format(all_value,"x"),
               covered_product_gcd=format(gcd(all_value,block),"x"),
               per_mask_products=[[tag,counts[tag],format(per[tag],"x")] for tag in sorted(counts)],
               packed_reference_clips=old["packed_reference_clips"]+packed,
               last_included=P["named_bounds"](row,all_clips[-1]),route=base["route"],wave=wave,guard_accounting=accounting,
               omitted_control_clip=a.omit,j10_ledger=old["j10_ledger"])
    print(canonical(out).decode(),end="")


if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    for n in ("rank","sample","ledger","prior","second","third","fourth","spools"):
        p.add_argument("--"+n,required=True,type=Path)
    p.add_argument("--omit",type=int)
    p.add_argument("--predecessor-only",action="store_true")
    audit(p.parse_args())
