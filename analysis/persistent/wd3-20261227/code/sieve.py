#!/usr/bin/env python3
"""From wd3-20261227: python3 -I -B -S code/sieve.py"""
from collections import Counter
from fractions import Fraction as F
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'wall-20261223/code'))
from switch import square,phi,fk


def group_counts():
    tested=cases=0
    for m,s in [(1,1),(1,7),(1,77),(3,7),(5,11),(9,7),(25,1),(7,1),(7,11),(11,7),(49,1),(13,17)]:
        n=m*s
        tot=good=0
        for a in range(4*n):
            if gcd(a,4*n)!=1:
                continue
            for b in range(n):
                for c in range(m):
                    tot+=1
                    # Independent local conditions at m and at each q|s.
                    if a%4==3 and (a-1)%m==b%m==c==0 and all(
                            (a-1)%q==0 and b%q for q in fk.factorize(s)):
                        good+=1
                        # Conjugation in the affine group on both radicals.
                        for u,t in [(1,2),(4*n-1,3),(a,7)]:
                            ub=(u*b+(1-a)*t)%n
                            assert ub%m==0 and gcd(ub,s)==1 and (u*c+(1-a)*t)%m==0
        assert good==phi(s)
        assert tot==2*phi(n)*n*m and F(good,tot)==F(1,2*m*m*phi(m)*s)
        tested+=tot
        cases+=1
    print('affine group elements',tested,'sets',cases)


def sieve():
    # Proxy z are much larger than (log x)^(1/200).
    ps=fk.inert_primes(7,200000)
    orders=[(p,*fk.periods(p)) for p in ps]
    print('fibrekit primes',len(ps))
    c=Counter()
    for m in (1,3,5,7,9,11,13,25,49):
        allowed=[]
        for p,h,g in orders:
            e=(p-1)//(2*lcm(h,g))
            hit=e%m==0
            direct=(p-1)%m==0 and all(pow(b,(p-1)//m,p)==1 for b in (3,5))
            assert hit==direct
            c['m-test']+=1
            if hit:
                allowed.append((p,h,g))
        for z in (11,23,41,71):
            qs=[q for q in fk.primes_upto(z) if gcd(q,30*m)==1]
            w,cc=square(z,5*m)
            cnt=Counter()
            mass=F(0)
            rough=sifted=0
            for p,h,g in allowed:
                e0=prod(q for q in qs if (p-1)%q==0 and pow(9,(p-1)//q,p)!=1)
                assert all(h%q==0 for q in qs if e0%q==0)
                flag=not any(h%q==0 for q in fk.primes_upto(z))
                if flag:
                    assert e0==1
                rough+=flag
                sifted+=e0==1
                sw=sum(u for r,u in w.items() if e0%r==0)
                assert sw**2>=int(e0==1)
                mass+=sw**2
                for k in cc:
                    if e0%k==0:
                        cnt[k]+=1
                c['sieve']+=1
            assert mass==sum(cnt[k]*a for k,a in cc.items())
            assert rough<=sifted<=mass<=sifted+sum(cnt.values())*(1+z*z)
            assert 1/(sum(F(1,phi(r)) for r in w)*2*m*m*phi(m))==sum(
                val*F(1,2*m*m*phi(m)*k) for k,val in cc.items())
            if z==71:
                print('m, count, rough, sifted, upper',m,len(allowed),rough,sifted,round(float(mass),4))
    print(sorted(c.items()))


def bounds():
    deg=3*F(1,10)+4*F(1,200)
    assert deg==F(8,25) and 3*deg<1
    assert 2*deg<F(2,3) and (1-deg)/2>F(1,3)
    assert 2*F(1,200)-5 < -1-3*F(1,10)
    assert F(15,4)*200 < 1000
    assert F(8,3)*1000<3000
    s=F(0)
    for n in range(1,10001):
        s+=F(n,phi(n))**2
        assert s<404*n
        if n>1:
            assert F(n,n-1)**2<=1+F(6,n)
    print('discriminant exponents and dyadic majorants PASS')


if __name__=='__main__':
    bounds()
    group_counts()
    sieve()
    print('PASS')
