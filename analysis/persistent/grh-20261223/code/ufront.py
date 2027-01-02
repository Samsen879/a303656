"""Here: python3 -I -B -S code/ufront.py 512
First column of each slice is a lower bound, last is an upper bound for (9).
"""
from pathlib import Path
import sys
from math import ceil, floor
from fractions import Fraction as F
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import readcost,profile,factor
from gram import items
from fold import root,load,sq,counted,kept_count,read
from front import booked
def price(t,k):
    return (t[k+'i']+t[k+'c'])*factor(t['slice'])
def ledger(stop,folder=root):
    a=readcost(folder/'cost64_0_0_35.csv')
    p=items(128,35)
    d=items(256,35)
    r=profile(128,root)
    assert len(a)>=stop
    out={}
    for s in range(stop):
        b=a[s]
        assert b['new']==p[s]['old'] and b['inner']+p[s]['cross']+p[s]['inner']==r[s]['ordered']
        assert all(b[k]==0 for k in ('old','cross','Lc','Uc','Gc','G0'))
        assert b['Gi']==p[s]['G0'] and d[s]['G0']==p[s]['G0']+p[s]['Gi']+p[s]['Gc']
        assert b['groups']<=r[s]['groups'] and b['visits']<=r[s]['divs']
        if s<=2:
            old=load(root/'fused0_256_0_3.csv')[1][s]
            for k in 'LUG':assert sum(price(v[s],k) for v in (a,p,d))==price(old,k)
        out[s]=[sum(price(v[s],k) for v in (a,p,d)) for k in 'LU']
    if stop==35:
        z=read()
        assert sum(x['new'] for x in a.values())==z[64<<31]-z[10**7]
    return out
def old_to_first():
    fused={}
    for f in [root/'tiny0_512_0_2.csv',*sorted(root.glob('fused0_512_*.csv'))]:
        tag,G,O,R,_,_=load(f)
        assert tag==('fused',0,512,len(fused),len(fused)+len(G))
        fused.update(G)
    assert list(fused)==list(range(8))
    n=booked(512)
    assert all(t['new']==n[s] for s,t in fused.items())
    return fused
def slices(i,j):
    cut=kept_count(i,j)
    start=8 if i==256 else 2
    rows=Counter()
    pos=i
    out={s:[] for s in range(start,35)}
    for f in sorted(root.glob('fold*_*.csv'),key=lambda f:int(f.stem.split('_')[0][4:])):
        a,b=map(int,f.stem[4:].split('_'))
        if a<i or b>j:continue
        tag,G,O,R,_,_=load(f)
        assert pos==a and tag==('range',a,b,cut,1)
        pos=b;rows.update(R)
        for s,t in G.items():out[s].append(t)
    assert pos==j and counted(i,j,sum(rows.values()))
    pos=start
    for f in sorted(root.glob(f'low{i}_{j}_*_*.csv'),key=lambda f:int(f.stem.split('_')[2])):
        tag,G,O,R,_,_=load(f)
        assert tag==('low',i,j,pos,pos+len(G))
        pos+=len(G)
        for s,t in G.items():out[s].append(t)
    assert pos==cut
    for s,r in out.items():
        assert sum(t['new'] for t in r)==rows[s]
        assert len(r)==(1 if s<cut else len(out[34]))
    return out
def test(n):
    a=ledger(35)
    old=old_to_first()
    d={s:[price(t,'L'),price(t,'U')] for s,t in old.items()}
    assert n in (512,1024,1536,2048)
    if n>512:
        G=load(root/f'tiny0_{n}_0_2.csv')
        assert G[0]==('fused',0,n,0,2)
        count=booked(n)
        for s,t in G[1].items():
            assert count[s]==t['new']
            d[s]=[price(t,'L'),price(t,'U')]
    for s in d:assert all(v>=b for v,b in zip(d[s],a[s]))
    parts={s:[] for s in range(35)}
    for i,j in [(256,512)]+[(k,k+512) for k in range(512,n,512)]:
        for s,r in slices(i,j).items():parts[s].extend(r)
    print('after 2^39 to',n<<31,'outward x1e18')
    low=high=F(0)
    print('slice, lower, upper, lower within extra batches, upper within extra batches')
    for s in range(35):
        l,u=d.get(s,a[s]);ll,uu=a[s]
        e=sum(price(t,'L') for t in parts[s])
        y=sum(sq(price(t,'U')) for t in parts[s])
        dl=l-ll+e;du=u-uu+2*sq(u)*y+y*y
        assert 0<=dl<=du
        low+=dl;high+=du
        print(s,floor(dl*10**18),ceil(du*10**18),floor(e*10**18),ceil(y*y*10**18))
    L=floor(low*10**18);U=ceil(high*10**18)
    print('increment',L,U)
    print('W5 interval',4660129639390045+L,4660129692166913+U)
    rem=34158390296083964-U
    assert rem>0
    print('W5 sufficient',rem)
if __name__=='__main__':test(int(sys.argv[1]))
