"""Here: bash code/matchcells.sh 226 5 4
Build per-k, per-upper-limit bounds for the modified weight. 4 means uniform in parity.
"""
from pathlib import Path
from subprocess import run,PIPE
from hashlib import sha256
from fractions import Fraction as F
from math import ceil
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from chargeplan import Z,root
from autocells import levels
keys=range(144,385)
def trial(j,y,c,d,h,exe):
    args=[j,y,c,d,h,1]
    dat=run([sys.executable,'-I','-B','-S','code/slopegrid.py',*map(str,args)],stdout=PIPE,check=True).stdout
    v=run([exe],input=dat,stdout=PIPE,check=True).stdout
    rows=v.decode('ascii').splitlines()
    assert list(map(int,rows[0].split()[8:]))==[j,40,y,8,h,c,2,57-4*y]
    return rows[1:],sha256(dat).hexdigest(),sha256(v).hexdigest()
def collect(j,y,c,d,exe):
    assert 200<=j<=256 and 5<=y<=9 and c in (0,1,2,4)
    cols=57-4*y
    best={}
    print('matchcells J y parity slope grid threshold',j,y,c,d,8,48,Z,flush=True)
    for h in levels:
        rows,p,w=trial(j,y,c,d,h,exe)
        print('level',h,'sha256',p,w,flush=True)
        for k,s in zip(keys,rows,strict=True):
            w=s.split()
            assert int(w[0])==k and len(w)==1+cols
            for r,t in enumerate(w[1:]):
                z=ceil(Z*F(float.fromhex(t)))
                assert z>0
                old=best.get((k,r),(z,h))
                best[k,r]=min(old,(z,h))
    for k in keys:
        win=''.join(str(levels.index(best[k,r][1])) for r in range(cols))
        print(k,win,*(best[k,r][0] for r in range(cols)))
@cache
def read(j,y,c=4,d=5):
    v=(root/f'matchcells_{j}_{y}_{c}_{d}.txt').read_text().splitlines()
    assert list(map(int,v[0].split()[-7:]))==[j,y,c,d,8,48,Z]
    assert [int(s.split()[1]) for s in v[1:5]]==list(levels)
    out={}
    for s,k in zip(v[5:],keys,strict=True):
        a,b,*v=s.split()
        assert int(a)==k and len(v)==len(b)==57-4*y and set(b)<=set('0123')
        out[k]=list(map(int,v))
        assert min(out[k])>0
    return out
if __name__=='__main__':collect(*map(int,sys.argv[1:5]),sys.argv[5])
