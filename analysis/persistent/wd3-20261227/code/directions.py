#!/usr/bin/env python3
"""From wd3-20261227: python3 -I -B -S code/directions.py"""
from collections import Counter
from fractions import Fraction as F

from math import gcd,isqrt,lcm
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from audit import fk,mask_phi,cyclo_pairs


def charges():
    c=Counter()
    ps = [(p,*fk.periods(p)) for p in fk.inert_primes(7,10000)]
    for D in range(3,130,2):
        if not mask_phi(D)[0]&2:
            continue
        R=isqrt((D-1)//2)
        grid=[(i,j) for i in range(1,R+1) for j in range(1,R+1) if gcd(i,j)==1]
        # Translations can be much larger than D. The parity of D matters.
        ray=[(2*n,1) for n in range(10000001,10000001+D)]
        us=[t for t in range(D) if gcd(t,D)==1]
        assert len(us)==mask_phi(D)[1]
        for v in [grid,ray]:
            assert len({(t*i%D,t*j%D) for i,j in v for t in us})==len(v)*len(us)
            c['scalar points']+=len(v)*len(us)
            for s in us:
                hit=[(i,j) for i,j in v if (s*i-j)%D==0]
                assert len(hit)<=1
                if v is ray:
                    assert len(hit)==1
                c['directions x lines']+=len(v)
                if not hit:
                    continue
                i,j=hit[0]
                assert gcd(i*j,D)==1
                for p,h,g in ps:
                    if pow(5,D,p)!=p-1 or pow(25,s,p)!=9%p:
                        continue
                    assert h==g and D%h==0 and pow(9,i,p)==pow(25,j,p)
                    if i%2==0 and j%2:
                        assert pow(3,i,p)==-pow(5,j,p)%p
                        assert pow(5,h,p)==p-1
                        c['signed']+=1
        for p,h,g in ps:
            if lcm(h,g)>1 and D%lcm(h,g)==0:
                assert lcm(h,g)*gcd(h,g)==h*g
                assert pow(9,D,p)==pow(25,D,p)==1
                c['joint']+=1
                c['unequal']+=(h!=g)
    print(sorted(c.items()))


def finite_slices():
    signed=[(d,p) for d,p,e,k,z in cyclo_pairs(Path(__file__).parent/'receipts/cyclo.csv')
            if p%4==3 and z]
    for rough in (0,7,31):
        sub=[(d,p) for d,p in signed if not rough or
             (min(fk.factorize(d))>rough and mask_phi(d)[0]&2)]
        R=96
        grid=Counter({(i,j):0 for i in range(2,R+1,2)
                      for j in range(1,R+1,2) if gcd(i,j)==1})
        m=10000
        ray=[0]*(m+1)
        for d,p in sub:
            # Directly check divisibility by every prime in the table.
            b={}
            y=5
            for j in range(1,R+1,2):
                b.setdefault(-y%p,[]).append(j)
                y=y*25%p
            t=1
            count=0
            for n in range(1,m+1):
                t=t*9%p
                if t==p-5:
                    assert gcd(n,d)==1
                    ray[n]+=1
                    count+=1
                if 2*n<=R:
                    for j in b.get(t,[]):
                        if (2*n,j) in grid:
                            assert gcd(2*n*j,d)==1
                            grid[2*n,j]+=1
            assert m//d<=count<=m//d+1
        assert all(grid[2*n,1]==ray[n] for n in range(1,R//2+1))
        for name,vals in [('grid',grid.values()),('ray',ray[1:])]:
            print('cut',rough,'p',len(sub),name,len(vals),'sum',sum(vals),sorted(Counter(vals).items()))


def exponents():
    for a in map(F,('1/1000','1/2000','1/10000','1/1000000')):
        for v,beta,rho in ((a,24*a,9*a),(a*a,4*a,a)):
            g=(beta-F(77,30)*v)/2
            assert 0<rho<g<F(11,1000)
            assert g==(F(643,60)*v if v==a else 2*a-F(77,60)*v)
            alpha=F(23,10)*v/g
            assert alpha==(F(138,643) if v==a else 138*a/(120-77*a))
            assert 2*g < F(1,2)+v/15
            assert beta-F(77,30)*v==2*g
            u=F(1,2)+F(71,30)*v+2*rho
            assert F(1,2)+F(3,4)*v<u<F(53,100)
            assert 2*u/3>F(1,3)+F(3,2)*v
            assert F(3,2)*(F(1,2)+F(3,4)*v)-u>F(23,100)
    for R in (64,66,90,128,256,512):
        pairs=sum(gcd(i,j)==1 for i in range(2,R+1,2) for j in range(1,R+1,2))
        assert pairs>=R**2/16
    print('exponents and grid bounds PASS')


if __name__=='__main__':
    exponents()
    charges()
    finite_slices()
    print('PASS')
