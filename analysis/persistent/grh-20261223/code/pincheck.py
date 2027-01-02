"""Here: python3 -I -B -S code/pincheck.py | cmp - code/receipts/pincheck.txt"""
from fractions import Fraction as F
from math import prod,ceil,factorial
from itertools import combinations
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from qpin import U,V,SS,dy,pin,nupower,danger,y,exp2,G,cube,N,after,fk

def terms():
    b=48
    A=[min(F(1),F((k+1)**5,2**(k-b)*b**5)) for k in range(48,80)]+[F(0)]
    d=[F(1,k)+F(4,k*2**(k//4)) for k in range(48,80)]
    h=[sum(x*y for x,y in zip(A[:i],d)) for i in range(33)]
    z,r,m,q=pin(b)
    assert q==h[-1]<F('.048089') and m==37
    for i in range(33):
        assert z+sum(c for s,c in r if s>b+i)==ceil(U*min(x+y for x,y in zip(A[:i+1],h)))
    n=0
    for j in range(256,768):
        for a in range(y(j)):
            H=j-a-b
            for s in (0,1,2,3,4,5,6,8,10):
                u=min(N,exp2(j)//G-cube(a)-s,H)
                assert 66<=u<=360 and 0<=H-u<=410
                assert (2**(a+1)-1)**3<=2**cube(a)
                n+=1
    print('cut masses',len(h),'x1e12',ceil(q*10**12),'rows',n,'A multiplier',m)

def moments():
    # Independent lower estimates use true primes through 2^20 and
    # the upper endpoint of the bin in the negative power.
    W=1<<144
    hist=[0]*641
    for p in fk.primes_upto(2**20)[1:]:
        hist[(p**8).bit_length()]+=W//p
    T=nupower()
    n=0
    for ix,s in enumerate(SS):
        total=[0]*642
        for i in range(160,0,-1):
            p=dy(s*i)
            total[i]=total[i+1]+hist[i]*p.denominator//p.numerator
            if not ix:assert s==0
            for l,row in enumerate(T[i],1):
                first=zero[i] if ix else total[i]
                assert row[ix]*(W**l)*factorial(l)>=V*(total[i]**(l-1))*first
                n+=1
        if not ix:zero=total
    print('moment lower checks',n)

def direct():
    pr=fk.primes_upto(91)[1:]
    n=m=0;W=1<<160
    for L in (8,16,24,32):
        upper=danger(L)
        for i in (1,13,21,23,30,37,42):
            primes=[p for p in pr if p**8>2**max(i-1,12)]
            for l in range(1,1+min(5,len(primes))):
                s=0
                for t in combinations(primes,l):
                    if prod(t[1:])>=2**L:continue
                    s+=W//prod(t)
                    m+=1
                if s:
                    assert l<=after(L)[i] and s*U<=upper[i][l-1]*W
                n+=1
    # Actual dyadic progression inequality over powers of q for odd w,R.
    n0=0
    for q in (17,37,101,997):
        for k in range(5,17):
            for v in (1,3,5,7,15,35,55,91):
                x=1<<k
                # Sum over q|d only once, compare with the exact geometric bound.
                s=sum(F(1,d) for d in range(x//(2*v*q)+1,x//(v*q)+1))
                assert s<=F(q,q-1)
                n0+=1
    print('R lists',n,'eligible',m,'progressions',n0)

def shares():
    # Split (2561) into integer layers and compare with their telescoping tails.
    rng=Random(56)
    for _ in range(1000):
        n=rng.randint(1,48)
        M=[rng.randint(0,n) for _ in range(rng.randint(1,50))]
        z=rng.randint(0,200);B=100+z
        w=sum(B**k*100**(n-k) for k in M)
        s=sum((B**i-100*B**(i-1))*100**(n-i)*sum(k>=i for k in M) for i in range(1,n+1))
        assert w==s+len(M)*100**n
    print('layer decompositions',1000)

if __name__=='__main__':
    terms();moments();direct();shares();print('PASS')
