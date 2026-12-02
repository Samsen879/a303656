#!/usr/bin/env python3
"""Cold cumulative verification of disjoint signed (1,17) receipt plans."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from contextlib import redirect_stdout
from fnmatch import fnmatchcase
from hashlib import sha256
from io import StringIO
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace
from zipfile import ZipFile

C = run_path(str(Path(__file__).with_name("continue17.py")))
P = C["P"]
canonical,decode,sha = (P[k] for k in ("canonical","decode","sha"))
KEY, WHOLE, BATCH, SAMPLE, HARD, TARGET = (C[k] for k in ("KEY","WHOLE","BATCH","SAMPLE","HARD","TARGET"))
PRIMARY = C["PRIMARY"]
AUDITOR_PIN = "9c80e2debfaa64c2d63d396d932ecc2d35b3b9849c144c178e1fa65b998b03eb"


def read(path):
    return decode(path.read_bytes())


class ZipView:
    def __init__(self,z,path):
        self.z,self.path = z,path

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
        prefix = self.path + "/"
        for name in self.z.namelist():
            if name.startswith(prefix):
                relative = name[len(prefix):]
                if "/" not in relative and fnmatchcase(relative,pattern):
                    yield ZipView(self.z,name)


def predecessor(a):
    assert sha(a.prior.read_bytes()) == C["PREDECESSOR"]
    with ZipFile(a.prior) as z:
        manifest = [line.split("  ",1) for line in z.read("SHA256SUMS").decode().splitlines()]
        names = [n for _,n in manifest]
        assert len(names)==len(set(names)) and sorted(z.namelist())==sorted([*names,"SHA256SUMS"])
        assert all(sha(z.read(n))==v for v,n in manifest)
        assert z.read("rank.json")==a.rank.read_bytes() and z.read("sampled_harness.zip")==a.sample.read_bytes()
        assert z.read("baseline_ledger.json")==a.ledger.read_bytes()
        raw = z.read("range_certificate.json")
        raw_plan = z.read("evidence/plan.json")
        old = C["prior_fields"](raw,raw_plan)
        source = z.read("audit_sign17.py")
        assert sha(source)==AUDITOR_PIN and sha(z.read("sign17.py"))==C["FIRST_RUNNER"]
        prev = {"__file__":str(Path(__file__).with_name("audit_sign17.py")),"__name__":"pinned_prefix_audit"}
        exec(compile(source,"<pinned audit_sign17.py>","exec"),prev)
        buf = StringIO()
        with redirect_stdout(buf):
            prev["audit"](SimpleNamespace(rank=a.rank,sample=a.sample,ledger=a.ledger,
                                         spools=ZipView(z,"evidence"),omit=None))
        assert buf.getvalue().encode()==raw
        signed_route = decode(z.read("evidence/signed_route.json"))
        stocks = decode(z.read("evidence/stocks.json"))
    return old, decode(raw_plan), signed_route, stocks, prev


def optional(root, name):
    path = root/name
    return read(path) if path.is_file() else None


def timing(stage, root, lo, hi, count, charge):
    cal,metrics,wave = (optional(root,n) for n in ("calibration.json","metrics.json","wave.json"))
    seeded = SAMPLE if stage == "main" else 0
    if cal:
        times = cal["batch_us"]
        assert cal["range"] == [lo+seeded,lo+seeded+SAMPLE] and len(times)==SAMPLE//BATCH and min(times)>0
        assert cal["fits_rss"] == P["fits_rss"](cal["rss_kib"]) and count >= seeded+SAMPLE
        spent = cal["elapsed_us"]
        assert charge < spent < HARD*10**6
        expect = C["project"](spent,max(times if seeded else times[1:]),hi-lo-seeded-SAMPLE,int(seeded+SAMPLE<hi-lo))
        assert cal["projected_us"] == expect and cal["under_forecast"] == (expect<TARGET*10**6)
    if count > seeded+SAMPLE:
        assert cal and cal["fits_rss"] and (stage=="main" or cal["under_forecast"])
    if metrics:
        assert (metrics["verified"],metrics["newly_scanned"],metrics["seeded"])==(count,count-seeded,seeded)
        assert charge < metrics["elapsed_us"] < HARD*10**6
        assert P["fits_rss"](metrics["rss_kib"])
        if cal:
            assert cal["elapsed_us"]<=metrics["elapsed_us"] and metrics["max_batch_us"]>=max(cal["batch_us"])
        assert len(metrics["phase_us"])==4 and all(t>=0 for t in metrics["phase_us"])
        assert (metrics["stop"]=="finished") == (count==hi-lo)
        if count<hi-lo:
            assert metrics["stop"] in ("deadline_or_rss","forecast_or_rss")
    if wave:
        assert charge < wave["elapsed_us"] <= HARD*10**6
        if metrics:
            assert metrics["elapsed_us"] <= wave["elapsed_us"]
    return cal,metrics,wave


def stage_fold(a, name, span, base, left, route, stock_data, prev, charge):
    root = a.spools/name
    lo,hi = span
    plan = C["stage_plan"](base,span,name,left)
    data = (root/"plan.json").read_bytes()
    assert canonical(plan) == data
    ph = sha(data)
    row = plan["whole_windows"][0]
    path = root/"clips"
    names = sorted(r.name for r in path.glob("whole-*.json"))
    count = len(names)
    assert count<=hi-lo and names==[f"whole-1-17-{i:05d}.json" for i in range(lo,lo+count)]
    if count:
        assert read(root/"signed_route.json")==route and read(root/"stocks.json")==stock_data
    cal,metrics,wave = timing(name,root,lo,hi,count,charge)
    block = prev["verify_stock"](stock_data,plan["stock_blocks"])[31]
    a0,b,n = row["native"]
    word = P["WORD"]
    gates = {p:set(rs) for p,rs in route["gate_data"] if p in (7,11,13,17,19)}
    tags = dict(route["tags"])
    starts = [i for i in range(word) if i%323 in tags and all((a0+b*i)%p in rs for p,rs in gates.items())]
    assert len(starts)==route["starts"]==2304 and sha(canonical(starts))==route["starts_sha256"]
    assert sum(1+(n-1-i)//word for i in starts)==route["prefix_visits"]
    pieces,term,product,packed,numbers,per = [],0,1,[],Counter(),defaultdict(lambda:1)
    receipt_hash = sha256()
    seam = left
    for i,name_i in zip(range(lo,lo+count),names,strict=True):
        raw = (path/name_i).read_bytes()
        box = decode(raw)
        q = box["receipt"]
        assert box["sha256"] == sha(canonical(q))
        seen,residue = prev["verify_receipt"](row,plan,ph,block,q,i)
        x,y = q["index"]
        lengths = [1+(y-j)//word for s in starts if (j:=x+(s-x)%word)<=y]
        assert sum(lengths)==q["visits"][0] and sum((t+255)//256 for t in lengths)==q["visits"][3]
        assert x==seam["index"][1]+1 and q["e"][0]==seam["e"][1]+base["route"]["exponent_stride"]
        seam = q
        if i == a.omit:
            continue
        pieces.append(i)
        term += seen
        product = product*residue%block
        if q["packed_reference"]:
            packed.append(i)
        for tag,t,atom in q["atoms"]:
            numbers[tag] += t
            per[tag] = per[tag]*int(atom,16)%block
        receipt_hash.update(bytes.fromhex(sha(raw)))
    assert product==prod(per.values())%block and term==sum(numbers.values())
    out = dict(assigned_range=span,plan_sha256=ph,verified_clips=len(pieces),verified_terminal=term,
               sealed_ranges=prev["intervals"](pieces),covered_product=format(product,"x"),
               covered_product_gcd=format(gcd(product,block),"x"),packed_reference_clips=packed,
               per_mask_products=[[tag,numbers[tag],format(per[tag],"x")] for tag in sorted(numbers)],
               receipts_sha256=receipt_hash.hexdigest(),last_included=P["named_bounds"](row,pieces[-1]) if pieces else None,
               calibration=cal,metrics=metrics,wave=wave)
    return out,pieces,count,product


def audit(a):
    old,base,route,stock,prev = predecessor(a)
    if a.predecessor_only:
        print(canonical(old).decode(),end="")
        return
    identity = read(a.spools/"run_identity.json")
    assert (identity["key"],identity["primary"],identity["predecessor"],identity["baseline_plan"],
            identity["baseline_certificate"],identity["hard_seconds"],identity["forecast_seconds"],identity["serial_workers"]) == (
        KEY,PRIMARY,C["PREDECESSOR"],C["PREDECESSOR_PLAN"],C["CERTIFICATE"],HARD,TARGET,1)
    bins = identity["executables_sha256"]
    assert set(bins)=={"legacy","packed","eight","six","six_scan"} and all(len(bytes.fromhex(h))==32 for h in bins.values())
    charge = identity["startup_charge_us"]
    startup = a.spools.parent/"evidence_startup"
    first = read(startup/"main"/"wave.json")
    assert first["return_code"]==1 and 0<first["elapsed_us"]<30*10**6
    probe_root = a.spools.parent/"evidence_probe"
    probe_id = read(probe_root/"run_identity.json")
    probe_wave = read(probe_root/"main"/"wave.json")
    probe_charge = probe_id["startup_charge_us"]
    assert probe_charge>=first["elapsed_us"]+10**6 and not list(startup.rglob("whole-*.json"))
    assert probe_wave["return_code"]==1 and probe_charge<probe_wave["elapsed_us"]<HARD*10**6
    assert charge>=probe_wave["elapsed_us"]+10**6
    probe_elapsed = probe_wave["elapsed_us"]-probe_charge
    assert (startup/"main"/"plan.json").read_bytes()==(a.spools/"main"/"plan.json").read_bytes()
    main = stage_fold(a,"main",PRIMARY,base,old["last_included"],route,stock,prev,charge)
    probe = probe_root/"main"
    live = a.spools/"main"
    assert all((probe/n).read_bytes()==(live/n).read_bytes() for n in ("plan.json","stocks.json","signed_route.json"))
    probe_names = sorted(p.name for p in (probe/"clips").glob("whole-*.json"))
    assert probe_names==[f"whole-1-17-{i:05d}.json" for i in range(960,960+SAMPLE)]
    seed = []
    for i,name in enumerate(probe_names,960):
        raw = (probe/"clips"/name).read_bytes()
        assert raw==(live/"clips"/name).read_bytes()
        seed.append([i,sha(raw)])
    assert seed == read(live/"seed_receipts.json")
    parts = [main]
    decision = optional(a.spools,"extra_decision.json")
    extra_path = a.spools/"extra"/"plan.json"
    if decision:
        m = main[0]
        assert main[2]==PRIMARY[1]-PRIMARY[0] and m["metrics"]["stop"]=="finished" and m["wave"]["return_code"]==0
        assert m["wave"]["elapsed_us"]<=decision["elapsed_us"]<HARD*10**6
        assert decision==C["budget_extra"](decision["elapsed_us"],max(m["metrics"]["max_batch_us"],probe_elapsed))
        assert extra_path.is_file()==(decision["admitted_batches"]*BATCH>=SAMPLE)
    else:
        assert not extra_path.is_file()
    if extra_path.is_file():
        lo=PRIMARY[1]
        span=[lo,lo+decision["admitted_batches"]*BATCH]
        left=P["named_bounds"](base["whole_windows"][0],lo-1)
        extra=stage_fold(a,"extra",span,base,left,route,stock,prev,charge)
        if extra[0]["calibration"]:
            assert extra[0]["calibration"]["elapsed_us"]>decision["elapsed_us"]
        parts.append(extra)
    assert len(list(a.spools.rglob("whole-*.json")))==sum(p[2] for p in parts)
    prefix = list(range(960))
    included = prefix + [i for p in parts for i in p[1]]
    assert included==sorted(set(included)) and (a.omit is None or 960<=a.omit<960+sum(p[2] for p in parts))
    missing = sorted(set(range(WHOLE))-set(included))
    assert missing
    block = prev["verify_stock"](stock,base["stock_blocks"])[31]
    product = int(old["covered_product"],16)*prod(p[3] for p in parts)%block
    counts,factors = Counter(),defaultdict(lambda:1)
    for result in [old,*[p[0] for p in parts]]:
        for tag,count,value in result["per_mask_products"]:
            counts[tag]+=count
            factors[tag]=factors[tag]*int(value,16)%block
    terminal = sum(counts.values())
    assert terminal==old["verified_terminal"]+sum(p[0]["verified_terminal"] for p in parts)
    assert product==prod(factors.values())%block
    packed = old["packed_reference_clips"]+[i for p in parts for i in p[0]["packed_reference_clips"]]
    out = dict(key=KEY,phase=10,predecessor=C["PREDECESSOR"],predecessor_plan_sha256=C["PREDECESSOR_PLAN"],
               predecessor_certificate_sha256=C["CERTIFICATE"],sealed_ranges=prev["intervals"](included),
               verified_clips=len(included),verified_terminal=terminal,whole_clips=WHOLE,
               whole_status="open",whole_gcd=None,whole_excluded=False,whole_missing_ranges=prev["intervals"](missing),
               covered_product=format(product,"x"),covered_product_gcd=format(gcd(product,block),"x"),
               per_mask_products=[[tag,counts[tag],format(factors[tag],"x")] for tag in sorted(counts)],
               packed_reference_clips=packed,last_included=P["named_bounds"](base["whole_windows"][0],included[-1]),
               route=base["route"],main=main[0],extra_decision=decision,
               extra=parts[1][0] if len(parts)==2 else None,omitted_control_clip=a.omit,
               startup_charge_us=charge,probe_elapsed_us=probe_elapsed,retained_seed_clips=SAMPLE,j10_ledger=old["j10_ledger"])
    print(canonical(out).decode(),end="")


if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    for n in ("rank","sample","ledger","prior","spools"):
        p.add_argument("--"+n,required=True,type=Path)
    p.add_argument("--omit",type=int)
    p.add_argument("--predecessor-only",action="store_true")
    audit(p.parse_args())
