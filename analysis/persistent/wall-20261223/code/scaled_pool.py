#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/scaled_pool.py"""
from fractions import Fraction as F
from collections import Counter
from math import gcd, lcm, prod, comb, factorial
from itertools import combinations, product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from targets import fk,iroot


def constants():
    assert F(1,9)+F(11,5)**13/factorial(13)<F(112,1000)
    assert sum(F(11,5)**i/factorial(i) for i in range(11))>9
    assert sum(F(101,1000)**i/factorial(i) for i in range(7))*F(453,1000) > F(1,2)+F(2,120000)
    assert 1-F(213,240)>F(1,10)
    for v in [F(1,1000),F(1,1001),F(1,12345),F(1,10**8),F(13,25001)]:
        u=v/12
        delta=v/120
        k=-(-v.denominator//v.numerator)
        a=(F(1,2)-3*delta/2-9*v/10)/k
        assert u<a<a+delta/(100*k)<85*v/100
        assert 9*v<F(1,2)
        for i in range(100):
            x=u+i*(v-u)/100
            b=(F(1,2)-F(21,10)*v)/x
            n=-(-b.numerator//b.denominator)
            assert n<=1/u
            q=F(1,2)-3*delta/2-n*x
            assert F(105,100)*v<q-delta/8<q+delta/8<F(215,100)*v
        assert 2*delta+8*delta==u
        assert 1-2*delta+3*delta/8==1-13*delta/8
    print("pool and exponent check PASS")


def polynomial():
    P=fk.primes_upto(67)[3:19]
    z=[F(0)]*(len(P)+1)
    z[0]=F(1)
    for p in P:
        for i in range(len(P),0,-1):
            z[i]+=z[i-1]/p
    def w(k):
        return sum((-1)**j*comb(k,j) for j in range(13))
    for k in range(501):
        assert w(k)==(comb(k-1,12) if k else 1)
    C=Counter()
    for pr in P:
        old=C.copy()
        if not old:
            old[0]=1
        C=Counter()
        for k,m in old.items():
            C[k]+=(pr-1)*m
            C[k+1]+=m
    exact=sum(m*w(k) for k,m in C.items())/F(prod(P))
    assert exact==sum((-1)**j*z[j] for j in range(13))
    assert exact>=F(C[0],prod(P))
    print("polynomial",len(P),exact,"excess",exact-F(C[0],prod(P)))


def directions(p,D):
    # One of +/-W is enough. D/gcd(D,det) is a lower bound for each pair.
    directions=[(i,j) for i,j in product(range(-3,4),repeat=2) if (i,j)>(0,0)]
    for i,j in directions:
        if fk.order(pow(9,i,p)*pow(25,j,p)%p,p)**2<=p:
            return False
    for det in range(1,19):
        if (D//gcd(D,det))**3<=p*p:
            return False
    return True


def demo(k,limit):
    X=1<<k
    beta=iroot(X**453,1000)
    pool=fk.primes_upto(43)[3:]
    pos={p:1<<j for j,p in enumerate(pool)}
    A,R={},{}
    count=Counter()
    for p in fk.primes_upto(2*X):
        if p<=X or p%60!=47:
            continue
        ff=fk.factorize((p-1)//2)
        if max(ff)>beta or max(ff.values())>1:
            continue
        count["base"]+=1
        h,g=fk.periods(p)
        if not directions(p,lcm(h,g)):
            continue
        count["protected"]+=1
        for x,y,q in combinations(sorted(ff),3):
            D=x*y*q
            if q<37 or q>257 or D*D<=p or D*D>limit**2*X:
                continue
            for l,t in [(x,y),(y,x)]:
                if t>31 or l>43 or (q*l)**2>=X:
                    continue
                if q in pos:
                    A.setdefault(p,set()).add(pos[t]|pos[q]|pos[l])
                else:
                    R.setdefault(p,set()).add(pos[l])
    best=min((max(a,b),E,a,b) for E in range(1<<len(pool))
             for a in [sum(any(not (m&E) for m in row) for row in A.values())]
             for b in [sum(any(m&E for m in row) for row in R.values())])
    print(k,limit,dict(count),"two classes",len(A),len(R),"worst",best,
          "E",[l for l in pool if pos[l]&best[1]],flush=True)
    return best[0]


if __name__=="__main__":
    constants()
    polynomial()
    assert demo(22,4)==0
    assert demo(22,12)>0
