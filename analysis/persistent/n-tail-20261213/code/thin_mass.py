#!/usr/bin/env python3
"""Here: python3 -I -B -S code/thin_mass.py"""
from fractions import Fraction as F
from math import gcd,isqrt,prod,comb
from pathlib import Path
import sys
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors
from rms_window import log

def constants():
    b=10**8-2
    t=F('1.43')
    u=F('1.002')*t
    assert u<F('1.433') and 1-2*(F('1.1')-1/u)>F(1,6)
    assert t*log(t)>F('.511')
    assert F('.003')+t*log(F('2.001'))<F('.995')
    assert t*log(2)<1 and F('1.00025')*4100>F('1.00025')+4100
    assert F('1.001')*5000-1>F('1.00025')*5000
    assert t*(log(2048)+log(t*b)/2)<3*log(b)
    assert log(b)<19
    assert F('.003')*b>log(4100*300*b)
    assert (b+3)*3<F(1,6)*20*b and 20*log(6)>30
    assert F(2)*F('1.43')*129<400
    assert 100000+F('.07')*(b+1)+2*(b+2)+20-4*b<-b
    assert 100000+F('.07')*(b+1)+6*(b+2)-10*b<-b
    assert 100000+F('.07')*(b+1)+F('.433')*(b+3)+400+log(60000*b)-F('.511')*b < -F('.006')*b
    assert F('.006')*b>400*log(2)+20
    assert (b-128)>log(10*b/F('.099'))
    assert log(3)>1 and log(2)>F('.69')
    assert log(3)*F('.8')>log(2) and log(9)>2
    assert F('1.43')*b>1 and 1+F(5,3)<3
def gaps(st):
    # For small panels, use the exact integers 1+floor(ln l) via intervals.
    V=2
    weights={}
    for p in fk.inert_primes(5,20000):
        m=(p-1)//2
        factors=fac(m)
        for q in factors:
            if q not in weights:
                v=log(q);i=v.l//10**26
                assert v<i+1
                weights[q]=i+1
        s=prod(q**e for q,e in factors.items() if e>1)
        h=prod(q for q in factors if q<=13)
        w={q:F('1.43')*(2 if q<=13 else F('1.002')) for q in factors}
        total=prod(w.values())
        a=sum(prod(w[q]-1 for q in fac(d)) for d in divisors(prod(factors)) if d*d<=m)
        if h**10<=m:
            assert total<=6*a
            st['small radical']+=1
        st['weighted subsets']+=1
        if log(s)>V:continue
        A=F(V)
        for q in sorted(factors):
            if factors[q]>1:continue
            v=weights[q]
            if v>F('1.001')*A:
                L=prod(u**e for u,e in factors.items() if weights[u]<v)
                assert log(L)<A+F(1,10**12)
                assert log(q)>F('1.00025')*log(L)
                assert len(divisors(L))<=2**len(factors)*s
                st['gap']+=1
                break
            A+=v
        else:
            assert log(m)<A+F(1,10**12)
            st['exhausted']+=1
def sieve(st):
    for x in (256,512,1024,2048,4096):
        for d in range(1,isqrt(x)+1,2):
            for z in (5,11,19):
                primes=[p for p in fk.primes_upto(z) if d%p]
                for r in (2,4):
                    E=[e for e in divisors(prod(primes)) if len(fac(e))<=r]
                    s=sum(F((-1)**len(fac(e)),e) for e in E)
                    assert prod(1-F(1,p) for p in primes)<=s
                    row=list(range(x+(1-x)%d,2*x,d))
                    lhs=sum(gcd(n,prod(primes))==1 for n in row)
                    u=sum(sum((-1)**j*comb(t,j) for j in range(r+1)) for n in row
                          for t in [sum(n%p==0 for p in primes)])
                    assert lhs<=u and abs(u-F(x,d)*s)<=len(E)<=z**r
                    st['sieves']+=1
                    st['strict']+=lhs<u
if __name__=='__main__':
    assert __debug__
    constants()
    st=Counter()
    gaps(st)
    sieve(st)
    print(st)
