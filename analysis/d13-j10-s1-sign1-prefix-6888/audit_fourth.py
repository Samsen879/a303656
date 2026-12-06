#!/usr/bin/env python3
"""Cold cumulative audit of the right-range resume and optional block."""
from argparse import ArgumentParser
from collections import Counter,defaultdict
from contextlib import redirect_stdout
from fnmatch import fnmatchcase
from hashlib import sha256
from io import StringIO
from json import loads
from math import ceil,gcd,prod
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile

PRIOR="e0f87ae92dca974c6c7347b25b64a488dcb663bd0fbffd28474e91c7232d2dbf"
CERT="ddb637e95e496661b07d71c5932625a55e35015d31918f171b379b6d37a11bbd"
PLAN="ef5ea1cff8f1b908919aeac1d19a2e3d8c77b6686f303b38f3d3c7664c1ba0b8"

def sha(data):
    return sha256(data).hexdigest()

class ZipView:
    """Minimal read-only path view for the exact pinned predecessor auditor."""
    def __init__(self,z,path):
        self.z,self.path=z,path
    def __truediv__(self,name):
        return ZipView(self.z,f"{self.path}/{name}")
    @property
    def name(self):
        return self.path.rsplit("/",1)[-1]
    def read_bytes(self):
        return self.z.read(self.path)
    def is_file(self):
        return self.path in self.z.namelist()
    def glob(self,pattern):
        prefix=self.path+"/"
        for name in self.z.namelist():
            if name.startswith(prefix):
                rest=name[len(prefix):]
                if "/" not in rest and fnmatchcase(rest,pattern):
                    yield ZipView(self.z,name)
    def __lt__(self,other):
        return self.path<other.path

def prove_prior(a,z):
    raw=z.read("range_certificate.json")
    assert sha(raw)==CERT
    n={"__name__":"pinned_third_audit"}
    exec(compile(z.read("audit_third.py"),"<pinned third audit>","exec"),n)
    n["archive_manifest"](z)
    assert z.read("rank.json")==a.rank.read_bytes()
    assert z.read("sampled_harness.zip")==a.sample.read_bytes()
    buffer=StringIO()
    with redirect_stdout(buffer):
        n["audit"](SimpleNamespace(rank=a.rank,sample=a.sample,first=a.first,predecessor=a.second,
                                   spools=ZipView(z,"evidence"),omit=None))
    assert buffer.getvalue().encode()==raw
    old=n["decode"](raw,CERT)
    assert (old["key"],old["verified_clips"],old["verified_terminal"],old["sealed_ranges"],
            old["whole_status"],old["whole_gcd"],old["whole_missing_ranges"])==(
        [1,1],5312,928882898,[[0,5312]],"open",None,[[5312,16001]])
    p=n["decode"](z.read("evidence/plan.json"),PLAN)
    m=n["stock"](p,n["decode"](z.read("evidence/worker-1/stocks.json")))
    return n,old,p,m

def check_cal(a,n,stage,count,lo,hi):
    f=a.spools/f"{stage}_calibration.json"
    if not f.is_file():
        assert count<=32
        return None
    c=n["read"](f)
    assert c["stage"]==stage and c["range"]==[lo,lo+32] and min(c["batch_us"])>0 and len(c["batch_us"])==4
    assert c["projected_us"]==c["elapsed_us"]+((hi-lo-32)//8)*max(c["batch_us"])
    assert c["passes"]==(c["projected_us"]<840_000_000)
    if count>32:
        assert c["passes"]
    return c

def wave_metrics(a,n,stage,count,lo,hi):
    wave=a.spools/f"{stage}_wave.json"
    metric=a.spools/f"{stage}_metrics.json"
    w=n["read"](wave) if wave.is_file() else None
    m=n["read"](metric) if metric.is_file() else None
    if w:
        assert w["stage"]==stage and 0<w["elapsed_s"]<=900
    if m:
        assert (m["stage"],m["new_clips"],m["range"],m["skipped_clips"])==(
            stage,count,[lo,hi],32 if stage=="resume" else 0)
        rss=sum(m["rss_kib"])/1024+40
        assert 0<rss<=512 and m["elapsed_s"]<900
        if w:
            assert m["elapsed_s"]<=w["elapsed_s"]
        assert m["calibration"]==check_cal(a,n,stage,count,lo,hi)
    return w,m

def stage_fold(a,n,row,p,m,stage,folder,span):
    a0,b0=span
    ps=sha(n["canonical"](p))
    root=a.spools/folder
    names={q.name for q in root.glob("whole-*.json")}
    if names:
        assert n["stock"](p,n["read"](root/"stocks.json"))==m
    rec,vis,product,per=n["collect"](row,p,ps,span,m,lambda f:(root/f).read_bytes(),names,a.omit)
    assert vis==[j for j in range(a0,a0+len(names)) if j!=a.omit]
    cal=check_cal(a,n,stage,len(names),a0,b0)
    wave,metrics=wave_metrics(a,n,stage,len(names),a0,b0)
    return rec,vis,product,per,len(names),cal,wave,metrics

def audit(a):
    assert sha(a.prior.read_bytes())==PRIOR
    with ZipFile(a.prior) as z:
        n,old,plan,m=prove_prior(a,z)
        expected=[[i,sha(z.read(f"evidence/worker-1/whole-1-1-{i:05d}.json"))] for i in range(5280,5312)]
        seed=n["read"](a.spools/"resume_seed.json")
        assert seed==dict(stage="resume",skipped=expected,old_plan_sha256=PLAN,prior_archive_sha256=PRIOR)
    assert n["read"](a.spools/"run_start.json")==dict(prior_sha256=PRIOR,prior_certificate_sha256=CERT,
                  resume_plan_sha256=PLAN,hard_budget_s=900,forecast_limit_s=840,serial_workers=1)
    row=plan["whole_windows"][0]
    assert row["key"]==[1,1] and row["clips"]==16001
    assert row["cover"]==old["cover"] and row["cover"]["blocks"]==[31] and m[31].bit_length()==3635
    F=n["F"]
    step=row["native"][1]
    assert n["bounds"](row,5311)[-1][1]+F*step==n["bounds"](row,5312)[-1][0]
    r=stage_fold(a,n,row,plan,m,"resume","resumed",(5312,6720))
    optional=None
    stages=[r]
    dp=a.spools/"optional_decision.json"
    pp=a.spools/"optional_plan.json"
    decision=n["read"](dp) if dp.is_file() else None
    if decision is not None:
        w,t=r[6],r[7]
        assert r[4]==1408 and w and w["return_code"]==0 and t
        spent=decision["elapsed_us"]
        assert spent>=ceil(w["elapsed_s"]*1e6) and spent<900_000_000
        slow=t["max_batch_us"]
        assert slow>0
        batches=min(60,max(0,(840_000_000-spent-60_000_000)//slow))
        assert decision==dict(elapsed_us=spent,remaining_before_840_us=max(0,840_000_000-spent),
                              fresh_setup_reserve_us=60_000_000,max_batch_us=slow,admitted_batches=batches)
        assert pp.is_file()==(batches>=4)
    else:
        assert not pp.is_file()
    if pp.is_file():
        sp=n["read"](pp)
        lo,hi=6720,6720+8*decision["admitted_batches"]
        expected=dict(plan)
        expected.update(kind="one disjoint fourth-wave optional range",parent_plan_sha256=PLAN,prior_sha256=PRIOR,
                        admitted_range=[lo,hi],clip_ranges=[[lo,hi]],packed_reference_clips=[lo,hi-1],
                        decision_sha256=sha(n["canonical"](decision)))
        assert sp==expected
        assert n["bounds"](row,6719)[-1][1]+F*step==n["bounds"](row,lo)[-1][0]
        f=a.spools/"optional_seed.json"
        if f.is_file():
            assert n["read"](f)==dict(stage="optional",skipped=[],old_plan_sha256=PLAN,prior_archive_sha256=PRIOR)
        o=stage_fold(a,n,row,sp,m,"optional","optional",(lo,hi))
        if o[6]:
            assert o[6]["elapsed_s"]>r[6]["elapsed_s"]
        stages.append(o)
        optional=o[0]
    else:
        assert not list((a.spools/"optional").glob("whole-*.json"))
    if a.omit is not None:
        assert 5312<=a.omit<6720
        assert (a.spools/"resumed"/f"whole-1-1-{a.omit:05d}.json").is_file()
    included=list(range(5312))+[i for x in stages for i in x[1]]
    assert included==sorted(set(included)) and len(included)<16001
    missing=sorted(set(range(16001))-set(included))
    product=int(old["covered_product"],16)*prod(x[2] for x in stages)%m[31]
    per=defaultdict(lambda:1)
    counts=Counter()
    for tag,count,v in old["per_mask_products"]:
        per[tag]=int(v,16)
        counts[tag]=count
    for x in stages:
        for tag,count,_ in x[0]["per_mask_products"]:
            counts[tag]+=count
        for tag,v in x[3].items():
            per[tag]=per[tag]*v%m[31]
    assert product==prod(per.values())%m[31]
    terms=sum(counts.values())
    assert terms==928882898+sum(x[0]["terminal"] for x in stages)
    right=old["next_ranges"][1]
    right_total=right["terminal"]+r[0]["terminal"]
    right_product=int(right["covered_product"],16)*r[2]%m[31]
    right_clips=32+r[0]["verified_clips"]
    out=dict(key=[1,1],phase=10,prior_sha256=PRIOR,prior_certificate_sha256=CERT,resume_plan_sha256=PLAN,
             cover=row["cover"],whole_clips=16001,whole_status="open",whole_gcd=None,
             sealed_ranges=n["intervals"](included),whole_missing_ranges=n["intervals"](missing),
             verified_clips=len(included),verified_terminal=terms,covered_product=format(product,"x"),
             covered_product_gcd=format(gcd(product,m[31]),"x"),
             per_mask_products=[[t,counts[t],format(per[t],"x")] for t in sorted(per)],
             existing_right=dict(assigned_range=[5280,6720],verified_clips=right_clips,
                                 verified_terminal=right_total,covered_product=format(right_product,"x"),
                                 interval_gcd=format(gcd(right_product,m[31]),"x") if right_clips==1440 else None),
             resumed_range=r[0],resume_calibration=r[5],resume_wave=r[6],resume_metrics=r[7],
             optional_decision=decision,optional_range=optional,
             optional_calibration=stages[1][5] if optional else None,
             optional_wave=stages[1][6] if optional else None,optional_metrics=stages[1][7] if optional else None,
             omitted_control_clip=a.omit,untouched_key=[1,17])
    print(n["canonical"](out).decode(),end="")

if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    for n in ("rank","sample","first","second","prior","spools"):
        p.add_argument("--"+n,required=True,type=Path)
    p.add_argument("--omit",type=int)
    audit(p.parse_args())
