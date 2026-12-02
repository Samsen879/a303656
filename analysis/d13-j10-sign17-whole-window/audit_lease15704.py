#!/usr/bin/env python3
"""Cold cumulative and omission folds for a single admitted signed lease."""
from argparse import ArgumentParser
from collections import Counter,defaultdict
from hashlib import sha256
from math import gcd,prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

W=run_path(str(Path(__file__).with_name("lease15704.py")))
L,P=W["L"],W["P"]
canonical,decode,sha=(W[k] for k in ("canonical","decode","sha"))
START,MIN,MAX,CAL,BATCH,HARD,TARGET=(W[k] for k in ("START","MIN_CLIPS","MAX_CLIPS","CAL_CLIPS","BATCH","HARD","TARGET"))


def read(path):
    return decode(path.read_bytes())


def maybe(root,name):
    path=root/name
    return read(path) if path.is_file() else None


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
    assert 0<ident["authentication_peak_rss_kib"]<=96*1024
    bins=ident["executables_sha256"]
    assert set(bins)=={"legacy","packed","eight","six","six_scan"} and all(len(bytes.fromhex(v))==32 for v in bins.values())
    assert read(root/"stocks.json")==stocks and read(root/"signed_route.json")==route
    with ZipFile(a.prior) as prior:
        h=L["cold_helpers"](prior)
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
        assert metrics["verified"]==count and len(batch)==W["batch_count"](count) and all(v>0 for v in batch)
        assert count%BATCH==0 or count==MAX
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

    included,packed=[],[]
    terms,product=0,1
    counts,per=Counter(),defaultdict(lambda:1)
    joined=sha256()
    last=(None,None)
    seam=old["last_included"]
    native_endpoints=[]
    omitted_terms=0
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
        if i in (lo,lo+count-1):
            native_endpoints.append(dict(receipt_sha256=last[1],positions=u-l+1,
                **{k:q[k] for k in ("clip","index","u","e","terminal","stream_hashes","atoms","packed_reference")}))
        if i==a.omit:
            omitted_terms=t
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
    original_first=P["named_bounds"](row,0)
    original_last=P["named_bounds"](row,whole-1)
    if count==MAX:
        assert hi==whole and native_endpoints[0]["clip"]==START
        assert {k:native_endpoints[-1][k] for k in original_last}==original_last
        assert original_last["positions"]==213650946234 and original_last["index"][1]==n-1
        assert original_last["e"][1]==6182504721181719859612508715470539247832421346645552661905
        assert native_endpoints[-1]["packed_reference"]==end["packed"]
        assert native_endpoints[0]["packed_reference"] is not None
        assert all_terms+omitted_terms==row["terminal"]
    covered_gcd=gcd(all_value,block)
    complete=not missing
    if complete:
        assert all_clips==list(range(whole)) and a.omit is None and count==MAX
        assert all_terms==row["terminal"]
    excluded=complete and covered_gcd==1
    ledger=old["j10_ledger"]
    assert ledger==dict(nonempty_excluded=68,empty=5,open=1)
    if excluded:
        ledger=dict(nonempty_excluded=69,empty=5,open=0)
    stage=dict(assigned_range=lease["assigned_range"],plan_sha256=ph,sealed_ranges=interval(included),
               verified_clips=len(included),verified_terminal=terms,covered_product=format(product,"x"),
               covered_product_gcd=format(gcd(product,block),"x"),packed_reference_clips=packed,
               receipts_sha256=joined.hexdigest(),end_control=end,calibration=cal,metrics=metrics,
               native_endpoint_receipts=native_endpoints)
    out=dict(key=[1,17],phase=10,archive_authentication=proof,lease=lease,stage=stage,
               verified_clips=len(all_clips),verified_terminal=all_terms,sealed_ranges=interval(all_clips),
               whole_clips=whole,whole_status="excluded" if excluded else "complete" if complete else "open",
               whole_gcd=format(covered_gcd,"x") if complete else None,whole_excluded=excluded,
               original_endpoints=[original_first,original_last],block31_sha256=route["stock31_sha256"],
               whole_missing_ranges=missing,covered_product=format(all_value,"x"),
               covered_product_gcd=format(gcd(all_value,block),"x"),
               per_mask_products=[[tag,counts[tag],format(per[tag],"x")] for tag in sorted(counts)],
               packed_reference_clips=old["packed_reference_clips"]+packed,
               last_included=P["named_bounds"](row,all_clips[-1]),route=base["route"],wave=wave,authentication_peak_rss_kib=ident["authentication_peak_rss_kib"],
               omitted_control_clip=a.omit,j10_ledger=ledger)
    print(canonical(out).decode(),end="")


if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    for n in ("rank","sample","ledger","prior","second","third","fourth","fifth","sixth","seventh","eighth","ninth","tenth","eleventh","twelfth","thirteenth","fourteenth","fifteenth","sixteenth","spools"):
        p.add_argument("--"+n,required=True,type=Path)
    p.add_argument("--omit",type=int)
    p.add_argument("--predecessor-only",action="store_true")
    audit(p.parse_args())
