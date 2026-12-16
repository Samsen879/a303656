#!/usr/bin/env python3
"""After EFFECTIVE.md: python3 -I -B code/head3.py (uses code/receipts/gap32.txt)"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import ceil
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from energy import fk
from log_gap import log_int
from gap_sum import S,K,c,root

DENS={1:F(139,1000),2:F(177,1000),3:F(200,1000),4:F(202,1000)}


def signed_bases(p):
    h,g=fk.periods(p)
    assert fk.top_prime(p)==3 and pow(-3,h,p)==1
    y=5 if pow(5,g,p)==1 else -5
    assert pow(y,g,p)==1
    for c1,c2 in fk.CLASSES:
        for a in (0,1,2,h-1):
            assert (-1)**c1*pow(-3,2*a+c1,p)%p==3**c1*pow(9,a,p)%p
        for b in (0,1,2,g-1):
            assert (y//5)**c2*pow(y,2*b+c2,p)%p==5**c2*pow(25,b,p)%p
    return h,g,-3,y


def allowed_y(g,y,p,m):
    return {pow(y,3**m*i,p) for i in range(1,max(2,g//3**m)) if i%3}


def small():
    # All possible twisted signs and all targets, keeping the *whole* allowed B support.
    for m in range(1,5):
        for p in (7,19):
            h,g,x,y=signed_bases(p)
            Y=allowed_y(g,y,p,m)
            for sign in (-1,1):
                for d in ([0] if p==7 else [1,2]):
                    A=[1,2] if p==7 else list(range(d,9,3))
                    hits=Counter((pow(x,a,p)+sign*v)%p for a in A for v in Y)
                    assert max(hits.values())==1
        losses=[]
        old=F(2,9)
        for p in (163,487,1459,39367):
            h,g,x,y=signed_bases(p)
            Y=allowed_y(g,y,p,m)
            maximum=0
            for d in (1,2):
                for kept in combinations(range(d,9,3),2):
                    A=[pow(x,j,p) for k in kept for j in range(k,h,9)]
                    assert len(A)==2*h//9
                    for s in (-1,1):
                        hits=Counter((a+s*b)%p for a in A for b in Y)
                        maximum=max(maximum,max(hits.values()))
            losses.append(maximum)
            old-=F(maximum,h)
        print("m, projections, A density, rational lower",m,losses,old,DENS[m])
        assert old>DENS[m]
    # h=3^i, g=3^j, i or j full: the last two known primes charge at most by row.
    assert [signed_bases(p)[:2] for p in (86093443,258280327)]==[(3**16,3**16),(3**15,3**17)]
    return (F(1,3**15)+F(1,3**16))/min(DENS.values())


def stepanov():
    # Exact all labels for membership in two cosets, on both sides of p=2T^2.
    p=39367
    assert all(p%d for d in range(2,199))
    b0=9
    H=fk.order(b0,p)
    assert H==19683
    for a,b in [(729,2187),(2187,2187),(243,6561),(729,6561)]:
        assert (a*b)>=100**3
        for s in (-1,1):
            A=[pow(b0,H//a*i,p) for i in range(a)]
            B=[s*pow(b0,H//b*i,p)%p for i in range(b)]
            assert len(set(A))==a and len(set(B))==b
            counts=[0]*p
            for x in A:
                for y in B:counts[(x+y)%p]+=1
            n=max(counts[1:])
            if p**3>=8*(a*b)**2:
                assert (10*n)**3<=31**3*a*b
            else:
                assert n*p<=13*a*b
            print("cosets",a,b,s,"zero",counts[0],"nonzero max",n)
    # The actual polynomial size tests near the limiting T.
    for n in range(100,1001):
        T=F(n)
        assert (T/2-1)*F(9,4)>T and F(1,2)+3*T<F(31,10)*(T-1)
    assert (F(13,1)*5/31)**3>9


def remote(path):
    # Reading the height and error bit bounds from the successful integer witness run.
    lines=path.read_text().splitlines()
    assert len(lines)==33
    l2=log_int(2,50)[0]
    l3=log_int(3,50)[1]
    A=287
    first=0
    for row in lines[1:]:
        d,m,n,z,r,s=map(int,row.split())
        assert d==min((A-50)//2,S)
        assert (m-1)*l2>(d+8)*l3 and z*l2>(d+10)*l3
        if A>=1247:
            if not first: assert A==1247
            first+=c*root(F(d,A*(A+d)))
        A+=d
    assert 2*386*512*9<3**20 and 2*512*9<3**10 and 512*9<3**8
    assert A==101521867 and K<2**47*A
    assert F(73,64)**2/2<F(3,4) and K>2**40
    middle=c*(33+F(S,A))*root(F(1,S))
    last=768*root(root(F(1,K)))
    bound=(9*(first+middle+last)+F(1,2*1247**2))*F(250,491)
    assert bound<F(785,1000)
    return bound


def prefix():
    amount=0
    for i in range(16,1248):
        d=0
        while 2*3**d<3*i:d+=1
        # upper log-price bound for Phi_{3^i}(-3) and tangent t=1/(3i).
        amount+=(F(2,3)+F(1,3*i))/(i+max(i,20)-d)
    assert amount<F(1515,1000)
    return amount


def main():
    stepanov()
    known=small()
    assert known<F(1,10**6)
    z0,z1=prefix(),remote(here/"receipts"/"gap32.txt")
    zero=F(3,8)*(z0+z1)
    x=F(69337,10**5)
    assert x**3>F(1,3)
    # round up 3^(2/3)
    y=F(20801,10000)
    assert y**3>9
    coeff=sum(F(31,10)*y**(m+1)/(2*t) for m,t in DENS.items())/4
    prime=sum(F(13,1)/(2*t) for t in DENS.values())/4
    assert coeff<143 and prime<38
    extra=F(0)
    for k in range(20,100):
        for i,j in [(k,u) for u in range(1,k)]+[(u,k) for u in range(1,k+1)]:
            cost=143*x**(2*(i+j))
            if i>=16:cost=max(F(0),cost-F(3,8*3**i))
            extra+=min(2*3**(i-1),2*3**j)*cost/k
    high=143*(F(2,3)+2*x)/(1-x)*x**100/(100*(1-x))
    # sum_{k>=20} (1+1.1k)/(2*3^k)
    inverse=38*F(3,2)*(1+F(11,10)*(20+F(1,2)))/(2*3**20)
    assert inverse<F(1,10**6) and high<F(1,10**12)
    total=zero+extra+high+inverse+known
    assert all(isinstance(n,F) for n in (z0,z1,zero,extra,high,inverse,known,total))
    print("prefix,remote,base,excess,high,1/p,known,total upward x10^12",
          *[ceil(x*10**12) for x in (z0,z1,zero,extra,high,inverse,known,total)])
    assert extra<F(222,10000) and total<F(885,1000)
    ratio=max(F(3*3**m,8)/d for m,d in DENS.items())
    print("chart density, survivor ratio, Haar lower x10^9",
          ratio,ceil(ratio/(1-total)),int((1-total)/ratio*10**9))
    assert ratio<151 and (1-total)>F(115,1000) and ratio/(1-total)<1314


if __name__=="__main__":
    assert __debug__
    main()
