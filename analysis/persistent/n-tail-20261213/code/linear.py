#!/usr/bin/env python3
"""Here: python3 -I -B code/linear.py .work/linear code/receipts/linear.txt [code/receipts/native300.csv 300001]"""
from collections import Counter,defaultdict
from csv import reader
from fractions import Fraction as F
from math import lcm,ceil,gcd
from pathlib import Path
from subprocess import check_output
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,fee,fk,inflation,multiplier,bounds
from compress import proposed2
from compress_check import upper,unpack
from native_height import heights
from native_check import read
Y=400000000
P=10000000
R=Path(__file__).resolve().parent/'receipts'
def invoke(exe,l,h,xs):
    return check_output([exe,str(l),str(h),*[str(t) for x in xs for t in (x.ell,x.h,x.g)]],text=True)

def load(text):
    lines=text.splitlines()
    def parse(l):return list(map(int,l.split()[1:]))
    header=parse(lines[0])
    counts=Counter()
    prices={}
    data={}
    for l in lines[1:]:
        if l.startswith('target '):
            q,a,b,c=parse(l)
            x=Cell(a,b);assert x.ell==q and x not in prices
            counts[x]=c
            prices[x]=[F(0),F(0)]
        elif l.startswith('weight '):
            i,j,k,v=parse(l)
            assert (x,i,j) not in data and 0<=i+j<=20 and k>0 and v>=0
            data[x,i,j]=k,v
            c=multiplier(x.ell)*F(4,3)**i*2**j/10**19
            prices[x][0]+=v*c
            prices[x][1]+=(v+k)*c
        else:raise ValueError(l)
    assert all(counts[x]==sum(v[0] for k,v in data.items() if k[0]==x) for x in prices)
    return header,data,prices,counts

def small(exe):
    for a,b in [(3,400),(3,20000),(10000,30000),(120000,135000)]:
        cells=[Cell(*fk.periods(p)) for p in fk.inert_primes(7,b) if p>a]
        xs=list(dict.fromkeys(cells[::max(1,len(cells)//50)]+[Cell(93987,10443),Cell(178215,35643)]))
        h,data,values,counts=load(invoke(exe,a,b,xs))
        assert h==[a,b,len(cells)]
        bins=defaultdict(lambda:[0,0])
        for x in xs:
            z=F(0)
            for y in cells:
                if x.ell!=y.ell:continue
                d=lcm(x.r,y.r)
                c=fee(x,y)
                z+=c
                i=sum(q<=31 for q in fac(d))
                row=bins[x,i,len(fac(d))-i]
                row[0]+=1
                row[1]+=int(c*10**19/multiplier(x.ell)/inflation(d))
            assert values[x][0]<=z<=values[x][1]
        assert data=={k:tuple(v) for k,v in bins.items()}
        print("small",a,b,len(xs),sum(counts.values()))

def primitive(path,limit):
    raw=read(path,limit)
    with open(path) as f:
        rows=reader(f)
        next(rows)
        data={int(d):int(n) for d,n in rows}
    coin=Counter()
    for D,J in data.items():
        for p,(x,e) in raw.items():
            if x.D==D and p<=Y:J//=p**e
        if J==1:continue
        for (h,g,s,t),(w,b) in heights(J,D,Y).items():
            print("nontrivial",D,h,g,s,t,w,b)
            if b:coin[Cell(h,g)]+=b
    true=Counter(x for p,(x,_) in raw.items() if p>Y and p%4==3)
    assert all(v<=coin[x] for x,v in true.items())
    print("primitive count",len(raw),sum(true.values()),sum(coin.values()),"exact",true==coin)
    return coin

def calc(z,v):
    h,t,prices,counts=load(v)
    assert h==[P,Y,10336320] and set(z)==set(prices)
    print("matched in A",sum(counts.values()))
    linear=[sum(z[x]*prices[x][i] for x in z) for i in [0,1]]
    a,b=F(0),F(0)
    for x in z:
        for y in z:
            w=proposed2(x,y)
            if w:
                n=upper(w*10**48)
                a+=z[x]*z[y]*F(n-1,10**24)
                b+=z[x]*z[y]*F(n,10**24)
    both=a+2*linear[0],b+2*linear[1]
    print("L D P x 1e20",*(v for term in [linear,(a,b),both] for v in (int(term[0]*10**20),ceil(term[1]*10**20))))
    assert both[1]<F(4120915,10**8)
    return b

def main(exe,path,*args):
    small(exe)
    old=primitive(R/'native200.csv',200001)
    assert old==Counter({Cell(93987,10443):1,Cell(178215,35643):1})
    b=calc(old,Path(path).read_text())
    if args:
        extra=primitive(args[0],int(args[1]))
        c=old+extra
        calc(c,invoke(exe,P,Y,c))
    head=bounds(path=R/'ex400.txt')[0][1]
    header,stat,t,s=unpack((R/'comp400.txt').read_text())
    assert header==[P,Y,10336320] or header==(P,Y,10336320)
    radius=F(upper(sum(v[1] for v in s.values())*10**24),10**12)
    w=F(upper(b*10**24),10**12)
    assert radius==F(62842262504,10**12) and w<=F(70106947,10**12)
    print("radii x 1e12",int(radius*10**12),int(w*10**12))
    headup=F(2790843004144,10**15)
    assert head<=headup
    for price in [F(223779,10**7),F(246,10000),F(249,10000)]:
        y=F(70106947+upper(price*10**24),10**12)
        bound=headup+2*radius*y+y*y
        phi=(F(52828429886,10**12)+y)**2
        if price<F(23,1000):
            assert bound-headup<=F(4120915,10**8) and bound<F(44,1000)
        if price<=F(246,10000):assert phi<F(44,1000)
        assert phi<F(444,10000)<F(11102494673985561,250000000000000000)
        print(price,ceil(bound*10**15),ceil(phi*10**15))

if __name__=='__main__':
    assert __debug__
    main(*sys.argv[1:])
