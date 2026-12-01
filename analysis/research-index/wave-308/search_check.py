"""Normalize the seven-anchor replay and check its finite scope and exact hits."""
from ast import literal_eval
import csv
from pathlib import Path
import re
import subprocess
import sys

root=Path(__file__).resolve().parent/"sources"/"2457"


def normalize(text):
    scopes=[]
    hits=[]
    ends={}
    split=[]
    for line in text.splitlines():
        if line.startswith("SPLIT "):
            split=list(map(int,line.split()[1:]))
        if line.startswith("HIT "):
            hits.append(literal_eval(line[4:]))
        if line.startswith("SCOPE "):
            m=re.fullmatch(r"SCOPE (\d+) (\([\d, ]+\)) (\d+) (\d+) (\[[\d, ]+\]) \S+",line)
            assert m,line
            ell,anchor,l,h,counts=m.groups()
            anchor=literal_eval(anchor)
            counts=literal_eval(counts)
            assert int(h)-int(l)<3876
            assert len(hits)==counts[2]
            assert all(t[0]==int(ell) and t[1]==anchor and int(l)<=t[4]<=int(h) for t in hits)
            pq=[t for t in hits if {956353,5301533}<=set(t[8])]
            successful=[t for t in pq if not t[9]]
            assert len(pq)==counts[3]
            scopes.append([int(ell),*anchor,int(l),int(h),*counts,len(successful)])
            hits.clear()
        if line.startswith("END "):
            _,ell,values=line.split(" ",2)
            ends[int(ell)]=literal_eval(values)
    with (root/"scope.tsv").open() as inp:
        expected=[list(map(int,row)) for row in list(csv.reader(inp,delimiter="\t"))[1:]]
    assert scopes==expected
    assert split==[3*2**21,2**22,6286832]
    assert [ends[e][0][7] for e in (0,22610)]==[3846546331,1006844955]
    assert all(len(rows)==1 and rows[0][8]==[956353,5301533] and not rows[0][9]
               for rows in ends.values())
    print("split sizes and distinct left keys:",*split)
    for row in scopes:
        print("\t".join(map(str,row)))
    for ell in (0,22610):
        print("first successful anchor",ell,ends[ell][0][1],ends[ell][0][7])


if __name__=="__main__":
    if len(sys.argv)>1:
        text=Path(sys.argv[1]).read_text()
    else:
        text=subprocess.check_output([sys.executable,"-IB",str(root/"search_joint.py")],text=True)
    normalize(text)
