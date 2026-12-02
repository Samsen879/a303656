#!/usr/bin/env python3
"""Make deterministic disjoint projected jobs from the measured j=10 receipt."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps,loads
from pathlib import Path

BOOT_MS=30000
MAX_MS=700000


def canonical(x):
    return (dumps(x,sort_keys=True,separators=(",",":"))+"\n").encode()


def jobs(rows,limits):
    groups=[]
    current=[]
    spent=BOOT_MS
    for r in rows:
        slots=r["clips"]
        cost=limits["wide" if r["cover"]["modulus_bits"]>10000 else "small"]
        assert 0<cost<MAX_MS-BOOT_MS
        first=0
        while first<slots:
            take=min(slots-first,(MAX_MS-spent)//cost)
            if take:
                current.append([*r["key"],first,first+take])
                spent+=take*cost
                first+=take
            else:
                assert current
                groups.append(dict(projected_ms=spent,spans=current))
                current=[]
                spent=BOOT_MS
    if current:
        groups.append(dict(projected_ms=spent,spans=current))
    return groups


def validate(rows,groups,limits):
    expected={tuple(w["key"]):w for w in rows}
    end={key:0 for key in expected}
    for group in groups:
        budget=BOOT_MS
        for s,p,lo,hi in group["spans"]:
            key=(s,p)
            w=expected[key]
            assert end[key]==lo and lo<hi<=w["clips"]
            end[key]=hi
            budget+=(hi-lo)*limits["wide" if w["cover"]["modulus_bits"]>10000 else "small"]
        assert group["projected_ms"]==budget<=MAX_MS
    assert all(end[k]==r["clips"] for k,r in expected.items())


def main():
    a=ArgumentParser(description=__doc__)
    a.add_argument("--exact",required=True,type=Path)
    a.add_argument("--metrics",required=True,type=Path)
    a.add_argument("--out",required=True,type=Path)
    a=a.parse_args()
    raw,ms=a.exact.read_bytes(),a.metrics.read_bytes()
    e,m=loads(raw),loads(ms)
    assert e["phase"]==10 and e["native_count"]==74
    rows=[r for r in e["windows"] if r["terminal"]]
    assert len(rows)==69 and sum(r["clips"] for r in rows)==e["nonempty_clips"]
    schedules={}
    for k,rec in sorted(m["projected_scheduling"].items()):
        limits={s:v["planning_clip_ms"] for s,v in rec["strata"].items()}
        group=jobs(rows,limits)
        validate(rows,group,limits)
        schedules[k]=dict(per_clip_ms=limits,
                          total_projected_ms=sum(x["projected_ms"] for x in group),
                          max_projected_ms=max(x["projected_ms"] for x in group),
                          jobs=group)
    result=dict(phase=10,kind="sampled planning schedule",exact_sha256=sha256(raw).hexdigest(),
                metrics_sha256=sha256(ms).hexdigest(),fixed_startup_ms=BOOT_MS,
                per_job_budget_ms=MAX_MS,nonempty_clips=e["nonempty_clips"],modes=schedules)
    data=canonical(result)
    if a.out.exists():
        assert a.out.read_bytes()==data
    else:
        with a.out.open("xb") as f:f.write(data)
    print("J10_DISJOINT_PLAN",sha256(data).hexdigest(),
          {k:[len(v["jobs"]),v["max_projected_ms"],v["total_projected_ms"]]
           for k,v in schedules.items()},flush=True)


if __name__=="__main__":
    main()
