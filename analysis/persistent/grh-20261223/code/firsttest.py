"""Here: python3 -I -B -S code/firsttest.py 0 0 | cmp - code/receipts/firsttest0_0.txt"""
from fractions import Fraction as F
from math import ceil
from pathlib import Path
from collections import Counter
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from firstcap import up,R
from holdcheck import read,lg
from feeaudit import tables
S=10**9
def amounts(limit):
    H={}
    for a,b in ((0,32),(32,256)):
        for line in (R/f'ordbins_{a}_{b}.csv').read_text().splitlines()[1:]:
            j,d,f,n,u,v,w,c=map(int,line.split(','))
            assert 23<=j<=38 and v+u+w<=n and c<=v+u+w
            # 2^j < 10^12 shows C^6>X implies 10000 P^2>M.
            assert 1<<j<10**12
            H[j,d,f]=(n if 3*(d+f)<5*j else 0,c,u+v+w,u+v+w)
    if limit:
        assert limit in (256,512,1024,2048,4096)
        tab={}
        for i in range(128,limit,64):
            _,_,_,v=read(i,i+64)
            j=lg(i)+31
            for (d,f),vals in v.items():
                s=tab.setdefault((j,d,f),[0]*4)
                for k,l in enumerate((1,4,5,6)):s[k]+=vals[l]
        assert {k:v for k,v in H.items() if k[0]==38 and any(v)}=={k:tuple(v) for k,v in tab.items() if k[0]==38}
        H.update(tab)
    return H
def cashfile(a,b,flag):
    price=tables(R/(f'holdprice_{a}_{b}_run.fees' if flag else f'oldprice_{a}_{b}.fees'))
    path=R/(f'rowsrun_{a}_{b}_run.fees.cash' if flag else f'rowsold_{a}_{b}.cash')
    d={}
    for line in path.read_text().splitlines():
        j,c,p,x,u,v,l,r,g,h=map(int,line.split())
        assert 0<=x<=min(c,p) and 0<u and 0<v and j not in d
        assert c+p-x==price[j,3][0]
        assert u**6>1<<j and 10000*v*v>=1<<(j-1)
        assert c>=1 and p>=1 and u<=l<=c*u and r*r<=p*p*(v<<40)
        assert u*u<=v or x<c
        assert l<<62<=(g+c)<<j and (g<<j-1)<=l<<62
        assert r<<42<=(h+p)<<j and (h<<j-1)<=(r+p)<<42
        d[j]=(c,p,x,u,v,l,r,g,h)
    assert set(d)=={j for j,t in price}
    return d
def combine(a,b):
    return tuple((max if i in (3,4) else sum)((x,y)) for i,(x,y) in enumerate(zip(a,b,strict=True)))
def allcash(limit):
    d={}
    for a,b in ((0,32),(32,256)):
        w=cashfile(a,b,False)
        assert not set(d)&set(w)
        d.update(w)
    assert set(d)==set(range(23,39))
    if limit:
        v={}
        for a in range(128,limit,64):
            k=lg(a)+31
            d1=cashfile(a,a+64,True)
            assert set(d1)=={k}
            v[k]=combine(v.get(k,(0,)*9),d1[k])
        assert d[38]==v[38]
        d.update(v)
    return d
def calc(limit=0,cash=0):
    H=amounts(limit)
    print('through',limit,'cash',cash,'unit x1e9')
    print('j nbox 1/sqrt(hg)*X^a a=7/48,1/8, P^beta/X beta=15/16,7/8, C6 high union')
    more={}
    for j in range(23,39 if not limit else lg(limit)+31):
        n=c=p=b=0
        x=y=z=t=F()
        for (j0,d,f),(r,u,v,w) in H.items():
            if j!=j0:continue
            n+=r;c+=u;p+=v;b+=w
            if not r:continue
            g=d+f
            assert 3*g<5*j
            x+=r*up(7*j-24*g,48)
            y+=r*up(j-4*g,8)
            z+=r*up(15*(2*j-g)-16*j,16)
            t+=r*up(7*(2*j-g)-8*j,8)
        print(j,n,*(ceil(a*S) for a in (x,y,z,t)),c,p,b)
        more[j]=(c,p,b)
    if cash:
        print('j peakC peakP C/X^(5/6), sqrtP/X^(11/12), X^(1/6)/D, X^(1/12)/sqrt(hg), pairs lo hi')
        for j,(c,p,w,u,v,l,r,g,h) in sorted(allcash(limit).items()):
            assert (c,p,c+p-w)==more[j]
            def bound(t,y,a,b):
                return int(t*S/up(-a,b)),ceil((t+y)*S*up(a,b))
            vals=(*bound(l,0,-5*j,6),*bound(r,p,-11*j-240,12),*bound(g,c,j-372,6),*bound(h,p,j-744,12))
            assert 28*vals[1]<S and vals[3]<S and 14*vals[5]<S and vals[7]<2*S
            print(j,u,v,*vals)
if __name__=='__main__':calc(*map(int,sys.argv[1:]))
