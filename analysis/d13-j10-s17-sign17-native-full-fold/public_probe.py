#!/usr/bin/env python3
"""Regenerate four actual reference clips in an isolated public rebuild."""
from argparse import ArgumentParser
from hashlib import sha256
from json import dumps, loads
from os import link
from pathlib import Path

PLAN="8bf740a8e97db4d6e92c2d19798eee9bc62ebeabbd8a3cd076b4765cc2209cfb"
RANGES=((0,1232),(1232,2469))
PROBE={0,1231,1232,2468}
PUBLIC_2808="916231975af7853614f0bfbc3a1a146aa4aba486"

def dig(b):
    return sha256(b).hexdigest()

def receipts(root,lane,lo,hi):
    spool=root/f"worker-{lane}"
    out={}
    for j in range(lo,hi):
        path=spool/f"whole-17-17-{j:05d}.json"
        assert path.is_file()
        out[j]=path
    assert len(list(spool.glob("whole-*.json")))==len(out)
    return out

def check(a):
    p=a.evidence/"plan.json"
    q=a.target/"plan.json"
    assert dig(p.read_bytes())==PLAN and p.read_bytes()==q.read_bytes()
    regenerated=[]
    for lane,(lo,hi) in enumerate(RANGES):
        old=receipts(a.evidence,lane,lo,hi)
        dst=a.target/f"worker-{lane}"
        if a.action=="seed":
            dst.mkdir()
            link(a.evidence/f"worker-{lane}"/"stocks.json",dst/"stocks.json")
            for i,f in old.items():
                if i not in PROBE:
                    link(f,dst/f.name)
            continue
        result=receipts(a.target,lane,lo,hi)
        for i,f in old.items():
            b=result[i]
            assert f.read_bytes()==b.read_bytes()
            if i in PROBE:
                assert not f.samefile(b)
                regenerated.append([i,dig(b.read_bytes())])
        metric=loads((dst/"metrics-000.json").read_bytes())
        assert metric["new_clips"]==2 and metric["resumed_clips"]==hi-lo-2
    if a.action=="verify":
        assert [i for i,_ in regenerated]==sorted(PROBE)
        result=(a.target/"fold/result.json").read_bytes()
        assert result==(a.evidence/"fold/result.json").read_bytes()
        wave=loads((a.target/"wave-000.json").read_bytes())
        assert wave["return_codes"]==[0,0] and wave["elapsed_s"]<900
        info=dict(plan_sha256=PLAN,public_2808_head=PUBLIC_2808,refold_sha256=dig(result),
                  regenerated_receipts=regenerated,retained_receipts=2465,
                  public_binary_sha256={n:dig((a.bin/n).read_bytes())
                                      for n in ("legacy","packed","eight","six_scan","six")},
                  wave_wall_seconds=wave["elapsed_s"])
        print(dumps(info,sort_keys=True,separators=(",",":")))

if __name__=="__main__":
    assert __debug__
    p=ArgumentParser(description=__doc__)
    p.add_argument("action",choices=("seed","verify"))
    for n in ("evidence","target","bin"):
        p.add_argument("--"+n,required=True,type=Path)
    check(p.parse_args())
