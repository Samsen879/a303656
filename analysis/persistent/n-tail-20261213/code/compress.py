#!/usr/bin/env python3
"""Replay: python3 -I -B code/compress.py"""
from math import gcd,lcm,isqrt,prod
from pathlib import Path
from fractions import Fraction as F
from collections import Counter,defaultdict
import sys
from functools import cache
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,divisors,fac,fk,inflation,multiplier,fee

ETA=F(5627,5000)

def scope(c,q):
    return int(c.m%q==0)+2*int(c.n%q==0)

def sign(c):
    return (c.h>c.g)-(c.h<c.g)

@cache
def angle(c):
    return max(F(c.H**2,d*e*max(c.h//d,c.g//e)**2) for d in divisors(c.m) for e in divisors(c.n))

def bridge(a,b):
    return min(angle(a),angle(b)) if sign(a)==sign(b) else 1

def trans(a,b):
    return scope(a,3)*scope(b,3)==2

def proposed2(a,b):
    q=a.ell
    if q!=b.ell:return F(0)
    u,v=gcd(a.m,b.m),gcd(a.n,b.n)
    w=F(inflation(lcm(a.r,b.r))*multiplier(q),a.H*b.H)
    if trans(a,b):w*=ETA
    return u*v*w*w*bridge(a,b)

def compare(a,b):
    u,v=gcd(a.m,b.m),gcd(a.n,b.n)
    k=F(inflation(a.r)*inflation(b.r)*multiplier(a.ell),inflation(u*v)*a.H*b.H)
    old4=(u*v*k*k)**2*F(a.H*a.H*b.H*b.H,a.h*a.g*b.h*b.g)
    new2=proposed2(a,b)
    orig=fee(a,b)
    assert orig**2<=new2 and new2**2<=old4
    return int(new2==orig**2),int(new2**2==old4),int(trans(a,b))

def local(q,j):
    # Input t=q^(1/2) enclosed by rational endpoints, affine determinant.
    I=inflation(q);g=1/I
    c=g*q
    x=isqrt(q*10**48)
    t=F(x,10**24)
    b=(ETA if q==3 else 1)*g
    lo=g*t
    hi=g*(t+F(1,10**24))
    assert 1<lo<hi<c and 0<b<=1 and (lo+b-2)*(c-1)>=2*(hi-1)**2
    if q==3:assert (hi+g-2)*(c-1)<2*(lo-1)**2
    cells=[(x,y) for x in range(j+1) for y in range(j+1)]
    # Check general-exponent block extension symbolically in Q[T]/(T^2-q).
    # Integer pair coefficients via two independent substitutions.
    def axis(a):
        return (0,) if not a else (a,a-1)
    tot=0
    for shift in (0,1):
        def mon(n):
            return q**(n//2) if n%2==shift else 0
        def term(i,k):
            return sum((-1)**(a+b+i+k)*mon(a+b) for a in axis(i) for b in axis(k))
        for x,y in cells:
            for r,s in cells:
                u,v=min(x,r),min(y,s)
                it=bool(x+y) and bool(r+s)
                gamma=1 if not it else b if not u+v else g
                lhs=gamma*mon(u+v)
                rhs=gamma*mon(min(u,1)+min(v,1))
                rhs+=g*sum(term(i,k) for i in range(u+1) for k in range(v+1) if max(i,k)>=2)
                assert lhs==rhs
                tot+=int(shift==0)
    # Rational endpoint LDL factorizations, ordered A,C,B,0.
    for a in (lo,hi):
        mat=[[a,a,b,1],[a,c,a,1],[b,a,a,1],[1,1,1,F(1)]]
        while mat:
            assert mat[0][0]>0 and min(mat[0])>=0
            mat=[[y-x[0]*z/mat[0][0] for y,z in zip(x[1:],mat[0][1:])] for x in mat[1:]]
    return tot

def main():
    assert 3*63000**2>(126000-16881)**2
    m=sum(local(q,5) for q in (3,5,7,31,37,101,997))
    print('matrix entries',m)
    groups=defaultdict(Counter)
    for p in fk.primes_upto(24000):
        if fk.is_inert(p):
            a=Cell(*fk.periods(p))
            groups[a.ell][a]+=1
    def tests(groups):
        count=same=equal=tr=relief=0
        for q,A in groups.items():
            for a,x in A.items():
                s,t=a.h//a.m,a.g//a.n
                assert 1<=angle(a)<=F(a.H*a.H,a.h*a.g)
                assert (s==t)==(angle(a)==F(a.H*a.H,a.h*a.g))
                relief+=x*(s!=t)
                for b,y in A.items():
                    c,d,e=compare(a,b)
                    count+=x*y;same+=c*x*y;equal+=d*x*y;tr+=e*x*y
        print('ordered',count,'exact',same,'matched E3',equal,'cross at 3',tr,'s!=t',relief)
    tests(groups)
    tests({7:Counter(Cell(m*s,n*t) for m in (1,3,9,5,15) for n in (1,3,25,5,15)
                     for s in (1,7,49) for t in (1,7,49) if max(s,t)>1)})
if __name__=='__main__':
    assert __debug__
    main()
