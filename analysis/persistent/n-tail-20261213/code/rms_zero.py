#!/usr/bin/env python3
"""Here: python3 -I -B -S code/rms_zero.py"""
from collections import Counter
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import lift as c,log,exp,exp_j
from energy import fk,fac,divisors

def gaps(i):
    b=log(1300)+i*log('1.1');n=exp(b)
    V=(n*b).root();X=c(min(890,730+3*i))*V/1000
    W=c(min(40+16*i,260+8*i,520+3*i,860))*V/2000
    a=b*2/5;t=a/X;F=log(n*c('1.1')/X)+c('3.2')/X
    ea,j=exp_j(a)
    assert X>70 and t<'.05'
    lo=W-n*t+2*log(X)+c('.35')+2*j+8*(ea-1)/X+3*F/2
    hi=log(30)+2*W-X+c('2.6')+7*log(X)/2+75*F*F/32+log(25)
    target=-18-3*c(i)/5
    assert lo<target and hi<target
    return target-lo,target-hi
def line(p,c0,stats):
    h,g=fk.periods(p);D=lcm(h,g)
    for c1 in (0,1):
        Z=fk.fibre(p,(c0,c1),0)
        for T in divisors(D):
            # Complete T-projection of the multiplicative equation after squaring
            L=[(i,j) for i in range(T) for j in range(T)
               if pow(9,(2*i+c0)*(D//T),p)==pow(25,(2*j+c1)*(D//T),p)]
            assert len(L)==T
            A=set(L)
            assert all((i%T,j%T) in A for i,j in Z)
            for d in divisors(T):
                N=Counter((i%d,j%d) for i,j in L)
                assert len(N)==d and set(N.values())=={T//d}
                stats['triple']+=1
                stats['nonempty']+=bool(Z)
                stats['strict']+=d<T<D
if __name__=='__main__':
    assert __debug__
    tests=[gaps(i) for i in range(177)]
    print('min gaps',*(min((a[j] for a in tests),key=lambda x:x.l) for j in range(2)))
    assert log(1300)+177*log('1.1')>24
    assert (1/(1-1/exp('.6'))+1/((1-1/exp('.3'))*(1-1/exp('.3'))))/exp(18)<'.00000027'
    Q=Counter()
    for p in fk.inert_primes(5,251):
        for c0 in (0,1):line(p,c0,Q)
    print(Q)
