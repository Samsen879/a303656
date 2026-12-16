#!/usr/bin/env python3
"""Here: python3 -I -B code/rays_check.py test .work/raydata .work/rays ; python3 -I -B code/rays_check.py summary code/receipts/ry400.csv code/receipts/rays2b.csv"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import ceil,gcd,isqrt
from pathlib import Path
from struct import iter_unpack
from subprocess import check_output,check_call,DEVNULL
import sys
from tempfile import TemporaryDirectory
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,Cell,fee,band,bounds
from compress import ETA,proposed2,trans
from compress_check import unpack

def read(txt):
    vals=txt.splitlines()
    k,w,f,g,hi,cut=vals[0].split(',')
    assert k=='grid' and list(map(int,[w,f,g]))==[60,32,84]
    labels={};res={}
    for s in vals[1:]:
        k,*v=s.split(',')
        i,*z=map(int,v)
        if k=='band':
            assert i not in labels and min(z)>=0
            labels[i]=z
            continue
        assert k=='part' and i in labels
        j,c,n,l,u,a,b=z
        assert l<=u and a<=b and min(z)>=0 and (i,j,c) not in res
        r=F(4,3)**int(i<2)/2**84
        res[i,j,c]=(n,l*r,u*r,a*r*ETA**c,b*r*ETA**c)
    assert sorted(labels)==list(range(6))
    assert set(res)=={(i,j,c) for i in labels for j in range(4) for c in range(2)}
    assert all(sum(y[0] for (i,j,c),y in res.items() if i==v)==z[3] for v,z in labels.items())
    return int(hi),int(cut),labels,res

def field(d,pred=lambda i,j,c:True):
    row=[sum(z[k] for k0,z in d.items() if pred(*k0)) for k in range(5)]
    assert row[1]<=row[4]
    return row

def fmt(row):
    return ' '.join(map(str,[row[0]]+[ceil(t*10**18) if j%2 else int(t*10**18) for j,t in enumerate(row[1:])]))

def category(x,y):
    if x.h==x.g and y.h==y.g:return 0
    if x.h==x.g or y.h==y.g:return 1
    return 2 if x.h*y.g==x.g*y.h else 3

def test(gen,exe):
    for lo,hi in [(20,320),(100,2000),(2000,18000),(1000,50000),(1990000,2000000)]:
        with TemporaryDirectory(dir='.work') as folder:
            path=Path(folder)/'x.bin'
            check_call([gen,str(lo),str(hi),str(path)],stderr=DEVNULL)
            rows=[]
            for p in fk.inert_primes(7,hi):
                if p>lo:rows.append((p,fk.top_prime(p),*fk.periods(p)))
            rows.sort(key=lambda z:(z[1],z[0]))
            assert list(iter_unpack('=4I',path.read_bytes()))==rows
            D=2**130
            expect=defaultdict(lambda:[0,F(),0,0])
            groups=defaultdict(list)
            for p,q,h,g in rows:
                x=Cell(h,g)
                for y in groups[q]+[x]:
                    k=band(q),category(x,y),int(trans(x,y))
                    b=expect[k]
                    m=1 if x is y else 2
                    b[0]+=m;b[1]+=m*fee(x,y)
                    a=proposed2(x,y)*D*D
                    v=isqrt(a.numerator//a.denominator)
                    b[2]+=m*v;b[3]+=m*(v+1)
                groups[q].append(x)
            for cut in (1,2,8,16,100000):
                upper,k,labels,got=read(check_output([exe,str(path),str(hi),str(cut)],text=True,stderr=DEVNULL))
                assert (upper,k)==(hi,cut)
                assert sum(z[0] for z in labels.values())==len(rows)
                assert sum(z[1] for z in labels.values())==len(groups)
                for i,(n,l,u,a,b) in got.items():
                    m,c,e,f=expect[i]
                    assert n==m and l<=c<=u and D*a<=e<=f<=D*b,(lo,hi,cut,i)
            print('ok',lo,hi,len(rows),sum(len(l)**2 for l in groups.values()))

def summary(names):
    for path in names:
        hi,k,V,d=read(Path(path).read_text())
        Z=field(d)
        print('panel',hi,k,'labels rounds pairs rays layers direct',*[sum(t[i] for t in V.values()) for i in (0,1,3,4,5,6)])
        print('ordered and 1e-18 lower/upper pairs for (9), (K2)')
        for i in range(6):print('band',i,fmt(field(d,lambda j,y,c:i==j)))
        for i in range(4):print('cat',i,fmt(field(d,lambda j,y,c:i==y)))
        print('all',fmt(Z))
        if hi==400000000:
            r=Path(__file__).resolve().parent/'receipts'
            H,_,D,Y=unpack((r/'comp400.txt').read_text())
            cost,t,_=bounds(path=r/'ex400.txt')
            assert H==(10000000,hi,10336320)
            for i in range(6):
                z=field(d,lambda j,y,c:j==i)
                l,u=Y[i][:2]
                assert z[0]==sum(n*2**j for (g,a,b,j,c),(n,_,_) in D.items() if g==i)
                assert z[3]<=u and l<=z[4]
                vals=[F(0),F(0)]
                for (g,a,b,j),(n,v,_,_) in t.items():
                    if g!=i:continue
                    w=F(4,3)**(a+int(i<=1))*2**(b+j)/10**19
                    vals[0]+=w*v;vals[1]+=w*(v+n)
                assert vals[0]<=z[2] and z[1]<=vals[1]
            print('previous 400M envelopes intersect for all six bands')
        if hi==2000000000:
            assert sum(t[0] for t in V.values())==48780228
            assert Z[0]==2*68683589941-48780228
            print('positive root for remaining K2 norm squared, rounded down to 1e-12')
            lo,up=0,44*10**9
            def valid(n):
                v=F(n,10**12)
                gap=F(11,250)-Z[2]-v
                return gap>=0 and gap*gap>=4*Z[4]*v
            while up>lo+1:
                m=(up+lo)//2
                if valid(m):lo=m
                else:up=m
            assert valid(lo) and not valid(up)
            print(lo)

if __name__=='__main__':
    assert __debug__
    if sys.argv[1]=='test':test(*sys.argv[2:])
    else:
        assert sys.argv[1]=='summary'
        summary(sys.argv[2:])
