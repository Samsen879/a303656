#!/usr/bin/env python3
"""Cold fold and omission control of the fresh original (1,17) plan."""
from argparse import ArgumentParser
from collections import Counter, defaultdict
from hashlib import sha256
from math import gcd, prod
from pathlib import Path
from runpy import run_path
from zipfile import ZipFile

R = run_path(str(Path(__file__).with_name("sign17.py")))
KEY, LAST, WHOLE, SAMPLE_CLIPS, BATCH = (R[k] for k in ("KEY","LAST","WHOLE","SAMPLE_CLIPS","BATCH"))
canonical, decode, sha = (R[k] for k in ("canonical","decode","sha"))


def read(path):
    return decode(path.read_bytes())


def intervals(indices):
    ans = []
    for i in sorted(indices):
        if ans and ans[-1][1] == i:
            ans[-1][1] += 1
        else:
            ans.append([i,i+1])
    return ans


def verify_stock(data, pins):
    stock = {}
    assert len(data) == len(pins) == 6
    for (i,s),(j,_,bits,digest) in zip(data,pins,strict=True):
        assert i == j and sha(s.encode()) == digest and i not in stock
        stock[i] = int(s,16)
        assert stock[i].bit_length() == bits and format(stock[i],"x") == s
    m = prod(stock.values())
    assert m.bit_length() == 35505 and all(gcd(v,m//v)==1 for v in stock.values())
    return stock


def verify_receipt(row, plan, ph, block, q, i):
    assert (q["key"],q["clip"],q["plan_sha256"],q["role"],q["cover"],q["modulus_bits"]) == (
        KEY,i,ph,"whole",[31],3635)
    assert (q["index"],q["u"],q["e"]) == R["bounds"](row,i)
    a,b = q["stream_hashes"]
    assert a == b and len(bytes.fromhex(a)) == 32
    assert len(bytes.fromhex(q["physical_u_tag_sha256"])) == 32
    count = q["terminal"]
    visits, work = q["visits"], q["eight_work"]
    assert len(visits) == len(work) == 4 and 0 < count <= visits[2] <= visits[1] <= visits[0] <= 1<<32
    assert work[1] == work[2] and work[3] == 0
    atoms = q["atoms"]
    assert q["atom_hashes"] == [sha(canonical(atoms))]*2 and q["terminal_bytes"] == 9*count
    ((tag,n,value),) = atoms
    residue = int(value,16)
    assert (tag,n) == (32,count) and 0 <= residue < block and format(residue,"x") == value
    assert (q["product"],q["gcd"]) == (value,format(gcd(residue,block),"x"))
    want = dict(stream_sha256=a,atom_sha256=q["atom_hashes"][0],prime_words=visits[3],terminal=count)
    assert q["packed_reference"] == (want if i in plan["packed_reference_clips"] else None)
    if i == 0:
        c = plan["opening_rank_control"]
        assert (a,want["atom_sha256"],visits[3],count,q["product"],q["gcd"]) == (
            c["stream_sha256"],c["atom_sha256"],c["packed_words"],c["terminal"],c["product"],c["gcd"])
        assert [*visits[:3],count] == c["visits"]
    return count, residue


def check_timing(root, count):
    calp, gatep, mp, wp = (root/x for x in ("calibration.json","admission.json","metrics.json","wave.json"))
    cal = read(calp) if calp.is_file() else None
    gate = read(gatep) if gatep.is_file() else None
    metrics = read(mp) if mp.is_file() else None
    wave = read(wp) if wp.is_file() else None
    if cal:
        batches = cal["batch_us"]
        assert cal["range"] == [0,SAMPLE_CLIPS] and len(batches)==SAMPLE_CLIPS//BATCH and min(batches)>0
        assert cal["fits_rss"] == R["fits_rss"](cal["rss_kib"]) and 0 < cal["elapsed_us"] < R["HARD"]*10**6
        expect = R["project"](cal["elapsed_us"],max(batches),LAST-SAMPLE_CLIPS,2)
        assert cal["projected_us"] == expect and cal["packed_reserve_us"] == 2*R["PACKED_US"]
    if gate:
        assert cal and cal["fits_rss"] and cal["elapsed_us"] <= gate["elapsed_us"] < R["HARD"]*10**6
        assert count >= SAMPLE_CLIPS
        expect = R["project"](gate["elapsed_us"],max(cal["batch_us"]),LAST-SAMPLE_CLIPS,1)
        assert gate["projected_us"] == expect and gate["packed_reserve_us"] == R["PACKED_US"]
        assert gate["admitted"] == (max(expect,cal["projected_us"]) < R["TARGET"]*10**6
                                    and R["fits_rss"](gate["rss_kib"]))
    if count > SAMPLE_CLIPS:
        assert gate and gate["admitted"]
    if metrics:
        assert metrics["verified"] == count and gate and gate["elapsed_us"] <= metrics["elapsed_us"] < R["HARD"]*10**6
        assert R["fits_rss"](metrics["rss_kib"]) and metrics["max_batch_us"] >= max(cal["batch_us"])
        assert len(metrics["phase_us"]) == 4 and all(x > 0 for x in metrics["phase_us"])
        stop = metrics["stop"]
        assert stop == ("finished" if count == LAST else "deadline_or_rss" if gate["admitted"] else "forecast_or_rss")
    if wave:
        assert 0 < wave["elapsed_us"] <= R["HARD"]*10**6
        if metrics:
            assert metrics["elapsed_us"] <= wave["elapsed_us"]
    return cal,gate,metrics,wave


def audit(a):
    assert sha(a.sample.read_bytes()) == R["SAMPLE"]
    with ZipFile(a.sample) as z:
        raw_sample_plan = z.read("evidence/plan.json")
    assert sha(Path(__file__).with_name("native_compare.py").read_bytes()) == R["COMPARE"]
    ledger = a.ledger.read_bytes()
    plan = R["build_plan"](a.rank.read_bytes(),raw_sample_plan,ledger)
    stored = (a.spools/"plan.json").read_bytes()
    assert canonical(plan) == stored
    ph = sha(stored)
    row = plan["whole_windows"][0]
    identity = read(a.spools/"run_identity.json")
    assert identity["key"] == KEY and identity["plan_sha256"] == ph
    exe = identity["executables_sha256"]
    assert set(exe)=={"legacy","packed","eight","six","six_scan"} and all(len(bytes.fromhex(x))==32 for x in exe.values())
    dirs = a.spools/"clips"
    names = sorted(x.name for x in dirs.glob("whole-*.json"))
    count = len(names)
    assert 0 <= count <= LAST and names == [f"whole-1-17-{i:05d}.json" for i in range(count)]
    assert a.omit is None or 0 <= a.omit < count
    cal,gate,metrics,wave = check_timing(a.spools,count)

    stock = verify_stock(read(a.spools/"stocks.json"),plan["stock_blocks"]) if (a.spools/"stocks.json").is_file() else {}
    block = stock.get(31)
    route = read(a.spools/"signed_route.json") if (a.spools/"signed_route.json").is_file() else None
    if count:
        assert block and route
    starts = []
    if route:
        assert (route["route"],route["native"],route["physical"],route["prefix_visits"]) == (
            plan["route"],row["native"],row["physical"],row["visits"][0])
        assert route["stock31_sha256"] == sha(format(block,"x").encode())
        assert route["tags"] and all(t==32 and 0<=x<323 for x,t in route["tags"])
        assert len({x for x,_ in route["tags"]}) == len(route["tags"])
        gate_primes = {}
        for p, residues in route["gate_data"]:
            assert p not in gate_primes and residues == sorted(set(residues)) and all(0<=r<p for r in residues)
            gate_primes[p] = residues
        assert set(row["order"]) | {7,11,13,17,19} <= gate_primes.keys()
        a0,b,n = row["native"]
        tags = dict(route["tags"])
        gates = {p:set(gate_primes[p]) for p in (7,11,13,17,19)}
        word = R["WORD"]
        starts = [x for x in range(word) if x % 323 in tags and all((a0+b*x)%p in xs for p,xs in gates.items())]
        assert len(starts) == route["starts"] == 2304 and sha(canonical(starts)) == route["starts_sha256"]
        assert sum(1+(n-1-x)//word for x in starts) == route["prefix_visits"]

    term = 0
    product = 1
    counts, per_mask = Counter(), defaultdict(lambda:1)
    checked = []
    included = []
    digest = sha256()
    prev = None
    for i,name in enumerate(names):
        raw=(dirs/name).read_bytes()
        box=decode(raw)
        q=box["receipt"]
        assert box["sha256"]==sha(canonical(q))
        seen, residue=verify_receipt(row,plan,ph,block,q,i)
        lo,hi = q["index"]
        clip_starts = [lo+(x-lo)%word for x in starts]
        progressions = [1+(hi-x)//word for x in clip_starts if x<=hi]
        assert sum(progressions) == q["visits"][0]
        assert sum((r+255)//256 for r in progressions) == q["visits"][3]
        if prev is not None:
            assert q["index"][0] == prev["index"][1]+1 and q["e"][0] == prev["e"][1]+plan["route"]["exponent_stride"]
        prev=q
        if i == a.omit:
            continue
        included.append(i)
        if q["packed_reference"]:
            checked.append(i)
        term += seen
        product = product * residue % block
        for tag,n,value in q["atoms"]:
            counts[tag] += n
            per_mask[tag] = per_mask[tag] * int(value,16) % block
        digest.update(bytes.fromhex(sha(raw)))
    assert product == (prod(per_mask.values()) % block if block else 1) and term == sum(counts.values())
    exclusion_ledger = decode(ledger)["after"]
    result = dict(key=KEY,phase=10,plan_sha256=ph,assigned_range=[0,LAST],
                  sealed_ranges=intervals(included),verified_clips=len(included),verified_terminal=term,
                  assigned_missing_ranges=intervals(set(range(LAST))-set(included)),
                  whole_clips=WHOLE,whole_status="open",whole_gcd=None,whole_excluded=False,
                  whole_missing_ranges=intervals(set(range(WHOLE))-set(included)),
                  covered_product=format(product,"x") if block else None,
                  covered_product_gcd=format(gcd(product,block),"x") if block else None,
                  per_mask_products=[[tag,counts[tag],format(per_mask[tag],"x")] for tag in sorted(counts)],
                  last_included=R["named_bounds"](row,included[-1]) if included else None,
                  original_endpoints=plan["endpoints"],route=plan["route"],
                  packed_reference_clips=checked,receipts_sha256=digest.hexdigest(),
                  calibration=cal,admission=gate,metrics=metrics,wave=wave,
                  omitted_control_clip=a.omit,j10_ledger=exclusion_ledger)
    print(canonical(result).decode(),end="")


if __name__ == "__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    for name in ("rank","sample","spools","ledger"):
        p.add_argument("--"+name,required=True,type=Path)
    p.add_argument("--omit",type=int)
    audit(p.parse_args())
