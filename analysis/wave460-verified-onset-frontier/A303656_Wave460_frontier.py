#!/usr/bin/env python3
"""Bounded A303656 frontier comparison. Run from the scratch directory."""
from fractions import Fraction as F
from hashlib import sha256
from math import floor
from pathlib import Path
import json
import re
import runpy
import sys

paths = [arg for arg in sys.argv[1:] if arg!="--profile"]
assert len(paths)<=1
root = Path(paths[0]).resolve() if paths else Path.cwd()
waves = root/"a303656-codex-audit/updates"
HEAD = 224201585006408
JOINT_HEAD = 224201493278458


def pinned(path, digest):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest()==digest, path
    return raw.decode()


def frontier():
    data = json.loads(pinned(waves/"wave-362/index/best-onsets.json",
                        "e3d3778998d5b967a48fe9ce59d175daab8a75ac64536904e0c76a8859318145"))
    assert data["probability_scale"]==10**18 and data["denominator"]=="floor(2X)-floor(X)"
    rows = []
    for L,r in data["targeted"].items():
        exponent = F(L)*data["exponent_unit"]
        assert exponent.denominator==1
        rows.append((int(exponent),r["safe"],r["physical"],f'#{r["pr"]}'))

    family = pinned(waves/"wave-292/receipts/windows.txt",
                    "aa5d935c2138b19eff5ca8bb3cad8072ed8fb7ca5784770481d85d95497494bd")
    for j,line in enumerate(family.splitlines(),57):
        s,_,_,_,_,payment,cap = line.split()
        assert int(s)==j and HEAD+int(payment)+2==int(cap)
        rows.append((2**j,int(cap),int(cap),"W292"))

    # Separate later comparators omitted by the early targeted table.
    rows.extend([
        (2**62,224202763260644,224202660650116,"#2418"),
        (2**62,224202762352401,224202659541226,"#2447"),
        (3550*2**50,224202765088092,224202653929351,"#2454"),
        (3650*2**50,224202744834915,224202635363780,"#2454"),
        (4089*2**50,224202763462976,224202660556058,"#2451"),
        (2**63,224202339849087,224202269209584,"#2451"),
        (2**63,224202340482210,224202269980891,"#2418"),
        (2**64,224202090733512,224202051958329,"#2410"),
        (2**65,224202242748242,224202242748242,"#2384"),
        (2**66,224202340129559,224202340129559,"#2342"),
        (2**66,224202280465631,224202280465631,"#2368"),
        (2**66,224202270627260,224202270627260,"#2372"),
        (2**67,224202282876501,224202282876501,"#2342"),
        (2**68,224202340770387,224202340770387,"#2219"),
        (2**69,224202035273588,224202035273588,"#2219"),
        (2**170,224202354464165,224202354464165,"#2064"),
    ])
    for column in (1,2):
        seen = 10**18
        winners = []
        for row in sorted(rows,key=lambda r:(r[0],r[column],r[3])):
            if row[column]<seen:
                seen = row[column]
                winners.append(row)
        assert winners[0][0]==79_000_000 and winners[-1][0]==2**77
        assert not set(r[3] for r in winners)&{"#2514","#2447","#2219","#2342","#2368","#2372"}
        yield winners


def mod8_comparator():
    d = waves/"wave-339"
    source = d/"independent.py"
    pinned(source,"8c0e85e8a7b6b6500085acc2a5e5761117489efaeb6b1a3a81b99bec33be113d")
    runpy.run_path(str(source))["mod8_control"]()
    receipt = pinned(d/"receipts/2704.txt",
                     "c2abf988ce109713834c83a26b21da85aeb5dba1b90e5b16ada0f0060e3bb89e")
    values = re.findall(r"caps_[^ ]+ 61 [0-9]+ ([0-9]+) \[[^]]+\] ([0-9]+)",receipt)
    assert len(values)==2
    for pair,cap,old in zip(values,(534178578502167097,534068352042085318),
                                   (561775279270377071,561665052810295292)):
        payment,n = map(int,pair)
        assert n==cap==HEAD+payment+2
        assert old-n==27596700768209974
        print("#2704 cap and same-onset decrease",n,old-n)


def class8_comparator(profile=False):
    d = root/"wave387-input"
    if profile:
        file = d/"independent.py"
        source = pinned(file,"55b69b84abb88637dff31b4799893fcf1174ac42516e78045ecaa1f108ddbf68")
        part,separator,_ = source.partition("# Recompute the new direct harmonic")
        assert separator
        exec(compile(part,str(file),"exec"),{"__file__":str(file.resolve())})
    text = pinned(d/"a303656-positive-double-fibre/ROOT_REPLAY.txt",
                   "5d6148638b19ec5dcd53775f0e28b2c4aa2470eedc152efd5cd43c745ccaafa1")

    def interval(prefix):
        line = next(x for x in text.splitlines() if x.startswith(prefix))
        return tuple(map(F,re.search(r"\[([^,]+), ([^\]]+)\]",line).groups()))

    a,b = interval("One-direction joint"),interval("Two-direction positive")
    x,y = interval("One-direction room"),interval("Two-direction room")
    inferred = (x[0]+a[0]-b[1],x[1]+a[1]-b[0])
    assert inferred[0]<=y[0]<=y[1]<=inferred[1]
    assert x[1]<0<inferred[0]
    compare = text.split("B=4096: direct support ",1)[1].split("pinned comparison [",1)[1]
    assert F(compare.split(",",1)[0])>0
    assert interval("B=4096: direct support")[0]>F("0.8689629375")
    for prefix in ("B=6144: direct support","B=8192 inherited"):
        assert interval(prefix)[0]>F("0.8715493516")
    for B in (4096,6144,8191,8192,16383,16384,182299):
        for step in (-F(1,4),F(0),F(3,4)):
            X=2**B+step
            L,U=floor(X),floor(2*X)
            assert (L-8)//60+1>0 and (U-8)//60-(L-8)//60>0
            assert (L.bit_length()-1,U.bit_length()-1)==((B-1,B) if step<0 else (B,B+1))
    print("#2981 strict two-way room enclosure at scale 10^18",*(v*10**18 for v in inferred))


if __name__=="__main__":
    for mode,column,winners in zip(("safe","physical"),(1,2),frontier()):
        print(mode,"exponent cap_numerator source")
        for r in winners:
            print(r[0],r[column],r[3])
    mod8_comparator()
    class8_comparator("--profile" in sys.argv)
    assert HEAD-JOINT_HEAD==91727950
    assert 224201592732759-91727950==224201501004809
    assert 224201592732759-JOINT_HEAD-3==99454298
