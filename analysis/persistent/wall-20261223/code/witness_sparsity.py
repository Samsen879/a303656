#!/usr/bin/env python3
"""Replay in wall-20261223: python3 -I -B -S code/witness_sparsity.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
from math import comb,gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from paired import factors, point, line, fk

stat=Counter()


def phi(n):
    return prod(p**(a-1)*(p-1) for p,a in fk.factorize(n).items())


def transform(l,x,y,mode):
    if mode==0:
        return x,y
    if mode==1:
        return (y+2)%l,(x-1)%l
    if mode==2:
        return (y+1)%l,(x+(y+1)**2)%l
    # A deterministic interchange of the two axes at selected blocks.
    if mode==3:
        return (y,x) if l%4==1 else (x,y)
    return (x+1)%l,(y+x*x+2)%l


def crt(d,a,b,mode):
    x=y=0
    for l in fk.factorize(d):
        r=d//l
        c=r*pow(r,-1,l)
        u,v=transform(l,a%l,b%l,mode)
        x+=u*c
        y+=v*c
    return x%d,y%d


def out(p,c,a,b):
    return (pow(3,2*a+c[0],p)+pow(5,2*b+c[1],p))%p


def denominators():
    evidence=Counter()
    peak=(F(),0)
    for D in range(3,96,2):
        if max(fk.factorize(D).values())!=1:
            continue
        S=[s for s in range(1,D) if gcd(s,D)==1]
        ph=phi(D)
        assert ph==len(S)
        labels=factors(point(D))
        direct={s:factors(line(D,s)) for s in S}
        assert all(val<=labels for val in direct.values())
        stat["D"]+=1
        stat["slopes"]+=len(S)
        stat["native eligible"]+=sum(bool(w) for w in direct.values())
        cap=F()
        for p in labels:
            h,g=fk.periods(p)
            d=lcm(h,g)
            assert D%d==0 and d>1 and p>=2*d+1
            cap+=F(1,phi(d))
            evidence[d]=max(evidence[d],sum(lcm(*fk.periods(t))==d for t in labels))
            assert prod(t for t in labels if lcm(*fk.periods(t))==d) <=9**d-1
            for s in S:
                assert (p in direct[s])==(pow(5,D,p)==p-1 and pow(25,s,p)==9%p)
        for c in fk.CLASSES:
            for mode in range(5):
                W=set()
                for p in labels:
                    h,g=fk.periods(p)
                    d=lcm(h,g)
                    X=[]
                    for u in range(d):
                        row=[]
                        for v in range(d):
                            a,b=crt(d,u,v,mode)
                            # The common torus is in the coordinates 2a,2b+1.
                            row.append(out(p,c,a*pow(2,-1,d)%d,(b-1)*pow(2,-1,d)%d))
                        X.append(row)
                    anchor=X[0][0]
                    good=[]
                    for s in S:
                        yes=all(X[a][a*s%d]==anchor for a in range(d))
                        if c==(0,1) and mode==0 and anchor==0:
                            assert yes==(p in direct[s])
                        if yes:
                            good.append(s)
                        stat["arbitrary target trials"]+=1
                    if good:
                        assert len({s%d for s in good})==1
                        assert len(good)*phi(d)==ph
                        if d<D:
                            stat["proper projections"]+=1
                        W.update(good)
                        stat["successes"]+=len(good)
                assert F(len(W),ph)<=cap
                peak=max(peak,(F(len(W),ph),D))
                stat["combined"]+=1
    for d,L in evidence.items():
        assert (2*d+1)**L<9**d
        assert phi(d)*2>=d or len(fk.factorize(d))>=2
    print("nonempty exact periods",len(evidence),"peak transformed",peak)


def exhaustive():
    # Each source line has 3 points. Every pair of different lines has
    # union of size 5. Include every permutation, not just affine changes.
    p=7
    assert fk.periods(p)==(3,3)
    for c in fk.CLASSES:
        table=[out(p,c,x,y) for x,y in product(range(3),repeat=2)]
        assert max(Counter(table).values())<=3
        for w in permutations(table):
            first=w[0]==w[4]==w[8]
            second=w[0]==w[5]==w[7]
            assert not (first and second)
            stat["permutations"]+=1
            stat["permutation successes"]+=first+second


def tails():
    # Exact binomial checks of the 2M theta cutoff used for the common maps.
    for M in (500,1000,2000):
        for b in (4,8,16,32):
            lim=2*M//b
            total=sum(comb(M,j)*(b-1)**(M-j) for j in range(lim+1,M+1))
            # Even (5/7)^(M/b) works in these tests. Raise to b to avoid roots.
            assert total**b*7**M <= b**(M*b)*5**M
            stat["tails"]+=1
    for v in (F(1,1000),F(1,10**4),F(1,10**6)):
        assert 7*v < F(1,2)
        assert F(5,2)-F(1,5)+8*F(1,120)==F(71,30)
        assert F(9,4)<F(71,30) and F(23,10)<F(71,30)
        assert (F(1,2)+F(23,10)*v)*(1-3*v)>F(1,2)+F(3,4)*v


if __name__=="__main__":
    denominators()
    exhaustive()
    tails()
    print(dict(stat),"PASS")
