#!/usr/bin/env python3
"""Here: python3 -I -B code/ninth_check.py .work/ninth14.csv .work/ninth18.csv [individual direction files]"""
from collections import defaultdict
import csv
from itertools import combinations
from math import gcd,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bezout_check import lead
from energy import fk


P=1000000007
labels={-1,1,47,-47,-2,2,-8,8,5}


def polys(u,w):
    d={5:w*w-u}
    for e in (-1,1):
        d[e]=w-e*u
        d[e*47]=w*w+e*u*w+u*u
        d[e*2]=u*u-e*w
        d[e*8]=u*w-e
    assert d.keys()==labels
    return d


def toy():
    hits=set()
    count=0
    def check(u,w):
        nonlocal count
        A=u**6+u**3+1
        assert gcd(A,6)==1
        F=w**12+w**6+1
        C={j:gcd(A,t) for j,t in polys(u,w).items()}
        for x,y in combinations(C.values(),2):assert gcd(x,y)==1
        assert prod(C.values())==gcd(A,F)
        count+=1
        return C
    for u in range(3,301,3):
        for w in range(2,101):check(u,w)
    for k in (1,2,3,5,7):
        p=19
        d=p**k
        u=3*(pow(4,19**(k-1),d)*pow(3,-1,d)%d)
        assert pow(u,9,d)==1 and pow(u,3,p)!=1
        for a in (1,2,4,5,7,8):
            for e in (-1,1):
                w=e*pow(u,a,d)%d+2*d
                j=5 if a==5 else e*(47 if a in (4,7) else a)
                C=check(u,w)
                assert C[j]%d==0
                hits.add(j)
    assert hits==labels
    print('exact test pairs',count,'all directions through 19^7')


def nbits(m,j):
    if m<400:return polys(3**m,5**m)[j].bit_length()
    # Leading monomials w, w^2, u^2, uw respectively.
    x={1:5,2:9,47:25,8:15,5:25}[abs(j)]
    l,h,r=lead(x,m)
    # Relative error < 2*(3/5)^m < 2^-96.
    a,b=l-(l>>96)-1,h+(h>>96)+1
    assert a.bit_length()==b.bit_length()
    return a.bit_length()+r


def main(paths):
    toy()
    assert 2**97*3**400<5**400
    byk=defaultdict(dict)
    for path in paths:
        with open(path) as f:
            data=csv.reader(f)
            assert next(data)==['k','label','bits','C','Nmod','Rmod']
            count=0
            for line in data:
                k,j,bits,C,N,R=map(int,line)
                assert 2<=k<=21 and j in labels and j not in byk[k]
                m=3**(k-2)
                assert C>0 and 0<=R<P and 0<=N<P
                assert nbits(m,j)==bits
                assert polys(pow(3,m,P),pow(5,m,P))[j]%P==N
                assert polys(pow(3,m,C),pow(5,m,C))[j]%C==0
                X=pow(3,3*m,C)
                Y=pow(25,3*m,C)
                assert (X*X+X+1)%C==0 and (Y*Y+Y+1)%C==0
                if k<=11:
                    u=3**m
                    n=polys(u,5**m)[j]
                    a=u**6+u**3+1
                    assert (a%n)%P==R and gcd(a,n)==C
                for p,l in fk.factorize(C).items():
                    assert p%4==1 and fk.order(9,p)==fk.order(25,p)==9*m
                    assert any(pow(t,9*m,p**(l+1))!=1 for t in (9,25))
                if k<=20:assert C==(109 if (k,j)==(3,47) else 1)
                byk[k][j]=C
                count+=1
        assert count
    for k in range(2,15):assert byk[k].keys()==labels
    assert 47 in byk[18]
    for k,d in sorted(byk.items()):
        assert all(gcd(a,b)==1 for a,b in combinations(d.values(),2))
        if k>14 or prod(d.values())>1:
            print('k',k,'labels',sorted(d),'product',prod(d.values()),'complete',d.keys()==labels)
    print('total',sum(len(d) for d in byk.values()),'PASS')


if __name__=='__main__':
    assert __debug__
    main(sys.argv[1:])
