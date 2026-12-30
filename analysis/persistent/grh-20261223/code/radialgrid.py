"""Here after radialgrid.sh for 1,2,3:
python3 -I -B -S code/radialgrid.py | cmp - code/receipts/radialgrid.txt"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import isqrt,ceil,gcd
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from pairedsift import extraction,S
from radial import fac,both,ds,invI
from rays import price
ROOT=Path('code/receipts');Z=10**18
def hi(x):
    d=10**27
    v=isqrt(x.numerator*d**2//x.denominator)
    return F(v+int(x*d*d>v*v),d)
def read(s,base=ROOT):
    ls=(base/('radialgrid_'+str(s)+'.csv')).read_text().splitlines()
    assert ls[0]=='grid,15015,251,8,%s,%s'%(s,S)
    out={}
    for l in ls[1:]:
        k,b,*vs=l.split(',');b=int(b)
        x=tuple(F(int(v),S)for v in vs)
        assert len(x)==11 and not x[0] and min(x)>=0 and (k,b) not in out
        out[k,b]=x
    cuts=(34,36,40,44,48,52,56,60,64,68,72,76,80,84,88,92,96,100,104,112,120,128,136,144,152,160,176,192)
    assert list(out)==list(product('HT',cuts))+[('J',j) for j in [40,*range(120,193,8)]]
    for k in 'HTJ':
        vs=[v for (h,j),v in out.items() if h==k]
        for a,b in zip(vs,vs[1:]):assert all(u>=v for u,v in zip(a,b))
    head,old=extraction(ROOT/('pairedsift_15015_251_8_'+str(s)+'.csv'))
    assert head==(15015,251,8,s)
    for j in (40,120):
        a=out['J',j];b=[F(t,S)for t in old[j]]
        # Different cap on the exact-mass vector; compare after summation.
        print('s J, old x1e18, new x1e18, absolute differences x1e18',s,j,ceil(sum(b[1:])*Z),ceil(sum(a)*Z),ceil(sum(abs(u-v)for u,v in zip(a[1:],b[1:]))*Z))
        assert sum(abs(u-v) for u,v in zip(a[1:],b[1:]))<F(1,10**5)
        out['J',j]=tuple(min(u,v)for u,v in zip(a,b))
    return out
def cut(d,n,h,t,j,arr=None):
    i={18:3,21:4,24:5,28:6,32:7,40:8,48:9,64:10}[n]
    z=sum(d['J',40][i+1:])+F(3610,10**12)
    a=b=c=F()
    for g in range(1,i+1):
        H,T,J=(h,t,j) if arr is None else arr[g-1]
        a+=d['H',H][g]
        b+=d['T',T][g]
        if J:
            c+=d['J',J][g]
    return z,a,b,c
def prices():
    norms=[0,483639456032706,630413999980905,549283309270499]
    for s in range(1,4):
        d=read(s)
        print("s n H T J; top mass multiplier late x1e18; tanorm x1e15; norm x1e15 incl R at 0,1e-4,4e-4,16e-4,36e-4")
        R=F(norms[s],Z)
        for n,h,t,j in [(24,64,64,120),(24,80,80,136),(28,80,80,144),(28,96,96,144),(28,96,96,160),(28,96,96,0),(28,104,104,168),(28,112,112,176),(32,112,112,176),(32,120,120,184),(32,128,128,192),(32,144,144,0),(40,152,152,192),(40,160,160,0)]:
            z,a,b,c=cut(d,n,h,t,j)
            m=hi(b)+hi(c)
            print(s,n,h,t,j,*(ceil(x*Z) for x in (z,a,b,c)),ceil(m*10**15),
               *(ceil(hi(R+z+a+(m+F(x,100))**2)*10**15)for x in (0,1,2,4,6)))
        print("by group: g, least H T J giving x1e18 <=10^12, 10^11, 10^10 (zero if missing)")
        for g in range(1,9):
            print(g,*(next((t for (k,t),v in d.items() if k==kk and v[g]*Z<=10**power),0)
                      for power in [12,11,10]for kk in 'HTJ'))
    print("outward grid prices PASS")
def proj():
    n=m=0
    for e in range(1,4096,2):
        t=F()
        for d in ds(e):
            f=e//d
            if gcd(f,d)>1:continue
            x=both(d)[0]*both(f)[1]
            for p,j in fac(f).items():x*=1-F(1,p**(j-1)*(p+1))
            t+=x;m+=1
        assert t==price(e)
        n+=1
    print("projected diagonal identity",n,m,"PASS")
if __name__=='__main__':
    proj()
    prices()
