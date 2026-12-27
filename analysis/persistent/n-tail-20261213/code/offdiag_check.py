#!/usr/bin/env python3
"""Replay: python3 -I -B -S code/offdiag_check.py code/receipts/offdiag15.csv [per-label CSV files]"""
import csv,sys
from collections import defaultdict
from itertools import combinations,product
from math import gcd,prod
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from bezout_check import lead
from energy import fk

P=1000000007
labels={0,-3,3,-6,6}

def polys(u,w):
    return {0:u**3-1,-3:w-1,3:w+1,-6:w*w-w+1,6:w*w+w+1}

def test():
    def check(u,w):
        N=polys(u,w)
        A=u**6+u**3+1; F=w**12+w**6+1
        C={j:gcd(N[j],A if j else F) for j in labels}
        assert prod(C.values())==gcd(A,w**6-1)*gcd(u**3-1,F)
        assert all(gcd(a,b)==1 for a,b in combinations(C.values(),2))
        assert gcd(u**3+1,F)*C[0]==gcd(u**6-1,F)
        assert prod(C[j] for j in labels if j)*gcd(A,F)==gcd(A,w**18-1)
        return C
    num=0
    for u,w in product(range(3,451,3),range(3,301,2)):
        check(u,w)
        num+=1
    for l in (1,2,3,5,7):
        p=19;d=p**l
        root=pow(4,19**(l-1),d)
        assert pow(root,9,d)==1 and pow(root,3,p)!=1
        u=root+(-root*pow(d,-1,3)%3)*d
        for j,w in ((-3,1),(3,-1),(-6,-root**3),(6,root**3)):
            w=w%d+2*d
            C=check(u,w)
            assert C[j]%d==0
            num+=1
        C=check(3*pow(3,-1,d)+3*d,root+2*d)
        assert C[0]%d==0
        num+=1
    print("exact off-diagonal identities",num)

def bits(k,j):
    m=3**(k-2)
    if m<400:return polys(3**m,5**m)[j].bit_length()
    q=27 if j==0 else (5 if abs(j)==3 else 25)
    # Relative error at most 2/5^m.
    assert 2**97<5**400
    a,b,r=lead(q,m)
    a-=1+(a>>96);b+=1+(b>>96)
    assert a.bit_length()==b.bit_length()
    return r+a.bit_length()

def verify(paths):
    D=defaultdict(dict)
    for name in paths:
        with open(name) as f:
            rows=csv.reader(f)
            assert next(rows)==['k','label','bits','C','Nmod','Rmod']
            n=0
            for row in rows:
                k,j,length,c,Q,R=map(int,row)
                n+=1
                assert j in labels and j not in D[k] and 2<=k<=21
                assert c>=1 and 0<=R<P and 0<=Q<P and bits(k,j)==length
                m=3**(k-2)
                assert polys(pow(3,m,P),pow(5,m,P))[j]%P==Q
                assert polys(pow(3,m,c),pow(5,m,c))[j]%c==0
                x=pow(3 if j else 25,3*m,c)
                assert (x*x+x+1)%c==0
                if k<=11:
                    N=polys(3**m,5**m)[j]
                    x=(3 if j else 25)**(3*m)
                    y=x*x+x+1
                    assert (y%N)%P==R and gcd(y,N)==c
                if k<=20:
                    assert c==(57395629 if (k,j)==(15,0) else 1)
                for p in fk.factorize(c):
                    assert p%4==1
                    h,g=fk.periods(p)
                    if j:assert h==9*m and 3*m%g==0
                    else:assert g==9*m and 3*m%h==0
                D[k][j]=c
            assert n
    for k in range(2,16):assert D[k].keys()==labels
    for k,d in sorted(D.items()):
        assert all(gcd(a,b)==1 for a,b in combinations(d.values(),2))
        if k>=15 or prod(d.values())>1:print(k,sorted(d),prod(d.values()),d.keys()==labels)
    print("total",sum(map(len,D.values())),"PASS")

if __name__=="__main__":
    assert __debug__
    test()
    verify(sys.argv[1:])
