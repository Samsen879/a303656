#!/usr/bin/env python3
"""From wd3-20261227: python3 -I -B -S code/capacity.py"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit import fk,mask_phi,cyclo_pairs


def assignments():
    primes = fk.inert_primes(7,10000)
    orders = {p:h for p in primes for h,g in [fk.periods(p)]
              if h==g and pow(5,h,p)==p-1}
    cnt = lifts = extended = multi = sets = 0
    for low, high, rough in [(2,95,2),(30,173,2),(64,301,3),(120,513,7)]:
        mods=[n for n in range(low+1,high+1,2 if low%2==0 else 1)
              if n%2 and mask_phi(n)[0]&2 and min(fk.factorize(n))>rough]
        edges = defaultdict(list)
        for D in mods:
            n=5**D+1
            ps=[p for p in primes if n%p==0]
            for s in range(1,D):
                if gcd(s,D)!=1:
                    continue
                v=gcd(n,25**s-9)
                for p in ps:
                    if v%p==0:
                        edges[p].append((D,s))
        for p,d in orders.items():
            ms = [D//d for D in mods if D%d==0]
            v = sorted(edges[p])
            expected = sorted([m*d for m in ms for _ in range(mask_phi(m)[1] if m>1 else 1)])
            assert [D for D,s in v]==expected
            if not v:
                continue
            cnt+=1
            multi+=int(len(v)>1)
            lifts+=len(v)
            extended+=sum(D>d for D,s in v)
            for k in (1,2,3,4,7,15,31,53):
                sets+=1
                # optimal with at most k edges by choosing the first k
                z=k if k<4 else isqrt(3*k)+1
                best=sum(F(1,D) for D,s in v[:k])
                assert best <= F(k,low)
                assert best <= F(sum(m<=z for m in ms),d)+F(k,z*d)
                if len(v)<=11 and len(v)>k:
                    assert max(sum(F(1,D) for D,s in rows)
                               for rows in combinations(v,k))==best
    print('windows x p with edges, multiple, edges, proper, tests',cnt,multi,lifts,extended,sets)


def masks():
    pts=[(d,p) for d,p,e,k,z in cyclo_pairs(Path(__file__).parent/'receipts/cyclo.csv')
         if z and p%4==3 and mask_phi(d)[0]&2]
    for R in (2,7,31):
        s=sorted((d,p) for d,p in pts if min(fk.factorize(d))>R)
        assert len(s)==len(set(p for d,p in s))
        # table-independent upper bounds for the sum of the first k weights
        for low, high, k in [(100,1000,3),(1000,10000,7),(10000,100000,16)]:
            b=[]; trivial=[]
            z=isqrt(k*10)+1
            for d,p in s:
                if d>high:
                    break
                mlist = [m for m in range(low//d+1,high//d+1)
                         if m==1 or (mask_phi(m)[0]&2 and min(fk.factorize(m))>R
                         and gcd(d,m)==1)]
                if not mlist:
                    continue
                adv=F(0)
                left=k
                for m in mlist:
                    use=min(left,1 if m==1 else mask_phi(m)[1])
                    adv+=F(low*use,k*d*m)
                    left-=use
                    if left==0:
                        break
                assert 0<adv<=1
                assert adv<=F(low,k*d)*(sum(m<=z for m in mlist)+F(k,z))
                b.append(float(adv))
                trivial.append(p)
            print('rough',R,'D in',low,high,'k',k,'primes',len(trivial),
                  'normalized upper',round(sum(b),6))


def exponents():
    for a in map(F,('1/1000','1/2000','1/10000','1/1000000')):
        for v,beta in ((a,24*a),(a*a,4*a)):
            u = v/12
            t=F(1,2)+F(71,30)*v
            r=F(5,2)*v
            k=v/5
            ds=F(1,2)+v/15
            assert k/2<2*u
            assert ds-k/2==F(1,2)-v/30
            assert r-k/2==F(12,5)*v
            assert r+ds-k==t
            many=r+ds+2*t/3-(F(1,2)+beta)
            assert many==F(1,3)+F(373,90)*v-beta
            assert many>F(31,100)
    print('exponents PASS')


if __name__=='__main__':
    exponents()
    assignments()
    masks()
    print('PASS')
