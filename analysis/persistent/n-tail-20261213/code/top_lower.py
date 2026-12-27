#!/usr/bin/env python3
"""Here: python3 -I -B -S code/top_lower.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import prod,log,exp,log2,ceil
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import divisors

def likelihood():
    # An exact independent rare-event calculation, including all repeated draws.
    n=0
    for L in ((7,11,13),(31,37,41,43),(31,41,43,47,53,61)):
        for T in (F(3,2),F(2),F(4)):
            w=[2*T*(l-1)/(l*(l-2)) for l in L]
            lam=sum(w)
            for k in range(1,len(w)+1):
                prob=sum(prod(w[i] if i in S else 1 for i in range(len(w))) for S in combinations(range(len(w)),k))/prod(1+y for y in w)
                seq=F(0)
                for run in product(range(len(w)),repeat=k):
                    if len(set(run))==k:
                        seq+=prod(w[i] for i in run)/lam**k
                fact=prod(range(1,k+1))
                assert prob==seq*lam**k/fact/prod(1+y for y in w)
                assert seq>=1-F(k*(k-1),2)*max(w)/lam
                n+=1
    print('tilted Bernoulli grids',n)

def path():
    # Tests normalized by x = exp(a), so huge primitive periods are not materialized.
    checks=0
    for a in (1000.,2000.,10000.,10**6,10**9):
        assert .3/(3*a*a)>2*exp(-.04*a)
        assert .25*a-log(6*a)-12/(6*a)>.21*a
        assert 8*a>4*a+2+log2(4*a)
        assert 32*(a-3*log(a))-19*a>12*a
        assert 1+.06*2*exp(1)*100<35
        assert .05*a+log(2)<.06*a*(1-exp(-.05*a)/2)
        for i in range(1,900):
            # log(x/y) = b,  y >= x^.95 / 2, normalized d/x=1-exp(-b).
            b=i*(.05*a+log(2))/900
            assert b/(1-exp(-b))<.06*a
            assert 2*exp(1)*b/a<.33*(1-exp(-b))
            checks+=1
    print('suffix checks',checks)

def mask():
    count=shape=0
    for l in (5,7,11,13,17,19,23,29,31,37,41,61,71):
        X=list(range(2,(l-1)//2+2));m=len(X)
        for n in range(1,m+1):
            points={(a,a*h%l) for a in range(l) for h in X[:n]}
            assert len(points)==1+n*(l-1)
            bad=F(len(points),l**2)
            assert bad<F(1,2)
            hit=sum(F(1,l*l)/(1-bad) for i in range(l) if (i,i) not in points)
            assert hit==F(l-1,l*l)/(1-bad)
            ratio=hit*l/2
            assert 1>=ratio>=1-F(3,l)-F(2*(m-n),l)
            count+=1
        # distribution of distinct slopes after independent random assignments
        dist={0:F(1)}
        for k in range(1,ceil(l*log(l))+1):
            tmp=Counter()
            for n,w in dist.items():
                tmp[n]+=w*F(n,m)
                tmp[n+1]+=w*F(m-n,m)
            dist={n:w for n,w in tmp.items() if w}
            assert sum(dist.values())==1
            assert sum((m-n)*w for n,w in dist.items())==m*(1-F(1,m))**k
            shape+=1
        assert sum(F(l-1,l*l)/(1-F(1+n*(l-1),l*l))*w for n,w in dist.items())>=F(2,l)*(1-F(4,l))
    print('slope-subsets, occupancy steps',count,shape)

def nested():
    # Every section of two small prime-power histories.
    ns=0
    for l,e,r,f in ((3,2,5,1),(5,1,7,2),(3,3,7,1)):
        N=l**e*r**f;div=divisors(N)
        from math import gcd
        for i in range(N):
            for j in range(N):
                h=gcd(i-j,N)
                available=[k for k in div if (i-j)%k==0]
                assert len(available)==len(divisors(h))
                ns+=1
    print('full low sections',ns)

if __name__=='__main__':
    likelihood();path();mask();nested()
