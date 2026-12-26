"""Here: python3 -I -B -S code/panel.py code/receipts/panel_11_14_7_3_97.csv"""
import sys
from pathlib import Path
from fractions import Fraction as F
from math import ceil,prod
from functools import lru_cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from native import output,readfile,fac
from moments import logbounds
from calibrated import constants
R=2**32
@lru_cache(maxsize=None)
def logcell(i,t):
    s=F(t,128+t)
    z=F(t+1,129+t)
    low=F(693147*i+int(2*10**6*s),10**6)
    high=F(693148*i+ceil(10**6*(2*z+2*z**3/(3*(1-z*z)))),10**6)
    v=(1<<i)//64
    assert low<logbounds((64+t)*v,8)[0] and high>logbounds((65+t)*v,8)[1]
    return int(R/high),ceil(R/low)
def center(D,lo,C):
    p0=int(F('1.320')*F('.996')*R)
    p1=ceil(F('1.322')*F('.996')*R)
    for l in sorted(fac(D)):
        z=F(l-1,l-2)*(1-F(1,l*l))
        p0=int(p0*z);p1=ceil(p1*z)
    v0=v1=0
    for c in range(1,C+1,2):
        p=2*c*D+1
        if p<=1<<lo:continue
        z=F(R,c*c)*prod(F(l-1,l-2) for l in fac(c) if D%l)
        i=p.bit_length()-1
        u,v=logcell(i,p//(1<<(i-6))-64)
        v0+=int(z)*u//R;v1+=ceil(F(ceil(z)*v,R))
    return F(p0*v0//R,R),F(ceil(F(p1*v1,R)),R)
def check(path):
    p=Path(path)
    assert p.stem.startswith("panel_")
    args,rows=readfile(p)
    source=p.with_name('native'+p.name[5:])
    if source.is_file():
        assert args==readfile(source)[0]
        for q,r in readfile(source)[1].items():
            assert all(r[k]==rows[q][k] for k in r if k not in ('plus','dl','dh','ul','uh'))
        print('common columns match',len(rows))
    output(p,center)
if __name__=='__main__':
    constants()
    assert (32*R*251**3+251**3)<2**64 and 64*R**2//5<2**69
    for i in range(9,62):
        for t in range(64):logcell(i,t)
    print('inverse logarithm buckets',logcell.cache_info().currsize)
    for path in sys.argv[1:]:check(path)
