#!/usr/bin/env python3
"""Independent endpoint, count, mask and product fold from the paired ledger."""
from hashlib import sha256
from json import dumps, loads
from math import gcd
from pathlib import Path
import sys

F=44207255603145529268429377537
EL=6052340913597920775225260228174851431103096879347420921089
EU=6182504721181719864649965336131991909024182184542026695705

def canonical(row):
    return (dumps(row,sort_keys=True,separators=(",",":"))+"\n").encode()

class Ledger:
    def __init__(self,path):
        self.f=Path(path).open("rb")
        self.sha=sha256()
    def read(self):
        raw=self.f.readline()
        assert raw
        self.sha.update(raw)
        row=loads(raw)
        assert raw==canonical(row)
        return row
    def digest(self):
        assert not self.f.read(1)
        self.f.close()
        return self.sha.hexdigest()

def atom_table(atoms,mod):
    table={}
    last=0
    for t,n,h in atoms:
        p=int(h,16)
        assert last<t<64 and n>0 and 0<=p<mod
        table[t]=(n,p)
        last=t
    return table

def product(table,mod):
    p=1
    for n,z in table.values():p=p*z%mod
    return p

if not __debug__:
    raise SystemExit("Run without Python optimization so the exact checks remain enabled.")
if len(sys.argv)!=4:
    raise SystemExit("usage: verify_j12_full_fold.py PLAN_RECEIPT EXPECTED_J12 REPLAY_DIR")
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=="1b81ef564b7d27998ca32710f973cd8ef5787eb5c9dad9c844ab151dacef07e2"
fixed=loads(raw)
expected={tuple(row["key"]):row for row in fixed["whole_rows"]}

raw_expected=Path(sys.argv[2]).read_bytes()
compact=loads(raw_expected)
assert canonical(compact)==raw_expected
output=Path(sys.argv[3])
raw_receipt=(output/"full_receipt.json").read_bytes()
receipt=loads(raw_receipt)
assert raw_receipt==canonical(receipt)
assert sha256(raw_receipt).hexdigest()==compact["detailed_receipt_sha256"]
assert receipt.keys()==compact.keys()-{"detailed_receipt_sha256"}
assert all(value==compact[name] for name,value in receipt.items() if name!="windows")

blocks=Ledger(output/"dual_blocks.jsonl")
windows=Ledger(output/"complete_windows.jsonl")
plan=blocks.read()
assert windows.read()==plan and plan["kind"]=="plan" and plan["phase"]==12
assert plan["source_sha256"]=="a7241cb3197a906267fa103c24d2390440be5efdc890eef9f6c3090a993b0eef"
assert plan["controls"]==receipt["controls"]==[c["key"] for c in fixed["prefixes"]]
assert plan["original_nonunit"]==receipt["true_original_control"]==fixed["control"]
assert sha256(plan["R1"].encode()).hexdigest()=="5758e8e5eae92c2151ca0f56843cf509b81c386e560de722359caa03b23f1f0f"
R=int(plan["R1"],16)

tasks=plan["declared"]
assert len(tasks)==74 and {tuple(k) for k,_,_ in tasks}==set(expected)
assert [(v,k) for k,v,_ in tasks]==sorted((r["metadata_totals"][0],list(k)) for k,r in expected.items())
keys=[]
v_total=w_total=c_total=words=total_clips=closed=0
nonunit=0
for k,vplan,span in tasks:
    header=expected[tuple(k)]
    s,ph=k
    E=F*s
    L,U=header["physical"]
    a,b,n=header["native"]
    assert b==32*3**25 and 0<span<=2**39 and E*a%96==ph
    assert L==(EL+E-1)//E and U==EU//E
    assert a-b<L<=a<=a+b*(n-1)<=U<a+b*n
    folds={};actual=[]
    vv=ww=cc=0
    for j,lo in enumerate(range(0,n,span),1):
        hi=min(n-1,lo+span-1)
        u=[a+b*lo,a+b*hi];e=[E*x for x in u]
        assert EL<=e[0]<=e[1]<=EU
        row=blocks.read()
        assert (row["kind"],row["key"],row["block"],row["index"],row["u"],row["e"])==(
               "block",k,j,[lo,hi],u,e)
        v,w,c=row["visited"],row["wheel_visits"],row["terminal"]
        assert 0<=c<=w<=v<=2**32
        table=atom_table(row["atoms"],R)
        assert sha256(canonical(row["atoms"])).hexdigest()==row["wheel_atoms_sha256"]
        assert sum(n0 for n0,p in table.values())==c
        p=product(table,R)
        d=gcd(p,R)
        assert int(row["product"],16)==p and int(row["gcd"],16)==d
        assert bool(row["actual"])==(d!=1)
        actual+=row["actual"]
        nonunit+=d!=1
        for t,(m,z) in table.items():
            m0,z0=folds.get(t,(0,1));folds[t]=(m0+m,z0*z%R)
        vv+=v;ww+=w;cc+=c
        words+=row["packed_words"]
        total_clips+=1
    assert vv==vplan==header["metadata_totals"][0] and ww==header["metadata_totals"][2]
    p=product(folds,R)
    assert sum(n0 for n0,z in folds.values())==cc
    answer=dict(kind="window",key=k,native=[a,b,n],physical=[L,U],clips=j,
                visited=vv,wheel_visits=ww,terminal=cc,
                atoms=[[t,n0,format(z,"x")] for t,(n0,z) in sorted(folds.items())],
                product=format(p,"x"),gcd=format(gcd(p,R),"x"),actual=actual,
                closed=not any(len(h)==7 and h[-2] and h[-1] for h in actual))
    assert blocks.read()==windows.read()==answer
    keys.append(answer)
    v_total+=vv;w_total+=ww;c_total+=cc;closed+=answer["closed"]

assert blocks.digest()==receipt["block_ledger_sha256"]
assert windows.digest()==receipt["window_ledger_sha256"]
assert keys==receipt["windows"]
assert len(keys)==len(compact["windows"])==74
for saved,answer in zip(compact["windows"],keys,strict=True):
    assert set(saved)=={"key","clips","visited","wheel_visits","terminal","gcd","closed","record_sha256"}
    assert all(answer[k]==v for k,v in saved.items() if k!="record_sha256")
    assert saved["record_sha256"]==sha256(canonical(answer)).hexdigest()
    assert answer["gcd"]=="1" and answer["closed"]
assert (c_total,closed,words,total_clips)==(receipt["terminal"],receipt["closed_windows"],receipt["packed_words"],receipt["blocks"])
assert v_total==1949283157326 and w_total==4901575099
print("D13_J12_FOLD",len(keys),closed,total_clips,c_total,words,nonunit,flush=True)

