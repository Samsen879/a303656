#!/usr/bin/env python3
"""Here: python3 -I -B -S code/slot_omega.py"""
from collections import Counter
from functools import cache
from fractions import Fraction as F
from itertools import product
from math import prod,gcd,lcm,isqrt,log,sqrt
from pathlib import Path
from random import Random
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,divisors,fac
from rms_window import log as ln,lift

def check_bounds():
    b=10**8-4
    z=ln(b)
    u=F(b,2)-12*z-7100
    c=F("0.999899")
    den=2*c*u/b
    assert den>F(".99975") and u>40000
    assert ln(2**60)+8*ln(b+3)>ln(10**60)
    assert 10001*ln(10000)+10001*F(".87")<102000
    # Use integral on log factorial.
    assert 10001*ln(10000)-9999+10001*F(".87")<100000
    assert -ln(1-1/lift(3).root())<F(".87")
    for m in (ln(10**5)+40000,10001*ln(2)+u+ln(b+13)):
        assert ln(2**61)+8*ln(b+3)+m+2*z<F(b,2)+z/2
    assert F(b,2)+z/2>400+6*z
    assert F(".99972")+5*F(1,10**6)+F(1,10**8)<den
    assert F(".999852")**2+F(1,10**8)<den
    assert F(1,b**2)<F(1,10**8)
    assert ln(ln(10**7))>2 and ln(ln(3))>0
    print('den',den,'u',u)

# Coefficients in a tiny Euler product with free and repeated slots.
# exp(Omega(r^i)) is replaced with integral nondecreasing layer weights.
def unit(r,i,b):
    if not i:return 1
    return min(isqrt(r),b)*max(isqrt(r),r//9)**(i-1)

@cache
def weight(m,b):
    return prod(unit(r,i,b) for r,i in fac(m).items())

def test_euler():
    stats=Counter()
    for r in (3,11,37,101):
        for k in range(1,5):
            b=tuple(range(k+1,1,-1))
            # one slot per edge (if its exponent is nonzero)
            bound=sum(F((e+1)**k*unit(r,e,b[0]),r**e) for e in range(4))
            terms=[(-1,0,False)]+list(product((0,1),(1,2,3),(False,True)))
            total=0
            for seq in product(terms,repeat=k):
                if any(sum(s==a and active for s,i,active in seq)>1 for a in (0,1)):continue
                used=[0,0]
                tilt=cost=1
                for j,(a,i,active) in enumerate(seq):
                    if i==0:continue
                    d=min(i,used[a])
                    used[a]=max(i,used[a])
                    u=unit(r,i,b[j]);v=unit(r,d,b[j])
                    tilt*=F(1 if active else u,v)
                    assert tilt>=1
                    stats['individual failures']+=int(active and v>1)
                    cost*=F(u,v*r**(i-d))
                assert cost<=prod(F(unit(r,w,b[0]),r**w) for w in used)
                # Passive/active assignment is fixed by the label, not summed.
                if not any(t[2] for t in seq):total+=cost
                stats['tuples']+=1
            assert total<=bound*bound
    print(stats)

@cache
def projections(p,c,z):
    M=(p-1)//2
    h,g=fk.periods(p)
    pts=fk.fibre(p,c,z)
    def eta(d):
        a,b=gcd(h,d),gcd(g,d)
        s=Counter((x%a,y%b) for x,y in pts)
        return F(max(s.values(),default=0)*a*b,h*g)
    return {d:eta(d) for d in divisors(M)}

def actual():
    stats=Counter()
    for p in list(fk.inert_primes(5,190))+[367,643,883,1091]:
        M=(p-1)//2
        h,g=fk.periods(p);D=lcm(h,g)
        for c in fk.CLASSES:
            for z in set((0,3**c[0]+5**c[1],p-2,1)):
                eta=projections(p,c,z)
                if not eta[1]:continue
                for s in divisors(M):
                    if s==1 or gcd(s,M//s)>1:continue
                    for q,a in fac(s).items():
                        Q=q**a
                        for d in divisors(M//Q):
                            val=eta[d]*F(M,d)
                            assert val<=F(M,max(h,g))
                            if not z:
                                assert val==F(M*gcd(d,D),D*d)
                            for b in (2,4,8):
                                lhs=val*F(weight(M//s,b),weight(d,b))
                                rhs=F(Q*weight(M//Q,b),weight(d,b))
                                assert lhs/rhs==val*F(1,Q*weight(s//Q,b))
                                stats['projections']+=1
                                stats['zero']+=int(not z)
                                stats['q outside D']+=int(D%q!=0)
                                stats['extra precision d']+=int(D%d!=0)
                                stats['q outside D and lhs<=rhs']+=int(D%q!=0 and lhs<=rhs)
    print(stats)
    assert stats['q outside D'] and stats['extra precision d']

def area():
    stats=Counter()
    rng=Random(88677)
    for b in (10**8-4,10**10,10**20):
        u=.5-(12*log(b)+7100)/b
        c=.999899
        for i in range(8000):
            alpha=rng.uniform(.05,2)
            gamma=alpha if alpha**2<=.99972 else alpha-sqrt(alpha**2-.99972)
            k=rng.randint(5,160)
            if i%2:
                # Push the area obstruction close to equality.
                g=gamma*(1+rng.uniform(-2e-6,2e-6))
                atoms=[((alpha-g+(j+.5)*g/k)/c,g/k) for j in range(k)]
            else:
                atoms=[(rng.random()*3,rng.random()) for _ in range(k)]
            area=sum(x*y for x,y in atoms)
            if i%2:
                atoms=[(x*u/area,y) for x,y in atoms]
            else:
                atoms=[(x,y*u/area) for x,y in atoms]
            mass=sum(y for x,y in atoms)
            if mass>=gamma+1e-6:
                stats['direct']+=1
                continue
            for x,y in sorted(atoms):
                if c*x+mass>=alpha+2e-6:
                    stats['active']+=1
                    break
                mass-=y
            else:
                raise ArithmeticError((b,alpha,gamma))
    print(stats)

if __name__=='__main__':
    check_bounds()
    actual()
    test_euler()
    area()
