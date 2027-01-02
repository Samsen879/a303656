"""Here: python3 -I -B -S code/finalprice.py 17 1"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil
from functools import lru_cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from native import readfile,bill
from compare import prefix,sqhi,small,large
from allowance import price_bounds
from calibrated import certified
panels=((38,54,127,3,31),(38,52,63,37,97),(38,44,7,101,241))
@lru_cache(None)
def core():
    f,g=price_bounds()
    m=certified()
    items=['%d'%v for v in small]+['2^%d'%v for v in large[:-1]]+['inf']
    assert len(items)==len(m)==len(f)==len(g)
    return f,g,m,items

def panel(i):
    path='code/receipts/panel_'+'_'.join(map(str,panels[i]))+'.csv'
    h,a=readfile(path)
    assert h==panels[i]
    if i==0:
        assert a[3]['dh']==0
        del a[3]
    assert all(small[i]<=q<small[i+1] for q in a)
    return sqhi(bill(a)['dh'])

def proof(stage=17,n=1):
    assert stage in (17,20,35) and 0<=n<=3
    f,g,m,items=core()
    z=[F()]*23
    for i in range(n):z[i+1]=panel(i)
    u=[x+y+v+F('1.004')*b for x,y,v,b in zip(f,g,z,m)]
    y=prefix(stage)
    k={17:11,20:12,35:14}[stage]
    assert len(y)==k
    if stage==35:
        y=y[:12]+[sum(y[12:])]
        u=u[:12]+[sqhi(sum(v*v for v in u[12:]))]
        items=items[:12]+['inf']
    else:y.extend([F()]*(23-k))
    w=[sqhi(a)+b for a,b in zip(y,u)]
    total=sqhi(sum(v*v for v in w))
    r=total+F('.001642')
    print('prefix',stage,'panels',n,'q_end then prefix^1/2, other, combined all up x1e9')
    for k,a,b,c in zip(items,y,u,w):
        print(k,ceil(10**9*sqhi(a)),ceil(10**9*b),ceil(10**9*c))
    print('upper x1e12',*(ceil(10**12*v) for v in (sum(y),total,r)),
          'max margin floor x1e9',int((F('0.2')-r)*10**9))
    if stage==17 and n==1:assert r<=F('.170300889099') and r+F('.0296')<F('.2')
    return r
if __name__=='__main__':proof(*map(int,sys.argv[1:]))
