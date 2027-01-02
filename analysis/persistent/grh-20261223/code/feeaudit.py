"""Here: python3 -I -B -S code/feeaudit.py 0 | cmp - code/receipts/fees0.txt"""
from collections import Counter
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from holdcheck import R,lg,read
from ordscale import floorroot
def tables(path):
    out={}
    for line in path.read_text().splitlines():
        j,t,n,b,lo,hi=map(int,line.split())
        assert 23<=j<=42 and 0<=t<=3 and 0<=b<=n and 0<=lo<=hi
        assert (j,t) not in out
        out[j,t]=(n,b,lo,hi)
    assert {t for j,t in out}==set(range(4))
    return out
def check(counts):
    for j in sorted({j for j,t in counts}):
        a,b,c,d=[counts[j,t] for t in range(4)]
        for r,s in [(a,b),(b,c)]:
            assert all(x>=y for x,y in zip(r,s))
        for t in (a,b,c,d):
            n,y,lo,hi=t
            assert (hi-lo<=n if not y else hi-lo<=(hi+1279)//1280+2*n)
def old():
    data={}
    moments={}
    for line in (R/'ordmoment.txt').read_text().splitlines():
        if line.split()[0].isdigit():
            j,n,p,h,*_=map(int,line.split())
            assert j not in moments
            moments[j]=(n,p,h)
    for a,b in [(0,32),(32,256)]:
        tab=tables(R/f'oldprice_{a}_{b}.fees')
        assert not set(tab)&set(data)
        boxes=Counter();left=Counter();totals=Counter()
        for line in (R/f'ordbins_{a}_{b}.csv').read_text().splitlines()[1:]:
            j,d,w,n,x,y,z,h=map(int,line.split(','))
            totals[j]+=n
            if 3*(d+w)<5*j:boxes[j]+=n
            left[j]+=x+y+z
        for j,n in totals.items():
            assert boxes[j]==tab[j,0][0]
            assert left[j]==tab[j,3][0]
            assert (n,tab[j,2][0],tab[j,3][0])==moments[j]
        data.update(tab)
    assert len(data)==4*16
    assert sum(x for x,y,z in moments.values())==10575634156
    check(data)
    return data
def sum4(l,r):
    return tuple(x+y for x,y in zip(l,r,strict=True))
def full(upper):
    data=old()
    print('control 23..38 all 10575634156 PASS')
    if upper:
        assert upper in (256,512,1024,2048,4096)
        ab={}
        for a in range(128,upper,64):
            b=a+64;j=lg(a)+31
            tab=tables(R/f'holdprice_{a}_{b}_run.fees')
            _,_,_,cells=read(a,b)
            assert len(tab)==4
            for t,col in enumerate((1,2,3,6)):
                assert sum(c[col] for c in cells.values())==tab[j,t][0]
            for k,v in tab.items():ab[k]=sum4(ab.get(k,(0,0,0,0)),v)
        for t in range(4):
            assert data[38,t]==ab[38,t]
        data.update(ab)
        print('j38 exact price equality PASS to',upper)
        check(data)
    print('j rare dominant (x1e12 lo hi) normalized x1e8 lo hi box active left x1e12 up')
    for j in sorted({j for j,t in data}):
        n,b,l,h=data[j,1]
        z=1<<64
        a=F(10**8*l,z);c=F(10**8*h,z)
        lo=floorroot(int(a**6*(1<<j)),6)
        hi=floorroot(int(c**6*(1<<j)),6)+1
        assert lo**6<=a**6*(1<<j)<=c**6*(1<<j)<hi**6
        print(j,n,b,int(F(l*10**12,z)),ceil(F(h*10**12,z)),lo,hi,
              *(ceil(F(data[j,t][3]*10**12,z)) for t in (0,2,3)))
    return data
if __name__=='__main__':full(int(sys.argv[1]))
