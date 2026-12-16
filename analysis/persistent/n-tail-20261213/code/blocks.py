#!/usr/bin/env python3
"""Here: python3 -I -B code/blocks.py .work/gap17.txt"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import gcd,prod,comb,lcm,ceil
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
sys.path.insert(0,str(here))
from energy import fac,fk,divisors
from gap_sum import root,c,factor


def tower(path):
    rows=Path(path).read_text().splitlines()
    all_rows=(here/'receipts'/'gap32.txt').read_text().splitlines()
    assert len(rows)==18 and rows==all_rows[:18]
    A=287
    v=0
    f=F(453,128)*(root(F(3))+root(F(2)))
    assert 1200*512**2<3**18
    assert f/factor<F(5671,1000)
    for row in all_rows[1:]:
        D=min((A-50)//2,2**25)
        assert int(row.split()[0])==D
        v+=c*root(F(D,A*(A+D)))
        A+=D
        if A in (232872,101521867):
            t=(v+f*root(F(1,A-19))+F(1,2*287**2))/factor
            print("after",A,"mass, internal incl. 1..20 up x1e12",ceil(10**12*t),ceil(10**12*F(4,3)*(t+F(4,129140163))**2))
            assert t<(F(178884,10**6) if A==232872 else F(173303,10**6))
    assert A==101521867
    for A in (287,1000,321637,10**6,10**9,10**50):
        start=A
        for j in range(20):
            D=(A-18)//2
            assert 2*D+18<=A and A-19>=(start-19)*F(3,2)**j
            assert 3*D<=A+D
            A+=D
    print("square-block constants PASS")


def primitive(d):
    pairs=Counter()
    for a in range(d):
        for b in range(d):
            if gcd(a,b,d)==1:pairs[a,b]=1
    return pairs


def directions():
    bins=defaultdict(list)
    for p in fk.inert_primes(7,50000):
        h,g=fk.periods(p)
        D=lcm(h,g)
        bins[D].append(p)
    cnt=dup=0
    example=None
    # Literal primitive Haar computation of projections. The high digits
    # need not be coprime to d. The projected image is tested by brute force
    # enumeration as well if the whole orbit is small enough.
    for D,ps in bins.items():
        if D>500 and len(ps)==1:continue
        for d in divisors(D):
            if d>45:continue
            N=Counter()
            W=D//d
            primitive_pairs=primitive(d)
            j=prod((F(p+1,p) for p in fac(d)),start=F(d))
            assert j.denominator==1
            trace=Counter()
            for p in ps:
                ok=tuple((a,b) for a,b in primitive_pairs if pow(9,a*W,p)==pow(25,b*W,p))
                assert len(ok)*j==len(primitive_pairs)
                N[ok]+=1
                trace.update(ok)
                if D<=150:
                    T=Counter((a%d,b%d) for a in range(D) for b in range(D)
                              if gcd(a,b,d)==1 and pow(9,a,p)==pow(25,b,p))
                    assert T==Counter({v:W for v in ok})
            e=F(sum(t*t for t in trace.values()),W*W*len(primitive_pairs))
            assert e==F(sum(t*t for t in N.values()),W*W)/j
            assert e<=F(d*sum(t*t for t in N.values()),D*D)
            if len(N)>1:
                dup+=1
                if example is None:example=(D,d,ps,list(N.values()))
            cnt+=1
    assert dup
    print("projective bins, multiple angles and example",cnt,dup,example)


def scale():
    assert 1200*84**2<3**15
    assert 3**8>4*64
    for M in (2,3,4,7,12):
        for s in (1,2,3,7,10,64):
            K=(16*M*s)**2
            assert 8*s*int(K**.5)==K//(2*M) and K>=64
            assert (2*K+1)*4<=12*K
            if M==4:assert comb(49*s,s)<=147**s
    for s in range(1,21):
        K=max(2**20,147**s)
        assert K>=(64*s)**2
    assert 147**3>=(64*3)**2
    print("simplex constants PASS")


def layout():
    # Work in base 3 with an integer test for floor(log_3 q^a / step).
    # Sample up to three divisors, even though the proof chooses
    # one for each D. All budgets below use exact rational arithmetic.
    s,M=2,4
    ql=[3,5]
    K=6*M*s*ceil(F((16*M*s)**2,6*M*s))
    data=defaultdict(list)
    # Sparse large exponents to test rounding at simplex boundaries.
    for a in [0,1,319,378,1000,K//4,K//3,K//2,3*K//4,K,2*K-1]:
        for b in [0,1,2,321,1000,4200,6700,9700,12200,14900]:
            D=3**a*5**b
            if not (3**K<=D<3**(2*K)):continue
            for i,j in [(0,0),(min(a,3),min(b,5)),(a//4,b//4)]:
                d=3**i*5**j
                assert d**4<=D
                ks=[]
                for q,t in zip(ql,[a-i,b-j]):
                    lo,hi=0,12*M*s
                    w=q**t
                    while lo+1<hi:
                        u=(lo+hi)//2
                        if 3**((K//(6*M*s))*u)<=w:lo=u
                        else:hi=u
                    ks.append(lo)
                assert sum(ks)<12*M*s
                data[tuple(ks)].append((D,d,a-i,b-j))
    total=0
    for group in data.values():
        L=3**min(t for D,d,t,u in group)*5**min(u for D,d,t,u in group)
        for D,d,t,u in group:
            assert D%(L*d)==0
            R=D//(L*d)
            assert R**(6*M)<3**K and d**4<=D
            assert L>=1200*84**2*(4*K)**s*d*d*R*R
            total+=1
    print("large boxes checked",len(data),total)


if __name__=="__main__":
    assert __debug__
    tower(sys.argv[1]);directions();scale();layout()
