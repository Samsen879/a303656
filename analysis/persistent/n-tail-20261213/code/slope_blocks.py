#!/usr/bin/env python3
"""Here: python3 -I -B -S code/slope_blocks.py"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import gcd,lcm,prod,comb,isqrt
from itertools import product
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors,fac

def interval(st):
    # Count primitive vectors modulo signs, before merging equal ratios.
    for i,j in product(range(6),range(5)):
        d=3**i*5**j
        if d==1 or d>4000:continue
        for B in (1,2,4,10,25,43):
            slopes=[a*pow(b,-1,d)%d for a in range(-B,B+1) for b in range(1,B+1)
                    if gcd(a,b)==gcd(a*b,d)==1]
            for r in divisors(d):
                s=Counter(a%r for a in slopes)
                assert max(s.values(),default=0)*r<=2*r+4*B**2
                st['spacing']+=1
                h=Counter(a%r for a in set(slopes))
                nf=prod(1-F(1,q) for q in fac(d) if r%q)
                for z,b in h.items():
                    assert F(b*r,d)/nf<=F(4*r+8*B**2,d)
                    st['projections']+=1

def trees(st):
    f=Random(1321)
    for b,n in ((3,6),(5,5),(15,3)):
        for it in range(24):
            m=b**n
            alive=set(range(m))
            for a in range(m):
                if f.randrange(17)==0:alive.discard(a)
            # Different thresholds, including several which trigger internal cuts.
            for i in range(b**(n-2)):
                if i%11==it%11:
                    alive.difference_update(range(i+b**(n-2),m,b**(n-2)))
            den=(100,3,7)[it%3]
            before=m-len(alive)
            for j in reversed(range(1,n)):
                p=b**j
                c=Counter(x%p for x in alive)
                bad={x for x,v in c.items() if v*den<m//p}
                prev=m-len(alive)
                alive={x for x in alive if x%p not in bad}
                assert (m-len(alive))*(den-1)<=den*prev
                st['cuts']+=len(bad)
            assert (m-len(alive))*(den-1)**n<=before*den**n
            for j in range(1,n):
                P=Counter(x%(b**j) for x in alive)
                assert all(v*den>=m//b**j for v in P.values())
                st['prefixes']+=len(P)
            st['trees']+=1

def valcap(H):
    return 3**min(fac(H).get(3,0),4)*5**min(fac(H).get(5,0),4)

def true(st):
    for p in fk.inert_primes(5,2000):
        h,g=fk.periods(p);D=lcm(h,g)
        if D!=valcap(D):continue
        for u,v in ((1,1),(1,3),(3,1),(5,3),(9,25),(15,5)):
            x=h//gcd(h,u);y=g//gcd(g,v);n=lcm(x,y);G=gcd(x,y)
            assert D%n==gcd(h,g)%G==0
            st['reduction']+=1
            for d in divisors(n):
                for i,j in product(range(-2,3),repeat=2):
                    if gcd(i,j)!=1:continue
                    if pow(9,u*(n//d)*i,p)!=pow(25,v*(n//d)*j,p):continue
                    for a,b in product(range(-2,3),repeat=2):
                        if pow(9,u*a,p)==pow(25,v*b,p):
                            assert (a*j-b*i)%d==0;st['zero']+=1
            for ca,cb in product(range(2),repeat=2):
                inv2=pow(2,-1,D)
                real=defaultdict(set)
                T=[a for a in range(G) if gcd(a,G)==1]
                for s in T:
                    t=next(a for a in range(s,n,G) if gcd(a,n)==1)
                    for B in range(n):
                        if gcd(B,n)>1:continue
                        A=t*B
                        r=(A%x,B%y)
                        z=(pow(3,ca,p)*pow(9,(u*A-ca)*inv2,p)+pow(5,cb,p)*pow(25,(v*B-cb)*inv2,p))%p
                        assert r not in real[s,z]
                        real[s,z].add(r)
                for z in {0,1,2,(pow(3,ca,p)+pow(5,cb,p))%p}:
                    pts=frozenset(fk.fibre(p,(ca,cb),z))
                    wanted={(a,b) for a,b in product(range(x),range(y))
                      if gcd(a,x)==gcd(b,y)==1 and (((u*a-ca)*inv2)%h,((v*b-cb)*inv2)%g) in pts}
                    assert len(wanted)==sum(len(real[s,z]) for s in T)
                    assert wanted==set().union(*(real[s,z] for s in T))
                    st['fibres']+=1
                for d in divisors(G):
                    R=Counter()
                    for (s,z),values in real.items():
                        if z:R[s%d,z]+=len(values)
                    N=x*y//d
                    for (s,z),b in R.items():
                        assert (b-1)**3<=64*N or (b-1)*p<=4*N
                        st['cosets']+=1

def sample(st):
    # Small simultaneous trees. The node mass may be a sum of unequal cylinders.
    rng=Random(3107)
    for B,degree in [(3,5),(5,4),(15,3)]:
        z=B**degree
        for r in range(10):
            viable=[i for i in range(z) if rng.randrange(5)>0 and i%23]
            v={i:rng.randint(1,40) for i in viable}
            by=[defaultdict(list) for j in range(degree+1)]
            for i in viable:
                for j in range(degree+1):
                    by[j][i%B**j].append(i)
            def mean(j,i):
                u=by[j][i]
                return F(sum(v[t] for t in u),len(u))
            paths=[0]
            for j in range(1,degree+1):
                pred=sum(mean(j-1,i) for i in paths)/len(paths)
                b=1+rng.randrange(4)
                desc=[]
                for i in paths:
                    u=by[j-1][i]
                    assert sum(mean(j,t%B**j) for t in u)/len(u)==mean(j-1,i)
                    desc.extend(rng.choice(u)%B**j for _ in range(b))
                paths=desc
                got=sum(mean(j,i) for i in paths)/len(paths)
                H=max(mean(j,i) for i in by[j])
                assert got<=F(21,20)*pred+F(400,len(paths))*H
                st['sampling']+=1
            assert set(paths)<=set(viable)

def constants(st):
    assert F(798137,10**6)+F(5181480011749123,10**18)/F(22,100)<1
    assert 3**20>2*10**9>300001
    for k in (10**6,10**8,10**10,10**50):
        inc=8*(k-1).bit_length()
        assert 3**inc>(k+inc)**8
        for i in range(3):
            w=8*(k-1).bit_length()
            assert w*(F(24,10**7*(k-1).bit_length())+F(24,k**7))<F(1,10**4)
            assert F(100*w,100*w-1)**w<F(102,100)
            assert F(7,100)*F(102,100)<F(1,10)
            k+=w
            st['lengths']+=1
    assert (F(7,6)/F(82,100))**3<3 and F(7,6)**5<3
    assert F(21,20)>1+sum(F(1,20)**i for i in range(1,10))/2+F(1,20)**10
    assert F(82,100)**125000*10**400*250001**5<1
    assert F(1100,1000)**6<3 and F(1200,1000)**6<5
    assert 4*3*11*6*isqrt(9*(676*3+1)*comb(130,2)+1)<10**8
    assert 10**140*10**12*4*2**300<10**400
    K=10**6
    assert 10**140*K**10*2**300<3**(K//25)
    assert 2**10<3**(K//50)
    assert F(5,4)**3<2
    assert 15**20<10**24
if __name__=='__main__':
    assert __debug__
    st=Counter();interval(st);trees(st);constants(st);sample(st);true(st);assert st['cuts'];print(st)
