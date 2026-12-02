#!/usr/bin/env python3
"""Reconstruct a canonical whole fold without executing any native kernel."""
from argparse import ArgumentParser
from hashlib import sha256
from os import link
from pathlib import Path
from types import SimpleNamespace
import runpy

DRIVER="c4b4a4d11b7a31dcb13ac1b17caa65e47a5d7118074c43c883dc8665749ede6f"
PLAN="8bf740a8e97db4d6e92c2d19798eee9bc62ebeabbd8a3cd076b4765cc2209cfb"
RANGES=((0,1232),(1232,2469))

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
    assert sha256(raw).hexdigest()==PLAN
    plan=d["read_raw"](raw)
    row,=plan["whole_windows"]
    assert row["key"]==[17,17] and plan["clip_ranges"]==list(map(list,RANGES))
    a.out.mkdir()
    (a.out/"spool").mkdir()
    link(a.evidence/"plan.json",a.out/"plan.json")
    all_names=set()
    omitted=None
    if a.omit is not None:
        assert 0<=a.omit<row["clips"]
        omitted=d["tag_name"]("whole",row["key"],a.omit)
    for lane,(lo,hi) in enumerate(RANGES):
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
