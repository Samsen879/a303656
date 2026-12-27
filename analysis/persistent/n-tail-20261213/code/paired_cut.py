#!/usr/bin/env python3
"""Here: python3 -I -B -S code/paired_cut.py"""
from itertools import product
from collections import Counter,defaultdict
from fractions import Fraction as Fr
from math import floor,log,prod,gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from rms_window import lift as c,log as ilog,exp
from energy import fk,fac,divisors

def advance(word,M,stats):
    # word is a multiset of (positive integral log size, side), sorted
    A=[M,M];n=0;P=10**9;R=1618395842
    def active(i):return word[i][0]*2000>2001*A[1-word[i][1]]
    while n<len(word):
        h=n
        while h<len(word) and active(h):h+=1
        if h==len(word):
            assert all(active(j) for j in range(n,len(word)))
            stats['hit']+=1
            return word[n][0]
        y,t=word[h]
        assert all(word[j][1]==1-t for j in range(n,h))
        stats['jump']+=n<h
        stats['max jump']=max(stats['max jump'],h-n)
        while n<len(word) and word[n][0]<=y:
            v,a=word[n];A[a]+=v;n+=1
        assert n==len(word) or word[n][0]>word[n-1][0]
        assert sum(a*a for a in A)*P**(2*n)<=2*M*M*R**(2*n)
    stats['empty']+=1
    return 0

def constants():
    C=c('1.0005');r=c('1.618395842')
    assert r*r>1+C*r and ilog(r)*c('2.07')+c('.002')<'.999'
    assert (1+C)*(1+C)+C*C+1<r*r*r*r
    assert (1+2*C)<r*(1+C)
    assert ilog(r)<'0.4815'
    A=1/(1-c(1)/2**21);t=c('1.035')
    assert A*A*t-1-t*ilog(t)+c('.0005')<'-.0001'
    assert (1-1/c('1.00025'))>c(1)/4100
    assert c(1)/2**23*2<c(1)/2**21
    assert (A/(4*c(1)/2**23))<2048**2
    assert c('0.0001')*2**20>104
    assert ilog(2**20)*2+ilog(4100*100)<c('.002')*2**20
    H=ilog(4*10**9)
    assert ilog(H)+c('.55')<'3.7'
    print('r, epsilon, count excess',r,A*A*t-1-t*ilog(t)+c('.0005'),
          1-c('2.07')*ilog(r)-c('.002'))

def tiny():
    stats=Counter()
    for vals in product(range(3),repeat=10):
        W=[(v,a) for (v,a),k in zip(product((1,2,4,6,10),range(2)),vals) for _ in range(k)]
        advance(W,1,stats)
    for p in fk.inert_primes(5,20000):
        h,g=fk.periods(p)
        W=sorted((1+floor(log(q)),a) for a,m in enumerate((h,g))
                 for q,e in fac(m).items() for _ in range(e))
        cut=advance(W,1,stats)
        if cut:
            L=[prod(q**e for q,e in fac(m).items() if 1+floor(log(q))<cut)
               for m in (h,g)]
            for a,m in enumerate((h,g)):
                for q in fac(m//L[a]):
                    assert log(q)>log(L[1-a])
                    stats['native inequalities']+=1
    print(stats)

if __name__=='__main__':
    assert __debug__
    constants()
    tiny()
