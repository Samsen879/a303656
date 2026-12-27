#!/usr/bin/env python3
"""Here: python3 -I -B code/split_check.py .work/split15.csv .work/split19.csv [other sign runs]"""
import csv
from math import gcd,prod
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from bezout_check import lead
from energy import fk

# Complete primitive quotients from TOWER_DATA.md, not just the equal orders.
Q={1:7,2:19,3:109,4:163,5:487,6:1459,9:39367,15:57395629,16:86093443,17:258280327}
P=1000000007


def bitsM(n,s):
    if n<250:return (3**n+1+s*3**((n+1)//2)).bit_length()
    l,h,r=lead(3,n)
    a=l-(l>>96)-1
    b=h+(h>>96)+1
    assert a.bit_length()==b.bit_length()
    return a.bit_length()+r


def modM(n,s,D):
    return (pow(3,n,D)+1+s*pow(3,(n+1)//2,D))%D


def rcheck(k,s,bits,C,e,a,b):
    assert 1<=k<=21 and s in (-1,0,1)
    n=3**(k-1)
    assert bits==bitsM(n,s) and a==modM(n,s,P)
    assert 0<=b<P and C>0 and e>0 and C%e==0
    assert modM(n,s,C)==0
    w=pow(25,n,C)
    F=w*w+w+1
    assert (F*(w-1 if s else 1))%C==0
    assert (gcd(C,F) if s else 1)==e
    if k<=20:
        old=Q.get(k,1)
        assert gcd(modM(n,s,old),old)==C
    if k<=12:
        M=3**n+1+s*3**((n+1)//2)
        v=25**n
        residue=(v**3-1 if s else v*v+v+1)%M
        assert gcd(M,residue)==C and residue%P==b
    for p,l in fk.factorize(C).items():
        h,g=fk.order(9,p),fk.order(25,p)
        assert p>5 and max(h,g)==n*3
        if s:
            assert h==n*3 and ((g==h)==(e%p==0))
        else:
            assert h<=n and g==n*3
        assert modM(n,s,p**l)==0
        assert any(pow(t,3*n,p**(l+1))!=1 for t in (9,25))
        if fk.is_inert(p):assert fk.periods(p)==(h,g)
    return C,e


def main(paths):
    assert 8*prod(Q.values())==674858196724448440463426920083255515361992
    rows={}
    for path in paths:
        with open(path) as f:
            rd=csv.reader(f)
            assert next(rd)==['k','sign','bits','C','e','Mmod','Rmod']
            count=0
            for row in rd:
                k,s,*v=map(int,row)
                assert (k,s) not in rows
                rows[k,s]=rcheck(k,s,*v)
                count+=1
        assert count
    assert all((k,s) in rows for k in range(1,16) for s in (-1,0,1))
    assert (19,-1) in rows
    print('verified',len(rows),'cross-check Q',sum(k<=20 for k,s in rows))
    for k in sorted(set(k for k,s in rows)):
        data={s:(c,e) for (j,s),(c,e) in rows.items() if k==j}
        if k>=19:print(k,data)
        if len(data)<3:continue
        c=prod(x for x,y in data.values())
        e=prod(y for x,y in data.values())
        if c>1 or k>=19:print(k,'signed primitive',c,'signed equal',e)
        if k<=20:
            assert Q.get(k,1)%c==0
            assert all(not fk.is_inert(p) for p in fk.factorize(Q.get(k,1)//c))


if __name__=='__main__':
    assert __debug__
    main(sys.argv[1:])
