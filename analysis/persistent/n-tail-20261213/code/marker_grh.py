#!/usr/bin/env python3
"""Here: python3 -I -B -S code/marker_grh.py"""
from collections import Counter
from fractions import Fraction as F
from math import lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,divisors,fac,fk
from weighted import phi0

def scales():
    # v=floor(log2 V), k=floor(log2 j / 32), 32k-1<=v<=32k+31
    for k in range(256,8000):
        v=32*k-1
        assert (4*k+8)*100<13*v
        assert 2**(v//100)>v+2
        assert 2**(v//20)>4000*k
        assert 2**(v//5)>16*k
        assert 2**(v//4)>4*18*9
        assert 2**(v//10)>10**8*(v+3)
        assert 1+3*k+2**(4*k+3)<2**(4*k+8)
        assert F(1,2)+2*(F(1,4)-F(1,k))+F(1,k)==1-F(1,k)
    assert F(78,100)+F(21899,100000)+F(1,1000)+F(1,100000)==1
    assert F(798137,10**6)+F(44,1000)/F(21899,100000)+F(3,10**10)<F(9991,10000)
    assert F(1,2**8192-1)<F(1,400000)
    print('k values',8000-256)

def tests():
    cnt=Counter();rows=0;rare=0
    for j in range(8,20):
        X=1<<j
        data=Counter()
        for p in fk.inert_primes(X+1,2*X):
            M=(p-1)//2;cell=Cell(*fk.periods(p));A=M//cell.H
            if A**4>X:continue
            C=fac(M)
            S=prod(q**e for q,e in C.items() if q**8<X)
            if S**4>=X:
                # At least one of the two factors contributes X^(1/8).
                for i,r in enumerate([A,M//A]):
                    d=1
                    for q,e in fac(r).items():
                        if q**8>=X:continue
                        for _ in range(e):
                            if d**8<X:d*=q
                    if d**8>=X:
                        assert d**4<X and r%d==0
                        m=A if i==0 else A*d
                        assert M%m==0 and phi0(m)>=(phi0(A//d)*phi0(d) if not i else phi0(A)*phi0(d))
                        cnt['smooth in '+str(i)]+=1
                        break
                else:raise AssertionError
                continue
            cnt['accepted']+=1
            assert cell.ell**8>=X
            for q in fac(cell.D):
                if q**8<X:continue
                for d in divisors(cell.D//q):
                    if max(fac(d),default=1)**8>=X:continue
                    assert d**4<X
                    m=lcm(A,q*d)
                    assert (p-1)%(2*m)==0 and A<=m and len(divisors(m))<=len(divisors(M))
                    assert pow(9 if cell.h==cell.H else 25,M//A,p)==1
                    data[q,d,m,A]+=1
                    rows+=1
                    if q!=cell.ell:rare+=1
        # For every (q,d,m) count each A only once in the main term.
        groups=Counter()
        for q,d,m,A in data:groups[q,d,m]+=1
        for (q,d,m),n in groups.items():
            assert n<=len(divisors(m))
            assert F(d*n,phi0(m))<=F(d*len(divisors(m))**2,m)
    print('classified',cnt,'row entries',rows,'non-top entries',rare)

if __name__=='__main__':
    assert __debug__
    scales();tests()
