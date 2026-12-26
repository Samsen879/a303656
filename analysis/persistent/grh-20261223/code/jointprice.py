"""Here: python3 -I -B -S code/jointprice.py 17 1 8 (mixed prefixes in code/receipts)."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import ceil,isqrt
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cost39 import readcost,factor,profile,root
from compare import prefix,sqhi,small,large
from mainterm import prices
from complement import loglo
from allowance import price_bounds
from finalprice import panel

LIMIT=F(1,5)-F('.001642')
factorM=F('1.004')*F('1.846')/(38*loglo(2))
def select(n=128,stop=8,folder=root):
    assert n in (128,256)
    e=n//2
    rows=profile(n,root)
    a={}
    for f in sorted(Path(folder).glob(f'mixed{n}_{e}_*_*.csv'),key=lambda v:int(v.stem.split('_')[2])):
        i,j=map(int,f.stem.split('_')[2:])
        if i>=stop:break
        t=readcost(f)
        assert list(t)==list(range(i,j)) and i==len(a) and j<=stop
        a.update(t)
    assert len(a)==stop
    out=[]
    for s,v in a.items():
        row=rows[s];N=v['old']+v['new']
        assert N==row['labels'] and (v['groups'],v['peak'],v['visits'])==(row['groups'],row['peak'],row['divs'])
        assert v['cross']+v['inner']<=row['ordered']
        if n==256:
            base=profile(e,root)[s]
            assert v['old']==base['labels'] and v['cross']+v['inner']==row['ordered']-base['ordered']
        i=len(out)
        price=factor(s)
        if n==128:h=price*(v['G0']+v['Gi']+v['Gc']);c=price*2**40*(v['A38']+v['B38'])
        else:h=price*v['G0'];c=price*2**40*v['A38']
        if s and rows[s-1]['q_end']!=small[i-1]:
            old=out.pop();h+=old[0];c+=old[1]
        out.append((h,c))
    assert rows[stop-1]['q_end']==small[len(out)-1]<=100001
    return out

@lru_cache(None)
def components():
    x,y=prices('code/receipts/calibrated.csv',True)
    f,g=price_bounds()
    m=[factorM*sqhi(z) for z in x]
    p=[factorM*F(41,16*5159)*sqhi(z)+v+w for z,v,w in zip(y,f,g)]
    return m,p

def options(raw,cent,rest,groups,labels,show=True):
    assert len(raw)==len(cent)==len(rest)==len(labels)
    a=F();b=F();candidates=[]
    if show:print('q_end Y^1/2 projection^1/2 base other cross Cauchy auxiliary A & R, up x1e12')
    for i,(u,v,t,k) in enumerate(zip(raw,cent,rest,labels)):
        y=sqhi(u);h=c=F()
        if i<len(groups):
            h=sqhi(groups[i][0]);c=min(h*v,factorM*groups[i][1])+h*t
            y=min(y,h)
        r=(y+v+t)**2
        a+=r;b+=r
        p=z=r
        if i<len(groups):
            p=y*y+(v+t)**2+2*c;z=h*h+(v+t)**2+2*c
            if p<r:candidates.append((max(F(),z-r)/(r-p),i,p-r,z-r))
        if show:print(k,*[ceil(x*10**12) for x in (y,h,v,t,c,y*(v+t),p,z)])
    data=[(a,b,())]
    for _,i,de,df in sorted(candidates):
        data.append((data[-1][0]+de,data[-1][1]+df,(*data[-1][2],i)))
    return data

def maxdelta(a,b):
    r=sqhi(b);lo=0;hi=2*10**8
    assert a<LIMIT**2
    while hi>lo+1:
        t=(hi+lo)//2;d=F(t,10**9)
        if a+2*r*d+d*d<LIMIT**2:lo=t
        else:hi=t
    return lo
def best(options,show=True,expect=None):
    t,u,v=max(options,key=lambda z:maxdelta(*z[:2]))
    d=maxdelta(t,u)
    if expect is not None:assert (ceil(t*10**15),ceil(u*10**15),v)==expect
    if show:
        print('selected',v)
        print('squares up x1e15',ceil(t*10**15),ceil(u*10**15))
        print('without mixed, with mixed, gain in 1e-9',maxdelta(*options[0][:2]),d,d-maxdelta(*options[0][:2]))
    return d
def proof(stage,num,stop,folder=root,n=128,expect=None):
    assert stage in (17,20,35) and 0<=num<=3 and stop<=stage
    groups=select(n,stop,folder)
    raw=prefix(stage);m,p=components();p=p[:];labels=[*small,*['2^%s'%k for k in large[:-1]],'inf']
    for i in range(num):p[i+1]+=panel(i)
    if stage==35:
        raw=raw[:12]+[sum(raw[12:])]
        m=m[:12]+[sqhi(sum((x+y)**2 for x,y in zip(m[12:],p[12:])))]
        p=p[:12]+[F()]
        labels=labels[:12]+['inf']
    else:raw.extend([F()]*(len(p)-len(raw)))
    return best(options(raw,m,p,groups,labels),expect=expect)
def first():
    for stage,a,b,delta,n in ((17,26781794504890,28725767752162,337,199987388930),
                               (20,27013983818561,28957957065834,330,199970587635)):
        print("stage",stage,"panels 1 mixstop 8")
        d=proof(stage,1,8,expect=(a,b,(0,4,5,6,3,2)))
        assert d>=delta*100000
        r=1+isqrt(b*10**9)
        x=F(a,10**15)+2*F(delta,10000)*F(r,10**12)+F(delta,10000)**2
        assert 1+isqrt(int(x*10**24))+1642000000==n<2*10**11

if __name__=='__main__':
    if sys.argv[1]=='first':first()
    else:proof(*map(int,sys.argv[1:4]),*sys.argv[4:5],*map(int,sys.argv[5:]))
