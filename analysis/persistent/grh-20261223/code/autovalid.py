"""Here: python3 -I -B -S code/autovalid.py
Check the truncated running product against four full guards, entirely in integers.
"""
import sys
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from math import ceil
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from schuraudit import decimal,Z
src=Path('.work')
def check():
    lines=(src/'autocells_236_6.txt').read_text().splitlines()
    values=[]
    for i,h in enumerate((14,18,24,28)):
        name=src/'auto'/f'linegrid_236_40_6_8_{h}_4_2'
        dat=sha256(name.with_suffix('.dat').read_bytes()).hexdigest()
        cells=name.with_suffix('.txt').read_bytes().splitlines(keepends=True)
        assert len(cells)==498
        out=sha256(b''.join(cells[:290])).hexdigest()
        assert lines[i+1]==f'level {h} sha256 {dat} {out}'
        v=[]
        for k,w in enumerate(cells[1:290],144):
            q=w.decode('ascii').split()
            assert int(q[0])==k and len(q)==34
            v.append([ceil(decimal(s)*Z) for s in q[1:]])
        values.append(v)
    hits=Counter()
    for k,line in zip(range(144,433),lines[5:],strict=True):
        u,z,*D=line.split()
        assert int(u)==k and len(D)==len(z)==33
        for r,x in enumerate(D):
            y,w=min((values[i][k-144][r],i) for i in range(4))
            assert y==int(x) and w==int(z[r])
            hits[w]+=1
    print('four full hashes and direct hex minima',sum(hits.values()),*[hits[i] for i in range(4)],'PASS')
if __name__=='__main__':check()
