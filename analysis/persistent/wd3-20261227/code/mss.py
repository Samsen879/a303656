#!/usr/bin/env python3
"""From wd3-20261227: python3 -I -B -S code/mss.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,log,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit import cyclo_pairs,fk,trial


def whole(primes):
    # Split exactly as (3^n-1)(3^n+1)/8 before trial division.
    v=[0,1]
    seen=set()
    for n in range(1,32):
        if n>=2:
            v.append(10*v[-1]-9*v[-2])
        assert v[n]*8==9**n-1 and v[n]==sum(9**j for j in range(n))
        factors=Counter(trial(3**n-1,primes))
        factors.update(trial(3**n+1,primes))
        factors[2]-=3
        assert min(factors.values())>=0
        assert prod(p**e for p,e in factors.items())==v[n]
        seen.update(p for p,e in factors.items() if e>0)
        assert (2 in seen)==(n>=2) and 3 not in seen
        for p in seen-{2}:
            d=next(j for j in range(1,n+1) if pow(9,j,p)==1)
            assert all((v[t]%p==0)==(t%d==0) for t in range(1,n+1))
        if n in (1,2,5,10,15,20,25,30,31):
            print(n,'omega',len(seen),'inert>3',sum(p>3 and p%4==3 for p in seen),
                  'omega/(N log N)',round(len(seen)/(n*log(n)),5) if n>1 else '-')
    return seen


def h_test(primes,seen):
    first=Counter()
    obs=set()
    for p in primes:
        if p<=3 or p>100000:
            continue
        x=0
        for n in range(1,65):
            x=(9*x+1)%p
            assert x==((pow(9,n,p)-1)*pow(8,-1,p))%p
            if x==0:
                if n<=31:
                    obs.add(p)
                first[n]+=1
                if p%4==3:
                    assert fk.periods(p)[0]==n
                break
        else:
            if p%4==3:
                assert fk.periods(p)[0]>64
    assert obs=={p for p in seen if 3<p<=100000}
    print('p<=100000, h<=64, p>3',sum(first.values()),'h<=31',len(obs))


def signed():
    ps=set()
    pth=Path(__file__).parent/'receipts/cyclo.csv'
    both=0
    for d,p,e,k,neg in cyclo_pairs(pth):
        if not neg or p%4!=3:
            continue
        assert p>5 and p not in ps and d<=100000
        ps.add(p)
        assert pow(9,d,8*p)==1
        assert pow(25,d,24*p)==1
        # For the alternative recurrence test a complete period at small d.
        if d<=2001:
            hit=[n for n in range(1,d+1) if (pow(9,n,p)+5)%p==0]
            assert len(hit)==1 and gcd(hit[0],d)==1
            both+=1
    assert len(ps)==3615
    print('signed pairs in normalized Lucas products',len(ps),'two recurrences d<=2001',both)


def ratio():
    for v in map(F,('1/1000','1/2000','1/10000','1/1000000','1/1000000000')):
        b=F(1,2)+F(3,4)*v
        t=F(1,2)+F(71,30)*v
        e=t-b
        assert e==F(97,60)*v and e/b==F(97,30)*v/(1+F(3,2)*v)
        assert b*(1+3*v)<t
    print('exponents PASS')


if __name__=='__main__':
    ratio()
    p=fk.primes_upto(5300000)
    h_test(p,whole(p))
    signed()
    print('PASS')
