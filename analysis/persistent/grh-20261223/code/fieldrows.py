"""Here: bash code/fieldrows.sh 38 | python3 -I -B -S code/fieldrows.py | cmp - code/receipts/fieldrows38.txt"""
from pathlib import Path
from math import gcd,ceil
from fractions import Fraction as F
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import phi,logbounds

scale=1<<68

def box(q,d):
    t=scale**d*q
    a=t.numerator//t.denominator
    u=1<<((a.bit_length()+d-1)//d)
    while True:
        z=((d-1)*u+a//u**(d-1))//d
        if z>=u:break
        u=z
    assert u**d<=t<(u+1)**d
    return F(u,scale),F(u+1,scale)

def run(data):
    tag,j,labels,terms=next(data).split()
    j,labels,terms=map(int,(j,labels,terms))
    assert tag=='window' and 38<=j<=42 and labels>=terms
    X=1<<j
    vl,vh=(j*v for v in logbounds(2))
    yl,yh=box(X**4,3)
    El=F(int(yl/vh**2*scale),scale)
    Eu=F(ceil(yh/vl**2*scale),scale)
    assert 0<El<Eu
    M=F(27*X*scale,50)
    Nl=int(M/vh);Nu=ceil(M/vl)
    easy=int(El*scale**6)
    tab=[[0]*8 for _ in range(2)]
    nrows=0
    last=(0,0)
    for line in data:
        if line.startswith('done '):
            tag,t,cnt=line.split()
            assert int(t)>=nrows==int(cnt)
            break
        u,v,n,ph=map(int,line.split())
        assert (u,v)>last and min(u,v)>=3 and n>0
        last=u,v
        nrows+=1
        c=gcd(u,v);P=u*v
        assert P**3>X and P//c<X and u*v%2
        if u==v:assert c**6>X
        elif 2*P**2<=X or c**6>X and 18522*P**2<=1000*X*c**3:continue
        col=int(u!=v)
        a=tab[col];a[0]+=1;a[1]+=n
        if not col or nrows%103==1:assert ph==phi(P//c)
        B=P*ph
        ul=max(0,n*scale-(Nu+B-1)//B)
        uh=max(0,n*scale-Nl//B)
        if not uh:continue
        a[2]+=1
        lo=P*ul**2;hi=P*uh**2
        a[3]+=lo;a[4]+=hi
        if col and uh**6*P**2<=easy:
            a[5]+=lo;a[6]+=hi
            continue
        if col:
            def cap(E,side):
                return box(E*P**4,6)[side]*scale
        else:
            def cap(E,side):
                return box(F(1000,1001)**21*c**18*F(8,5)**24*E**8,21)[side]*scale
        if hi>0:
            h=int(cap(Eu,1))*uh
            l=int(cap(El,0))*ul
            a[5]+=min(lo,l);a[6]+=min(hi,h)
            if h<lo:a[7]+=1
    else:raise ValueError('stream ended early')
    assert next(data,None) is None
    print('j labels terms full delivered',j,labels,terms,t,cnt)
    assert sum(k[1]for k in tab)<=terms
    print('class nrows hits positive clipped uncut x1e9 paid x1e9')
    def values(L,H):
        assert L<=H
        a=int(10**9*L/(scale**2*Eu));b=ceil(10**9*H/(scale**2*El))
        assert a<=b<=a+2
        return a,b
    for k,r in enumerate(tab+[[sum(v)for v in zip(*tab)]]):
        print(('D','U','all')[k],*r[:3],r[7],*values(*r[3:5]),*values(*r[5:7]))
    print('PASS')
if __name__=='__main__':run(iter(sys.stdin))
