#!/usr/bin/env python3
"""Audit all sixteen Wave 292 joint-head rows s=57..72."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from json import loads
from pathlib import Path
from runpy import run_path
import re

parser=ArgumentParser(description=__doc__)
parser.add_argument("root",nargs="?",type=Path,default=Path.cwd())
parser.add_argument("--scores",type=Path,help="Optional pinned #2060 base-slice JSON")
ROOT=parser.parse_args().root.resolve()
WAVES=ROOT/"a303656-codex-audit/updates"
BASE=ROOT/"A303656_Wave462_joint_head_earlier.py"
JOINT=ROOT/"A303656_Wave461_joint_head.py"
BAND=tuple(range(57,73))
HEAD,OLD=224201493278458,224201585006408


def pinned(path,digest):
    data=path.read_bytes()
    assert sha256(data).hexdigest()==digest,path
    return data.decode()


def depth(Z,p):
    d=0
    while p**(d+1)<=Z:
        d+=1
    return d


def load_rows():
    src=pinned(WAVES/"wave-292/receipts/windows.txt",
               "aa5d935c2138b19eff5ca8bb3cad8072ed8fb7ca5784770481d85d95497494bd")
    rows={}
    for line in src.splitlines():
        s,Z,H3,H5,tail,pay,num=map(F,line.split())
        fields=s,Z,H3,H5,tail*10**24,pay,num
        assert all(x.denominator==1 for x in fields)
        s,Z,H3,H5,tail,pay,num=map(int,fields)
        assert num==OLD+pay+2
        rows[s]=(Z,H3,H5,depth(Z,5),depth(Z,17),tail,pay,num,HEAD+pay+2)
    assert set(rows)==set(range(57,78))
    return rows


def replay():
    rows=load_rows()
    src=pinned(BASE,"335e43bd96ae1a85ce74fe7aff189313437df343c5e3ca525ee398bb840c2695")
    pinned(JOINT,"63b805e31b18014465d7efd0281799b9f8b471ca603cb18689d3ab60c3042ab3")
    old='source=source.replace(old,"for s in (76,75):")'
    assert src.count(old)==1
    ns={"__name__":"audit","__file__":str(BASE)}
    exec(compile(src.replace(old,'source=source.replace(old,"for s in range(57,73):")'),
                 str(BASE),"exec"),ns)
    ns["EXPECTED"]={s:rows[s] for s in BAND}
    previous=run_path(str(JOINT))
    assert (previous["OLD_HEAD"],previous["NEW_HEAD"])==(OLD,HEAD)
    previous["seed_control"]()
    previous["head_and_cone"]()
    for s in BAND:
        ns["exact_guards"](s,previous)
    ns["phase_normalization"]()

    # Both unmodified scaler implementations, on each of the sixteen
    # original numerical rows. The wrapper substitutes only BASE after
    # checking the prior ledger. The rounded payments and the old and
    # new strict numerators are asserted inside that audited wrapper.
    ns["scalar_rows"]()

    # No interpolation is used. These checks use only the verified
    # complete grid and pin the max, min and indexed comparator.
    payments=[rows[s][6] for s in BAND]
    numerators=[rows[s][8] for s in BAND]
    assert all(a>b for a,b in zip(payments,payments[1:]))
    assert max(numerators)==rows[57][8]==224250321214874
    assert min(numerators)==rows[72][8]==224201530551965
    assert {s:rows[s][8] for s in (65,66,70)}=={
        65:224202323931834,66:224202009937457,70:224201578231948,
    }
    # #2410 s=64 safe/physical caps bracket the first new improving
    # row at s=66 once the existing earlier-onset table is considered.
    for incumbent in (224202090733512,224202051958329):
        assert rows[65][8]>incumbent>rows[66][8]
    old77=rows[77][7]
    assert rows[70][8]<old77<rows[69][8]
    assert 224201493278458<224201501004809<rows[72][8]
    print("uniform block theorem: all sixteen rows verified;",
          "max cap numerator",max(numerators),
          "min cap numerator",min(numerators))
    compare_index(rows)


def compare_index(rows):
    snapshot=loads(pinned(WAVES/"wave-362/index/best-onsets.json",
                     "e3d3778998d5b967a48fe9ce59d175daab8a75ac64536904e0c76a8859318145"))
    assert snapshot["probability_scale"]==10**18
    assert snapshot["denominator"]=="floor(2X)-floor(X)"
    indexed=[]
    for level,item in snapshot["targeted"].items():
        exp=F(level)*snapshot["exponent_unit"]
        assert exp.denominator==1
        indexed.append((int(exp),item["safe"],item["physical"],f'#{item["pr"]}'))
    indexed += [(2**s,v[7],v[7],"W292") for s,v in rows.items()]
    indexed += [
        (2**62,224202762352401,224202659541226,"#2447"),
        (2**63,224202339849087,224202269209584,"#2451"),
        (2**64,224202090733512,224202051958329,"#2410"),
        (2**65,224202242748242,224202242748242,"#2384"),
        (2**66,224202270627260,224202270627260,"#2372"),
        (2**75,224201506259076,224201506259076,"#3291"),
        (2**76,224201503079521,224201503079521,"#3291"),
        (2**77,224201501004809,224201501004809,"#3286"),
    ]
    for j in (1,2):
        before={s:min((r for r in indexed if r[0]<=2**s),
                      key=lambda r:r[j]) for s in BAND}
        assert [s for s in BAND if rows[s][8]<before[s][j]]==list(range(66,73))
        assert before[66][3]=="#2410"
        assert before[66][j]-rows[66][8]==(80796055 if j==1 else 42020872)
    assert rows[66][8]<224202050000000<224202051958329
    print("first new nondominated indexed onset s=66",rows[66][8],
          "same-onset available comparison gains",80796055,42020872)


if __name__=="__main__":
    replay()
