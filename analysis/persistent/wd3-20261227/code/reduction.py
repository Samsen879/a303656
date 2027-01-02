#!/usr/bin/env python3
"""From wd3-20261227: python3 -I -B -S code/reduction.py"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt, log, fsum
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit import read, trial, cyclo_pairs, fk, mask_phi


def test_edges():
    for v in (F(1,1000),F(1,2000),F(1,10**6),F(1,10**10)):
        t = F(1,2)+F(71,30)*v
        c = F(1,3)+F(3,2)*v
        b = F(1,2)+F(3,4)*v
        a = F(1,2)+F(23,10)*v
        assert c > F(43,10)*v
        assert t-b == F(97,60)*v
        assert t-b > 3*v*b
        assert 2*t/3-c == F(7,90)*v
        assert F(3,2)*b-t==F(1,4)-F(149,120)*v
        assert F(3,2)*b-t < F(1,4)-v
        assert (1-v)*(t) > b
        assert a<t and (1-3*v)*a>b
    print('endpoint identities PASS')


def data():
    path = Path(__file__).resolve().parent/'receipts/cyclo.csv'
    primes = fk.primes_upto(5300000)
    exc,imprim = [],[]
    signed = Counter()
    for r in read(path):
        d,B,A = map(int,r.values())
        if d==1:
            continue
        for p in trial(A,primes):
            if p%4!=3:
                continue
            assert p>5
            m=d
            while m%p==0:
                m//=p
            assert fk.periods(p)==(m,m)
            assert pow(5,m,p)==p-1
            if m<d:
                assert p<=d and m<p
                exc.append((d,p,m))
                if mask_phi(d)[0]&2:
                    assert m*p==d and d<p*p
                    imprim.append((d,p,m))
            else:
                assert p>d
                signed[d]+=1
    pts=[(d,p,e) for d,p,e,k,z in cyclo_pairs(path) if z and p%4==3]
    assert signed==Counter(d for d,p,e in pts)
    assert max(signed.values())==2
    print('signed imprimitive',len(exc),'squarefree',len(imprim),'examples',imprim[:4])
    for f in (1,2,4,8,16,32):
        all_d=[d for d in range(3,100001,2) if mask_phi(d)[0]&f]
        large=[d for d in all_d if d>max(fk.factorize(d))**2]
        def fmt(ds):
            return (len(ds),sum(signed[d] for d in ds),sum(signed[d]**2 for d in ds))
        print(f,'(orders, sum, squares)',fmt(all_d),'d>P+^2',fmt(large))
    for y in (2001,10000,30000,50000,100000):
        sub=[(d,p,e) for d,p,e in pts if d<=y]
        assert len(sub)==sum(signed[d] for d in range(3,y+1,2))
        # Finite analogues of the distinct-prime deletions, no claim to actual WD3.
        cuts=0
        for L in (50,500,5000):
            for H in (8,12,16):
                lost=[(d,p) for d,p,e in sub if p<=L or log(p)>H]
                small=[p for d,p in lost if p<=L]
                huge=[p for d,p in lost if p>L]
                assert len(small)==len(set(small))<=L
                assert len(huge)*H <= fsum(log(p) for d,p,e in sub) <= 44*y**1.5
                cuts+=1
        print(y, 'signed',len(sub),'cuts',cuts,'p>d^2',sum(p>d*d for d,p,e in sub))
    assert all(p<d*d for d,p,e in pts)
    print('signed primitive factors',len(pts))


def box():
    # Direct enumeration on small data only. A direction is counted once per prime.
    ps=fk.inert_primes(7,5000)
    out=Counter()
    for p in ps:
        h,g=fk.periods(p)
        if h!=g or pow(5,h,p)!=p-1:
            continue
        R=isqrt(h)
        rel=min(max(i,abs(j)) for i in range(1,R+1) for j in range(-R,R+1)
                if pow(9,i,p)*pow(25,j,p)%p==1)
        assert rel**2<=h
        out[rel]+=log(p)
    assert all(sum(w for t,w in out.items() if t<=r)<=44*r**3 for r in out)
    print('small signed primes, shortest radius bins',len(out))


if __name__=='__main__':
    test_edges()
    data()
    box()
    print('PASS')
