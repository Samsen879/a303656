#!/usr/bin/env python3
"""Exact W292 joint-head rows s=74 and s=73, with guard-only lower boundary."""
from argparse import ArgumentParser
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from math import ceil, floor, isqrt
from runpy import run_path

parser = ArgumentParser(description=__doc__)
parser.add_argument("root", nargs="?", type=Path, default=Path.cwd())
parser.add_argument("--scores", type=Path, help="Optional pinned #2060 base slice JSON")
ROOT = parser.parse_args().root.resolve()
WAVES = ROOT/"a303656-codex-audit/updates"
EARLIER = ROOT/"A303656_Wave462_joint_head_earlier.py"
JOINT = ROOT/"A303656_Wave461_joint_head.py"
REC = WAVES/"wave-292/receipts/windows.txt"
HEAD, OLD = 224201493278458, 224201585006408
EXACT = {
    74: (4722366482869645213696,68719476736,20615790724,31,17,
         29145684,17878026,224201602884436,224201511156486),
    73: (2361183241434822606848,48591589225,14577423169,30,17,
         49970590,25462056,224201610468466,224201518740516),
}


def pinned(path,digest):
    data=path.read_bytes()
    assert sha256(data).hexdigest()==digest,path
    return data.decode()


def power_depth(Z,p):
    q,v=1,0
    while p*q<=Z:
        q*=p
        v+=1
    return v


def receipts():
    raw=pinned(REC,"aa5d935c2138b19eff5ca8bb3cad8072ed8fb7ca5784770481d85d95497494bd")
    result={}
    for line in raw.splitlines():
        s,Z,H3,H5,BQ,pay,n=map(F,line.split())
        assert all(z.denominator==1 for z in (s,Z,H3,H5,BQ*10**24,pay,n))
        s,Z,H3,H5,bt,pay,n=map(int,(s,Z,H3,H5,BQ*10**24,pay,n))
        assert n==OLD+pay+2
        result[s]=(Z,H3,H5,power_depth(Z,5),power_depth(Z,17),bt,pay,n,HEAD+pay+2)
    assert set(result)==set(range(57,78))
    return result


def main():
    rows=receipts()
    assert {s:rows[s] for s in EXACT}==EXACT
    source=pinned(EARLIER,"335e43bd96ae1a85ce74fe7aff189313437df343c5e3ca525ee398bb840c2695")
    pinned(JOINT,"63b805e31b18014465d7efd0281799b9f8b471ca603cb18689d3ab60c3042ab3")
    old='source=source.replace(old,"for s in (76,75):")'
    assert source.count(old)==1
    ns={"__name__":"audit","__file__":str(EARLIER)}
    exec(compile(source.replace(old,'source=source.replace(old,"for s in (74,73):")'),
                 str(EARLIER),"exec"),ns)
    ns["EXPECTED"]=rows
    previous=run_path(str(JOINT))
    assert (previous["OLD_HEAD"],previous["NEW_HEAD"])==(OLD,HEAD)
    previous["seed_control"]()
    previous["head_and_cone"]()
    for s in EXACT:
        ns["exact_guards"](s,previous)
    ns["phase_normalization"]()
    ns["scalar_rows"]()

    # Static eligibility only. Do not execute any further directed scalers.
    with redirect_stdout(StringIO()) as control:
        for s in range(57,73):
            ns["exact_guards"](s,previous)
    assert control.getvalue().count("direct guards ")==16
    print("guard-only checks below 73: every row s=57..72 passes")

    Z55=2**55
    Z54=2**54
    H54=isqrt(isqrt(Z54))**2
    log=ns["log_bounds"]
    assert log(Z55)[0]>38
    lz,uz=log(Z54)
    lh,uh=log(H54)
    assert uz<38 and uh<19 and Z54<2**55
    assert log(H54+1)[1]<19
    assert F(251,100)/log(H54+1)[1]>F(133,1000)
    print("first published-domain miss at s=56:",
          "Z",Z54,"scaled log Z",floor(10**15*lz),ceil(10**15*uz),
          "H3",H54,"scaled log H3",floor(10**15*lh),ceil(10**15*uh))
    # Arithmetic comparison with the former W292 s=77 cap only.
    budget=rows[77][7]-HEAD-3
    assert budget==99454298 and rows[70][6]<=budget<rows[69][6]
    print("prior W292 s=77 payment target and inherited payments at s=70,69:",
          budget,rows[70][6],rows[69][6])


if __name__=="__main__":
    main()
