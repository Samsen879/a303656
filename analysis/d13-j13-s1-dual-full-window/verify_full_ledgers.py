#!/usr/bin/env python3
"""Streaming exact fold of two independently generated full signed receipts."""
from hashlib import sha256
from json import dumps, loads
from pathlib import Path
from math import gcd
import sys

F=44207255603145529268429377537
EL=6052340913597920775225260228174851431103096879347420921089
EU=6182504721181719864649965336131991909024182184542026695705
STEP=323323
WIDTH=1<<34

def canonical(row):
    return (dumps(row,sort_keys=True,separators=(",",":"))+"\n").encode()

class ReadLedger:
    def __init__(self,path):
        self.handle=Path(path).open("rb")
        self.hash=sha256()
    def read(self):
        raw=self.handle.readline()
        assert raw
        self.hash.update(raw)
        value=loads(raw)
        assert canonical(value)==raw
        return value
    def close(self):
        assert not self.handle.read(1)
        self.handle.close()
        return self.hash.hexdigest()

root=loads(Path(sys.argv[1]).read_bytes())
assert root["s"]==1 and root["j"]==13 and root["width"]==WIDTH
a,b=ReadLedger(sys.argv[2]),ReadLedger(sys.argv[3])
plans=a.read()
p1=b.read()
assert plans["path"]=="packed" and p1==dict(plans,path="wheel")
assert plans["kind"]=="plan" and plans["j"]==13 and plans["s"]==1 and plans["width"]==WIDTH
assert plans["source_sha256"]=="81cf78984cedfea870c825739ecc835ad3cb4627dc54ab842d73f7a30489bdd1"
assert sha256(plans["R1"].encode()).hexdigest()=="5758e8e5eae92c2151ca0f56843cf509b81c386e560de722359caa03b23f1f0f"
assert plans["controls"]==root["benchmark_controls"] and len(plans["controls"])==2
assert [p["phase"] for p in plans["windows"]]==[1,17]
R=int(plans["R1"],16)
joined=sha256(canonical(dict(plans,path="paired")))
assert len(root["windows"])==2
for w,z in zip(plans["windows"],root["windows"]):
    ph=w["phase"]
    first,stride,n=w["native"]
    L,U=w["physical"]
    assert stride==32*3**27 and n==12066264297880 and w["full_clips"]==703
    assert L==(EL+F-1)//F and U==EU//F
    assert first-stride<L<=first<=first+stride*(n-1)<=U<first+stride*n
    assert F*first%96==ph
    starts=w["full_starts"]
    assert len(starts)==len({x%STEP for x in starts})==2304
    assert all(0<=x<n for x in starts)
    assert sum(1+(n-1-x)//STEP for x in starts)==w["full_visits"]==85984210657
    c0=v0=words0=wheel0=0
    left=right=1
    k=0
    wheel_spec=None
    for k,lo in enumerate(range(0,n,WIDTH),1):
        hi=min(n-1,lo+WIDTH-1)
        u=[first+stride*x for x in (lo,hi)]
        e=[F*x for x in u]
        assert EL<=e[0]<=e[1]<=EU
        row_a=a.read()
        row_b=b.read()
        words=row_a.pop("words")
        wheel_n=row_b.pop("wheel_visits")
        spec=row_b.pop("wheel")
        if wheel_spec is None:
            wheel_spec=spec
        assert wheel_spec==spec and spec[0]>spec[1]>0
        assert row_a==row_b
        assert (row_a["kind"],row_a["key"],row_a["block"],row_a["index"],row_a["u"],row_a["e"])==(
                "block",[1,ph],k,[lo,hi],u,e)
        expected=n_words=0
        for x in starts:
            first0=max(x,lo+(x-lo)%STEP)
            if first0<=hi:
                count=1+(hi-first0)//STEP
                expected+=count
                n_words+=(count+255)//256
        assert expected==row_a["visited"] and words==n_words
        assert 0<=row_a["count"]<=wheel_n<=expected
        va,vb=int(row_a["product"],16),int(row_b["product"],16)
        assert 0<=va<R and 0<=vb<R and gcd(va,R)==gcd(vb,R)==1
        joined.update(canonical(dict(row_a,gcd="1",actual=[])))
        left=left*va%R
        right=right*vb%R
        c0+=row_a["count"]
        v0+=expected
        words0+=words
        wheel0+=wheel_n
    assert k==703 and v0==85984210657 and words0==336589056
    assert left==right and gcd(left,R)==1
    expected=dict(kind="window",key=[1,ph],native=[first,stride,n],physical=[L,U],
                  blocks=k,visited=v0,count=c0,product=format(left,"x"),gcd="1",actual=[])
    assert a.read()==dict(expected,words=words0)
    assert b.read()==dict(expected,wheel_visits=wheel0)
    assert z==expected
    joined.update(canonical(expected))
    print("D13_S1_FOLD",ph,k,v0,c0,wheel0,words0,flush=True)
assert a.close()==root["ledger_sha256"]["packed_exact.jsonl"]
assert b.close()==root["ledger_sha256"]["wheel_exact.jsonl"]
assert joined.hexdigest()==root["ledger_sha256"]["paired_checkpoints.jsonl"]
assert not root["actual_full_square_hits"]
print("D13_S1_FOLD_COMPLETE",joined.hexdigest(),flush=True)
