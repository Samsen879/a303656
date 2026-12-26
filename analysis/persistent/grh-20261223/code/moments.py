#!/usr/bin/env python3
"""Here: python3 -I -B -S code/moments.py"""
from fractions import Fraction as F
from itertools import accumulate
from math import ceil, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'n-tail-20261213'/'code'))
from energy import fac,fk,divisors

# Elementary rational certificates for all the numerical constants.
def expbounds(x,n=100):
    if x<0:
        a,b=expbounds(-x,n)
        return 1/b,1/a
    t=F(1);v=t
    assert x<n
    for i in range(1,n+1):
        t=t*x/i;v+=t
    return v,v+t*x/(n+1-x)

def einbounds(x,n=100):
    t=F(1);v=F(0)
    for i in range(1,n+1):
        t=t*x/i;v+=t/i
    return v,v+t*x/(n+1-x)/(n+1)

def logbounds(x,n=32):
    if x<1:
        a,b=logbounds(1/F(x),n)
        return -b,-a
    p=F(x)
    k=(p.numerator//p.denominator).bit_length()-1
    def pair(a):
        t=(a-1)/(a+1)
        s=2*sum(t**(2*i+1)/(2*i+1) for i in range(n))
        return s,s+2*t**(2*n+1)/(2*n+1)/(1-t*t)
    a,b=pair(p/2**k)
    c,d=pair(F(2))
    return k*c+a,k*d+b

# eta, b, beta, lower s, lower V, C in Xi<=exp(C) P^(2b-1).
rows=[
    (F(1,4),F(3),F(17,5),F(1,2),512,100),
    (F(1,5),F(5,2),F(15,4),F(3,10),1024,100),
    (F(3,20),F(5,2),F(53,10),F(3,10),5000,250),
    (F(1,10),F(9,4),F(37,5),F(1,6),55000,1000),
    (F(1,20),F(17,8),F(29,2),F(1,12),200000000,550000),
]
def constants():
    for eta,b,beta,s,V,C in rows:
        logb=logbounds(b)[1]
        gap=eta*beta-(1-eta)*logb
        assert gap>0
        assert b**s.denominator>=2**(s.denominator+s.numerator)
        assert 16*expbounds(beta)[1] <=5*V*eta
        # 1/(1-e^-gap) <= 1+1/gap. Round the argument to tame denominators.
        h=ceil(1+1/gap)
        a=ceil(2/eta)*logb
        z=2*logb+logbounds(h)[1]+beta+F(8,5)*b*(1+einbounds(beta)[1])
        upper=logbounds(F(4*(V+1),V))[1]+9*b+max(a,z)
        print(eta,b,beta,'rho>',float(gap),'V>=',V,'log constant <',float(upper),'bound',C)
        assert upper<C

def sf(n):
    return prod(fac(n))

def J(n):
    return prod(p**(e//2) for p,e in fac(n).items())

def tau(n):
    return prod(e+1 for e in fac(n).values())

def prefix(n,j,r): # X=2^j, eta=1/r
    ps=sorted(fac(n));d=1
    for i,l in enumerate(ps):
        if (d*l)**r>2**j:
            m=0
            while l**(m+1)<=2**j:m+=1
            if m<2*r:
                assert len(ps)-i<=2*r
                return 1
            assert d**(r*m)>2**(j*(m-r))
            assert len(ps)-i-1<=F(r-1,r)*(m+1)
            assert all(t**m<=2**j for t in ps[:i])
            return 2
        d*=l
    assert sf(n)==d
    return 0

def tests():
    for l,k in zip((3,5,7,11,13),(3,2,1,1,1)):
        assert (k+2)**4<=l*(k+1)**4 and k**4*l<=(k+1)**4
    assert 96**4<4**4*3**3*5**2*7*11*13
    bins=[0]*3
    for n in range(1,60000,2):
        assert tau(n)**4<=(4*2**len(fac(n)))**4*J(n)
        for r in (4,5,10,20):
            bins[prefix(n,n.bit_length(),r)]+=1
    for n in accumulate(fk.primes_upto(1024)[1:100],lambda u,v:u*v):
        # Prefix products built from known distinct factors; avoid refactoring huge n.
        ps=[p for p in fk.primes_upto(1024) if n%p==0]
        j=n.bit_length()
        for r in (4,5,10,20):
            d=1
            for i,l in enumerate(ps):
                if (d*l)**r>2**j:
                    m=0
                    while l**(m+1)<=2**j:m+=1
                    if m>=2*r:
                        assert d**(r*m)>2**(j*(m-r))
                        assert len(ps)-i-1<=F(r-1,r)*(m+1)
                        bins[2]+=1
                    break
                d*=l
    print('square factor inequality 30000, prefix branches',bins)
    assert min(bins)>0

def real():
    n=weighted=repeats=0
    for p in fk.inert_primes(7,2**18):
        M=p//2;h,g=fk.periods(p);a=M//max(h,g);N=M//a
        assert 2**len(fac(M))<=2**(len(fac(a))+len(fac(N)))
        for d in divisors(N):
            assert pow(9 if h>=g else 25,M//a,p)==1 and M%(a*d)==0
            weighted+=1
        for T in (3,13,100):
            N0=prod(l**e for l,e in fac(N).items() if l<=T)
            assert tau(M)<=tau(a)*tau(N0)*tau(N//N0)
            y=T
            if J(a)*J(N0)>=y:
                v=1
                for l,e in sorted(fac(J(N0)).items()):
                    for _ in range(e):
                        if v*J(a)<y:v*=l
                assert v*J(a)>=y and v<=y*T and N%(v*v)==0
                repeats+=1
        n+=1
    print('fibrekit labels',n,'index constraints',weighted,'square divisors',repeats)

if __name__=='__main__':
    constants();tests();real()
