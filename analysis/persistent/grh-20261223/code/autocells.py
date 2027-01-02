"""Here: bash code/autocells.sh 236 6
Compile once per run, emit the best sieve price for every fixed k and height.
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
levels=(14,18,24,28)
keys=range(144,433)
def collect(j,y,exe):
    assert 200<=j<=384 and 4<=y<=10
    cols=57-4*y
    best={}
    print('autocells J y grid threshold',j,y,8,54,Z,flush=True)
    for h in levels:
        args=[j,40,y,8,h,4,2]
        dat=run([sys.executable,'-I','-B','-S','code/linegrid.py',*map(str,args),'2'],stdout=PIPE,check=True).stdout
        v=run([exe],input=dat,stdout=PIPE,check=True).stdout
        rows=v.decode('ascii').splitlines()
        print('level',h,'sha256',sha256(dat).hexdigest(),sha256(v).hexdigest(),flush=True)
        assert list(map(int,rows[0].split()[8:]))==args+[cols]
        for k,s in zip(keys,rows[1:],strict=True):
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
def read(j,y):
    v=(root/f'autocells_{j}_{y}.txt').read_text().splitlines()
    assert list(map(int,v[0].split()[-5:]))==[j,y,8,54,Z]
    assert [int(s.split()[1]) for s in v[1:5]]==list(levels)
    out={}
    for s,k in zip(v[5:],keys,strict=True):
        a,b,*v=s.split()
        assert int(a)==k and len(v)==len(b)==57-4*y and set(b)<=set('0123')
        out[k]=list(map(int,v))
        assert min(out[k])>0
    return out
if __name__=='__main__':collect(int(sys.argv[1]),int(sys.argv[2]),sys.argv[3])
