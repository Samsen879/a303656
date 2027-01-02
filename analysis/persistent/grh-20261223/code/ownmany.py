"""Here: bash code/ownmany.sh 6 0
Six consecutive quarter-bits at each of four thresholds, using one length cap.
"""
import sys
from pathlib import Path
from fractions import Fraction as F
from contextlib import redirect_stdout
from io import StringIO
from hashlib import sha256
from subprocess import run,PIPE
from time import process_time
from resource import getrusage,RUSAGE_SELF,RUSAGE_CHILDREN
from math import ceil
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from ownhat import inputs
from linegrid import pw,emit
from matchcells import keys,levels,Z,root
J=(226,236,246,256)
def generate(y,c,d,h,cuts):
    stream=StringIO()
    with redirect_stdout(stream):
        inputs(256,y,c,d,h,1,cuts)
        emit(*(pw(2*(256-j),39) for j in J))
    return stream.getvalue().encode('ascii')
def price(y,c,d,exe,flag='many'):
    assert 5<=y<=9 and c in (0,1,2,4)
    trial=flag=='trial'
    assert trial or flag=='many'
    best={}
    print('ownmany y parity slope nrows unit',y,c,d,6,Z,flush=True)
    for h in ((18,) if trial else levels):
        cuts=[30,54,76] if trial else [k for k in (24,40,54,68,84,102,120) if k<(2*h+10)*2]
        dat=generate(y,c,d,h,cuts)
        v=run([exe],input=dat,stdout=PIPE,check=True).stdout
        s=v.decode('ascii').splitlines()
        print('level',h,'sha256',sha256(dat).hexdigest(),sha256(v).hexdigest(),*cuts,flush=True)
        assert list(map(int,s[0].split()[8:]))==[256,40,y,8,h,c,2,57-4*y]
        for line,k in zip(s[1:],keys,strict=True):
            k1,*w=line.split()
            assert int(k1)==k and len(w)==24
            for i,t in enumerate(w):
                x=ceil(Z*F(float.fromhex(t)))
                assert 0<x
                best[k,i]=min(best.get((k,i),(x,h)),(x,h))
        print('cpu',round(process_time()+getrusage(RUSAGE_CHILDREN).ru_utime,3),
              'rss',getrusage(RUSAGE_SELF).ru_maxrss,getrusage(RUSAGE_CHILDREN).ru_maxrss,
              file=sys.stderr)
    for k in keys:
        win=''.join(str(levels.index(best[k,i][1])) for i in range(24))
        print(k,win,*(best[k,i][0] for i in range(24)))
@cache
def read(y,c,d):
    s=(root/f'ownmany_{y}_{c}_{d}.txt').read_text().splitlines()
    assert s[0]==f'ownmany y parity slope nrows unit {y} {c} {d} 6 {Z}'
    for row,h in zip(s[1:5],levels,strict=True):
        assert int(row.split()[1])==h and row.startswith('level ')
    v={}
    for line,k in zip(s[5:],keys,strict=True):
        a,b,*w=line.split()
        assert int(a)==k and len(w)==len(b)==24 and set(b)<=set('0123')
        v[k]=list(map(int,w))
        assert min(v[k])>0
    return v
if __name__=='__main__':price(*map(int,sys.argv[1:4]),*sys.argv[4:])
