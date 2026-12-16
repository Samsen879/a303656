#!/usr/bin/env python3
"""Here: python3 -I -B -S code/cross_check.py code/receipts/cross*.csv"""
from pathlib import Path
from math import gcd,prod
import sys,csv
from collections import defaultdict
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bezout_check import lead
from energy import fk
def modulus(u,j):return u*u+u+1 if j else u-1
def bits(m,j):
    if m<=400:return modulus(3**m,j).bit_length()
    assert 3**400>2**97
    l,h,r=lead(3,m*(1+j))
    a=l-(l>>96)-1;b=h+(h>>96)+1
    assert a.bit_length()==b.bit_length()
    return a.bit_length()+r
def run(args):
    p=10**9+7
    vals=defaultdict(dict)
    n=0
    for path in args:
        with open(path) as f:
            t=csv.reader(f)
            assert next(t)==['k','part','bits','C','Nmod','Rmod']
            for row in t:
                k,j,b,C,X,Y=map(int,row)
                assert 2<=k<=21 and j in (0,1) and j not in vals[k]
                m=3**(k-2)
                assert bits(m,j)==b and modulus(pow(3,m,p),j)%p==X
                assert 0<=Y<p and C>=1 and modulus(pow(3,m,C),j)%C==0
                v=pow(25,3*m,C)
                assert (v*v+v+1)%C==0
                if k<=11:
                    a=modulus(3**m,j);w=25**(3*m);u=w*w+w+1
                    assert u%a%p==Y and gcd(a,u)==C
                vals[k][j]=C;n+=1
    old=Path(__file__).resolve().with_name('receipts')/'offdiag15.csv'
    with open(old) as f:
        t=csv.reader(f);next(t)
        for row in t:
            k,j,b,C,X,Y=map(int,row)
            if j==0:
                assert len(vals[k])==2 and prod(vals[k].values())==C
    for k,row in sorted(vals.items()):
        assert gcd(row.get(0,1),row.get(1,1))==1
        if k>=15:print(k,row,'complete',len(row)==2)
        for c in row.values():
            for M in fk.factorize(c):
                assert M%4==1
                h,g=fk.periods(M)
                assert 3**(k-1)%h==0 and g==3**k
    print(n,'PASS')
if __name__=='__main__':
    assert __debug__
    run(sys.argv[1:])
