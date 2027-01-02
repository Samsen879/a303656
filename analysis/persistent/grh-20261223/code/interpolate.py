"""Here: python3 -I -B -S code/interpolate.py"""
from collections import Counter
from fractions import Fraction as F
from math import prod
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fac,fk,tau,divisors,logbounds
from long import loghi

def check():
    c=F(1682,1000); C=2*c
    assert F(168,100)**4 < 8 < c**4
    L=100000; t=F(2614,1000)
    assert 2*c-F(3,4)==t and F(261,100)>F(100,39)
    assert (1/t-F(19,50))*L>160+6*loghi(L) and (1/t-F(19,50))*L>6
    for a,b,k in ((F(38,100),2*10**11,1),(F(61,100),10**6,0),
                  (F(38,100),4*10**15,2),(F(61,100),128000*10**8,1)):
        assert a*L>loghi(b)+k*loghi(L) and a*L>k
    assert logbounds(2)[0]*300>201+2 and logbounds(2)[0]*64>41+2
    assert loghi(16**2*64*300)<25
    assert 1+2*(4+loghi(2))+(c-1)*(4+loghi(65))+4<40
    assert 3+3*(4+loghi(2))+c*(4+loghi(65))<50
    assert loghi(2**13)+25+40+50<140
    assert loghi(6)+(C-2)*(4+loghi(65))<20
    assert loghi(48)+25+20<60
    assert loghi(28)+F(3,4)*140+F(1,4)*60<140
    assert 140+6*loghi(2*10**7)-160*F(261,100)<-160
    assert 6-6*F(261,100)<-9
    assert 160>61*loghi(10) and 4*(L-1)>62*loghi(10)
    print('Logarithmic endpoints and all numerical budgets PASS')

def support():
    # Check all subsets of the sampled supports and weights in the b=c-1 basis.
    primes=fk.primes_upto(53)[1:]
    rng=Random(20261226)
    counts=Counter()
    for _ in range(500):
        a=[p for p in primes if rng.randrange(3)==0]
        small=[p for p in a if p<=7]
        large=[p for p in a if p>23]
        if not large:
            counts['no large']+=1
            continue
        s=max(large)
        mid=[p for p in a if 7<p<s]
        D=prod(mid)
        def visit(k,d,wt):
            if k==len(mid):
                counts['divisors']+=1
                return wt if d*d<=D else F(0)
            l=mid[k]
            return visit(k+1,d,wt)+visit(k+1,d*l,wt*(x if l<=23 else 1))
        for x in (F(0),F(1,5),F(68,100),F(682,1000),F(1)):
            g=prod(1+(x if p<=23 else 1) for p in mid)
            assert 2*visit(0,1,F(1))>=g
        counts['removed a large prime']+=1
        # If d is kept, d^2 <= product(small)^2 * D.
        assert prod(small)**2*D*s==prod(a)*prod(small)
    print('Complementary divisor tests',counts)

    # Cardinality check with equal biased coordinates,
    # with 0..k of them selected, is dominated by a uniform subset.
    # Enumerate cardinality distributions as an extra check.
    from math import comb
    for k in range(1,65):
        for x in (F(1,3),F(41,100),F(1,2)):
            h=F(0);b=F(0)
            for i in range(k+1):
                h+=comb(k,i)*x**i*(1-x)**(k-i)
                b+=F(comb(k,i),2**k)
                assert h>=b
            assert h==b==1

def weighted():
    # Fourth powers of c=8^(1/4) can be compared with integers.
    def weight(n,tag):
        z=1;e=0
        for p in fac(n):
            if p<=7:z*=3 if tag=='C' else 1
            elif p<=47:
                e+=1
                if tag=='H':z*=2
            else:z*=2
        return z,e
    hits=0
    for p in fk.inert_primes(7,2**18):
        h,g=fk.periods(p)
        f=min(h,g);H=max(h,g);M=p//2;B=M//f
        t=sum(p>7 for p in fac(B))
        assert t<=6
        if any(7<p<=47 for p in fac(B)):continue
        a,r=weight(M,'C');b,s=weight(f,'H')
        u=2**len(fac(M))
        assert u**16<=3**16*a**12*b**4*8**(3*r+s)
        assert min(1,F(H**4,f**8))<=F(H**3,f**6)
        hits+=1
    print('Actual weight checks',hits)
    # Height convolution in (41) for a rational parameter 2c=3.364.
    b=F(3364,1000)
    for m in range(1,9000,2):
        G=prod(1 if p<=7 else b if p<=47 else 2 for p in fac(m))
        rhs=sum((b-2)**len(fac(d))*tau(m//d) for d in divisors(m)
                if all(p<=47 and v==1 for p,v in fac(d).items()))
        assert G<=rhs
    print('4500 convolution checks PASS')
if __name__=='__main__':check();support();weighted()
