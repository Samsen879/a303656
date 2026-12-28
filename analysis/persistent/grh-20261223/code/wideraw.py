"""Here: python3 -I -B -S code/wideraw.py 1024 4 1 1"""
from pathlib import Path
from fractions import Fraction as F
from math import ceil,floor
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from append import cells,total,root,merge,read,band,profile
from ufront import booked,load,price
from windows import fk
from cost39 import cuts
E=10**18

def one(n,s,d):
    parent=profile(256,root)[s]
    assert n in (512,1024,1536,2048) and d>=1 and 0<=s<11
    k=band(cuts[s]);assert {band(q) for q in fk.primes_upto(cuts[s+1]-1) if q>=cuts[s]}=={k}
    fs={};t={};diag={}
    for i in range(d):
        h,r,u,v=read(root/f'raw{n}_{s}_part{i}of{d}.csv')
        assert h==(10**7,n<<31,39,3)
        merge(fs,r);merge(t,u);merge(diag,v)
    assert set(fs)==set(range(6)) and sum(c for c,m in fs.values())==fs[k][0]
    full=booked(n)[s]
    assert total(diag)[0]==full and total(diag,lambda z:z[1]==0)[0]==parent['labels']
    base=total(t,lambda z:z[2]==0)
    assert base[0]==parent['ordered']
    for f in root.glob('add256_*_*.csv'):
        i,j=map(int,f.stem.split('_')[1:])
        if i<=s<j and sum(band(cuts[a])==k for a in range(i,j))==1:
            _,_,_,a,b=cells(f)
            for old,new,single in ((a,t,False),(b,diag,True)):
                for c in ((0,) if single else range(4)):
                    def use(z):return z[0]==k and (single or z[-1]==c)
                    count,l,r=total(old,use)
                    m,x,y=total(new,lambda z:use(z) and z[1 if single else 2]==0)
                    assert m==count and x<=r and y>=l
            break
    if s<2:tfile=root/f'tiny0_{n}_0_2.csv'
    else:tfile=root/f'sign0_{n}_{s}_{s+1}.csv'
    if tfile.exists():
        _,g,_,_,_,_=load(tfile)
        z=g[s]
        assert fs[k]==(z['groups'],z['inner']) and z['new']==full
        _,x,y=total(t)
        assert price(z,'L')<=y and price(z,'U')>=x
    new=total(t,lambda z:z[2]==1)
    cross=total(t,lambda z:z[1]<z[2])
    inner=total(t,lambda z:z[1]==1)
    assert new[0]+base[0]==fs[k][1] and cross[0]+inner[0]==new[0]
    print(s,d,full,fs[k][0],fs[k][1],new[0],floor(E*new[1]),ceil(E*new[2]),ceil(E*cross[2]),ceil(E*inner[2]))
    return new[1:]
def main(n,stop,parts):
    assert n in (1024,1536,2048) and 0<len(parts)<=11
    a,*data=(root/f'urange{n}_{stop}.txt').read_text().splitlines()
    assert a==f'endpoint {n<<31} full through {stop-1} delta versus 2^39 x1e18, lower upper'
    b=[list(map(int,r.split())) for r in data[:35]]
    assert [r[0] for r in b]==list(range(35))
    assert data[35].startswith('increment ') and (
        0<=int(data[35].split()[1])-sum(r[2] for r in b)<35 and 0<=sum(r[3] for r in b)-int(data[35].split()[2])<35)
    print('to',n<<31,'anchor',stop,'exact through',len(parts)-1)
    print('s parts labels groups ordered added L U crossU innerU x1e18')
    x=y=F(0)
    for s,d in enumerate(parts):
        lo,hi=one(n,s,d)
        assert b[s][2]<=ceil(E*hi) and b[s][3]>=floor(E*lo)
        x+=max(lo,F(b[s][2],E))
        y+=min(hi,F(b[s][3],E))
    lo=floor(E*x);hi=ceil(E*y)
    print('low slices',lo,hi)
    L=lo+sum(r[2] for r in b[len(parts):])
    U=hi+sum(r[3] for r in b[len(parts):])
    print('increment',L,U)
    print('W5 interval',4660129639390045+L,4660129692166913+U)
    print('W5 sufficient',34158390296083964-U)
if __name__=='__main__':main(*map(int,sys.argv[1:3]),list(map(int,sys.argv[3:])))
