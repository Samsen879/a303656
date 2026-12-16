#!/usr/bin/env python3
"""Here: python3 -I -B -S code/join21.py   (receipt join; full GMP replay in TOWER_DATA.md)"""
from pathlib import Path
from math import prod
from csv import DictReader
import subprocess,sys
assert __debug__
here=Path(__file__).resolve().parent
root=here/'receipts'
def components(key,name,s):
    T={}
    args=sorted(root.glob(key+'*.csv'))
    subprocess.run([sys.executable,'-I','-B','-S',str(here/(key+'_check.py')),*map(str,args)],check=True)
    for path in args:
        with path.open() as f:
            for row in DictReader(f):
                if int(row['k'])!=21:continue
                a=int(row[name])
                assert a not in T
                T[a]=int(row['C'])
                if 'e' in row:
                    assert int(row['e'])==1
    assert T.keys()==s and all(v>0 for v in T.values())
    return T
T=components('split','sign',{-1,0,1})
E=components('ninth','label',{-1,1,-47,47,-8,8,-2,2,5})
B=components('offdiag','label',{-3,3,-6,6})
X=components('cross','part',{0,1})
B[0]=prod(X.values())
Q=prod(T.values())*prod(E.values())*prod(B.values())
print('k=21','branches',len(T)+len(E)+len(B)-1+len(X),'B0',B[0],'Q',Q)
assert Q==1
