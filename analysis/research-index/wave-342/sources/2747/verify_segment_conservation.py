#!/usr/bin/env python3
"""Replay exact numeric conservation from a completed j=13 segment ledger."""
from hashlib import sha256
from json import dumps, loads
from math import gcd
from pathlib import Path
import sys

EL=6052340913597920775225260228174851431103096879347420921089
EU=6182504721181719864649965336131991909024182184542026695705
F=44207255603145529268429377537
CHUNK=1<<35
COUNT=64

def canonical(row):
    return (dumps(row,sort_keys=True,separators=(",",":"))+"\n").encode()

def table_hash(values):
    return sha256(dumps([[format(x,"x"),n] for x,n in values],separators=(",",":")).encode()).hexdigest()

class Reader:
    def __init__(self,path):
        self.file=Path(path).open("rb")
        self.digest=sha256()
    def read(self):
        raw=self.file.readline()
        assert raw
        self.digest.update(raw)
        value=loads(raw)
        assert canonical(value)==raw
        return value
    def finish(self):
        assert self.file.read(1)==b""
        self.file.close()
        return self.digest.hexdigest()

def choices(atoms,mod):
    active=[(mask,p,c) for mask,(p,c) in enumerate(atoms) if c]
    def collect(mask,and_mode):
        p0,c0=1,0
        for tag,p,c in active:
            included=(tag&mask)==mask if and_mode else bool(tag&mask)
            if included:
                p0=p0*p%mod
                c0+=c
        return p0,c0
    return ([collect(mask,True) for mask in range(COUNT)],
            [collect(mask,False) for mask in range(COUNT)])

def product_component(x,y,mod):
    return (x[0]*y[0]%mod,x[1]+y[1]) if y[1] else x

receipt=loads(Path(sys.argv[1]).read_bytes())
r=Reader(sys.argv[2])
plan=r.read()
assert plan["kind"]=="plan" and plan["j"]==13 and plan["chunk_size"]==CHUNK
assert plan["omitted"]==receipt["omitted"]==[[1,1],[1,17]]
assert sha256(plan["inventory"].encode()).hexdigest()=="5758e8e5eae92c2151ca0f56843cf509b81c386e560de722359caa03b23f1f0f"
R=int(plan["inventory"],16)
windows=receipt["verified_windows"]
assert receipt["native_signs"]==len(windows)==len(plan["predeclared"])==72
assert [[w["key"],w["native"][2],w["segments"],w["early_visits"]] for w in windows]==plan["predeclared"]
assert all(w["key"][0]>1 for w in windows)
assert len({tuple(w["key"]) for w in windows})==72

totals={k:0 for k in ("after_17_19","early_visits","terminal","labels")}
section_count=0
max_terminal=0
for window in windows:
    s,ph=window["key"]
    E=F*s
    a,b,n=window["native"]
    L,U=window["physical"]
    assert b==32*3**27 and L==(EL+E-1)//E and U==EU//E
    assert a-b<L<=a<=a+b*(n-1)<=U<a+b*n
    assert ph in (1,17) and E*a%96==ph
    measured={k:0 for k in totals}
    m0,u0,p0=([(1,0)]*COUNT for _ in range(3))
    current=0
    whole_actual=[]
    for _ in range(window["segments"]):
        seg=r.read()
        assert seg["kind"]=="segment" and seg["key"]==window["key"]
        lo0,hi0=seg["index"]
        assert lo0==current and hi0==min(n-1,lo0+CHUNK-1)
        assert seg["u"]==[a+b*lo0,a+b*hi0]
        assert seg["e"]==[E*x for x in seg["u"]]
        assert EL<=seg["e"][0]<=seg["e"][1]<=EU
        current=hi0+1
        atoms=[(1,0)]*COUNT
        last=0
        for mask,c,h in seg["atom_products"]:
            v=int(h,16)
            assert last<mask<COUNT and c>0 and 0<=v<R
            last=mask
            atoms[mask]=(v,c)
        meet,union=choices(atoms,R)
        assert table_hash(meet)==seg["meet_sha256"]
        assert table_hash(union)==seg["union_sha256"]
        assert meet[0]==union[-1] and union[0]==(1,0)
        assert seg["terminal"]==union[-1][1]
        assert seg["labels"]==sum(t.bit_count()*c for t,(_,c) in enumerate(atoms))
        assert seg["gcd"]==format(gcd(union[-1][0],R),"x")
        assert sum(atoms[t][1] for t in range(COUNT))==seg["terminal"]
        assert 0<=seg["terminal"]<=seg["early_visits"]<=seg["after_17_19"]<=hi0-lo0+1
        for t in range(COUNT):
            p0[t]=product_component(p0[t],atoms[t],R)
            m0[t]=product_component(m0[t],meet[t],R)
            u0[t]=product_component(u0[t],union[t],R)
        for k in measured:measured[k]+=seg[k]
        whole_actual.extend(seg["actual"])
        max_terminal=max(max_terminal,seg["terminal"])
        section_count+=1
    assert current==n and r.read()==dict(kind="window",**window)
    assert measured=={k:window[k] for k in measured}
    assert choices(p0,R)==(m0,u0)
    assert table_hash(p0)==window["atom_sha256"]
    assert table_hash(m0)==window["meet_sha256"] and table_hash(u0)==window["union_sha256"]
    assert window["masks"]==[[t,c] for t,(_,c) in enumerate(p0) if c]
    assert window["inventory_intersections"]==whole_actual
    assert window["gcd"]==format(gcd(u0[-1][0],R),"x")
    for k in totals:totals[k]+=measured[k]
assert r.finish()==receipt["segment_ledger_sha256"]
assert section_count==receipt["segments"] and max_terminal==receipt["largest_segment_terminal"]
assert totals==receipt["summary"] and totals["early_visits"]<=plan["early_cap"]==45_000_000_000
print("D13_J13_CONSERVATION",len(windows),section_count,totals,max_terminal,flush=True)
