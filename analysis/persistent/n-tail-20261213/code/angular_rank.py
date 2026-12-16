#!/usr/bin/env python3
"""Here: python3 -I -B -S code/angular_rank.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import combinations
from math import comb,gcd,lcm,isqrt,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import divisors,fk,fac
from neighbour_mass import assign,orbit
from hankel_box import det

def up(x):
    return isqrt(x-1)+1

@cache
def tot(d):
    n=d
    for q in fac(d):n=n//q*(q-1)
    return n

@cache
def ram(d,t):
    # Sum over primitive d-th roots to power t.
    return d*(t%d==0)-sum(ram(e,t%e) for e in divisors(d) if e<d)

def rowbasis(rows):
    # ELIM uses integers and tracks the unmodified rows and pivot columns.
    base={};use=[]
    for rr in rows:
        r=rr[:]
        for k,t in base.items():
            if not r[k]:continue
            r=[x*t[k]-y*r[k] for x,y in zip(r,t)]
            g=gcd(*r)
            if g>1:r=[x//g for x in r]
        if any(r):
            k=next(i for i,x in enumerate(r) if x)
            base[k]=r;use.append(rr)
    return list(base),use

def one(L,pack,c):
    # pack: distinct orbit, multiplier, modulus
    z=sum(tot(d)*m*m for (d,a,b),m,q in pack)
    cube=sum(tot(d)*m**3 for (d,a,b),m,q in pack)
    assert len(pack)==len(set(o for o,m,q in pack))
    assert all(gcd(q,r)==1 for (_,_,q),(_,_,r) in combinations(pack,2))
    assert (4*up(2*z))**2<=100*z
    for B in range(up(z),4*up(2*z)+1):
        cols=[(i,j) for t in range(B+1) for i in range(t+1) for j in (t-i,)]
        rows=[]
        for (d,a,b),m,q in pack:
            for k in range(m):
                for u in range(k+1):
                    for t in range(tot(d)):
                        r=[comb(i,u)*comb(j,k-u)*ram(d,(a*i+b*j+t)%d) for i,j in cols]
                        assert sum(x*x for x in r)<=(B+2)**(2*k+6)
                        rows.append(r)
        I,R=rowbasis(rows)
        pivot=next((i for i in range(len(cols)) if i not in I),None)
        if pivot is None:continue
        # Try all complementary columns until evaluation separates.
        for t in range(len(cols)):
            if t in I:continue
            J=I+[t]
            N=[[r[i] for i in J] for r in R]
            last=[9**(L*cols[i][0])*25**(L*cols[i][1]) for i in J]
            value=abs(det(N+[last]))
            if value:break
        else:continue
        assert value%prod(q**m for o,m,q in pack)==0
        assert value<=25**(B*L)*(B+2)**(1+3*cube)
        c['determinants']+=1;c['mixed']+=len(pack)>1
        c['higher']+=max(m for o,m,q in pack)>1
        c['discarded rows']+=len(rows)-len(R)
        return
    raise AssertionError((L,pack))

def sample():
    c=Counter()
    primes=[(p,lcm(*fk.periods(p))) for p in fk.inert_primes(5,30000)]
    for L in (1,3,5,7,9,11,15,21,25,35,45,63,105,135,315):
        E=defaultdict(list)
        for p,D in primes:
            if D//gcd(D,L)<=21:E[assign(L,p,D)].append(p)
        for o,S in E.items():
            for m in (1,2,3):
                if tot(o[0])*m*(m+1)<=56:one(L,[(o,m,prod(S))],c)
            if S[0]<=100 and L<=25 and tot(o[0])<=6:
                p=S[0];one(L*p,[(o,2,p*p)],c);c['prime powers']+=1
        for o,t in combinations(E,2):
            n=tot(o[0])+tot(t[0])
            if n<=18:
                one(L,[(o,2 if 2*tot(o[0])+n<=27 else 1,prod(E[o])),(t,1,prod(E[t]))],c)
    print(c)

def proj():
    c=Counter()
    for f in range(1,100,2):
        O=Counter(orbit(f,i,j) for i in range(f) for j in range(f) if gcd(i,j,f)==1)
        assert set(O.values())=={tot(f)}
        for d in divisors(f):
            co=Counter(orbit(d,i%d,j%d) for i,j in O)
            sums=Counter();squares=F(0)
            for a,(i,j) in enumerate(O):
                w=(13*a+1)**2
                sums[orbit(d,i%d,j%d)]+=w;squares+=F(w*w,tot(f))
            assert len(set(co.values()))==1
            assert max(co.values())*tot(f)<=(f//d)**2*tot(d)
            assert F(d*sum(w*w for w in sums.values()),f*f)<=squares
            c['projections']+=1;c['directions']+=len(O)
    for m in range(2,59):
        for s in range(1,17):
            K=(64*m*s)**2
            assert (4*K).bit_length()<=isqrt(K)
            assert 4*m*(512*K).bit_length()<=K//2
            assert 2*m*s*(2*K+1).bit_length()<=K
            assert 14*m>=8*m+7 and (4*m-1).bit_length()>=1
            c['parameter pairs']+=1
    for v in range(1,1000):
        assert 4*up(2*v)<=isqrt(100*v)
        assert sum((k+1)*(k+3) for k in range(v))<=3*v**3
        assert 2*((3*v+1)*(3*v+2)-(2*v+1)*(2*v+2))>8*v*v
    print(c)
if __name__=='__main__':
    proj();sample()
