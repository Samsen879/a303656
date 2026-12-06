#!/usr/bin/env python3
"""Fold the first-block spools while preserving the open whole window."""
from argparse import ArgumentParser
from hashlib import sha256
from os import link
from pathlib import Path
from types import SimpleNamespace
import runpy

DRIVER="c4b4a4d11b7a31dcb13ac1b17caa65e47a5d7118074c43c883dc8665749ede6f"

def main():
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument("--base",type=Path,required=True)
    p.add_argument("--evidence",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--omit",type=int)
    a=p.parse_args()
    assert sha256(a.base.read_bytes()).hexdigest()==DRIVER
    d=runpy.run_path(str(a.base))
    raw=(a.evidence/"plan.json").read_bytes()
    plan=d["read_raw"](raw)
    row,=plan["whole_windows"]
    assert row["key"]==[1,1] and row["clips"]==16001
    assert sha256((a.evidence/"preflight.json").read_bytes()).hexdigest()==plan["preflight_sha256"]
    left,right=plan["clip_ranges"]
    assert left[0]==0 and left[1]==right[0] and right[1]==2*left[1] and 32<=left[1]<=480
    a.out.mkdir()
    (a.out/"spool").mkdir()
    link(a.evidence/"plan.json",a.out/"plan.json")
    all_names=set()
    omitted=None
    if a.omit is not None:
        assert 0<=a.omit<row["clips"]
        omitted=d["tag_name"]("whole",row["key"],a.omit)
    for lane,(lo,hi) in enumerate(plan["clip_ranges"]):
        src=a.evidence/f"worker-{lane}"
        names={n.name for n in src.glob("whole-*.json")}
        assert not names&all_names
        all_names|=names
        assert names<={d["tag_name"]("whole",row["key"],i) for i in range(lo,hi)}
        stock=src/"stocks.json"
        if stock.is_file():
            d["immutable"](a.out/"stocks.json",stock.read_bytes())
        for n in sorted(names):
            if n!=omitted:
                link(src/n,a.out/"spool"/n)
    assert omitted is None or omitted in all_names
    d["fold"](SimpleNamespace(out=a.out),plan)

if __name__=="__main__":
    main()
