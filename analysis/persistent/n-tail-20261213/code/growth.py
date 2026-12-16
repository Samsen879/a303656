#!/usr/bin/env python3
"""Here: python3 -I -B code/growth.py code/receipts/ex400.txt code/receipts/native200.csv"""
from collections import Counter
from fractions import Fraction as F
from math import isqrt,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import Cell,fac,inflation,multiplier,direct
from log_gap import log_int
from native_check import read
from ordinary_check import show,sq

grid=1<<70
def rnd(v,hi):
    n=v*grid
    return F(-((-n.numerator)//n.denominator) if hi else n.numerator//n.denominator,grid)

def eig(A,hi):
    # 2^-70 bracket for a positive square root.
    t=F(A*grid**2)
    d=isqrt(t.numerator//t.denominator)
    return F(d+(hi and d*d<t),grid)

def eighth(p,hi):
    x=p<<560
    t=isqrt(isqrt(isqrt(x)))
    assert t**8<=x<(t+1)**8
    return F(t+(hi and t**8<x),grid)

def local(p,x):
    # x=p^(s/2) with s=1/4 in these tests
    a=x*x/p
    b=x/p
    assert 0<b<=a<F(1,2)
    return 1+inflation(p)*((1+2*b/(1-b))/(1-a)-1)

def scalar(q,hi):
    # Return an outward interval for the explicit coefficient of D^(1/8) at one q.
    assert q<=97
    x=F(1)
    for l in range(3,q,2):
        if len(fac(l))==1 and l in fac(l):
            x=rnd(x*local(l,eighth(l,not hi)),not hi)
    y=(q/eighth(q,not hi)-1)
    return rnd(y/(64*eig(multiplier(q)*q*x,not hi)*log_int(q,30)[not hi]),hi)

def test_product():
    # Independently enumerate the full square 0..11 in each local factor.
    # Complement in the diagonal plus two 1d strips is then summed exactly.
    for p in (3,5,7,11,17,31,37,71,97,293):
        for x in (eighth(p,True),F(1)):
            j=11
            y=sum(x**(a+b)*F(1,p**max(a,b)) for a in range(j+1) for b in range(j+1))
            w=x*x/p
            z=x/p
            strips=2*sum(x**i for i in range(j+1))*z**(j+1)/(1-z)
            val=1+inflation(p)*((y+strips)/(1-w**(j+1))-1)
            assert val==local(p,x) and val<=1+2*w+4*z+36*w*w
    # Verify a truncated multiplication for low integers from primes 3,5,7 and top 11.
    # x=1 is the untilted limit.
    x=F(1)
    vals=[3**i*5**j*7**k for i in range(3) for j in range(3) for k in range(3)]
    v=sum(F(inflation(lcm(a,b)),lcm(a,b)) for a in vals for b in vals)
    assert v==prod(1+inflation(p)*sum(F(2*k+1,p**k) for k in [1,2]) for p in [3,5,7])
    assert v<prod(local(p,x) for p in [3,5,7])
    for q in (3,5,7,11,19,31,37,59,97):
        u,v=(scalar(q,h) for h in (False,True))
        assert 0<u<=v and v-u<1/F(10**14)
        print("q",q,"Cq x10^16 lower",int(u*10**16),"upper",int(v*10**16)+1)

def check_formal():
    # Four artificial panels with multiplicity in the equal-order cells only.
    for q in (3,5,7,11):
        v=[u for u in range(1,100,2) if u==1 or max(fac(u))<q]
        cells=Counter({Cell(q*r,q*r):1+r%3 for r in v})
        val=sum(F((1+r%3)**2*inflation(r)*multiplier(q),r*q*q) for r in v)
        assert direct(cells)>=val
        z=sum(F((1+r%3)*(1+s%3)*inflation(lcm(r,s))*multiplier(q),q*q*lcm(r,s)) for r in v for s in v)
        assert z==direct(cells)
    # A product of finitely many Bernoulli factors, checked by all subsets.
    for q in (17,31,59,73):
        pl=[p for p in range(max(3,isqrt(q)+1),q) if p>31 and p in fac(p)]
        x={p:eighth(p,False)**2/p for p in pl}
        z=prod(1+2*a for a in x.values())
        w={p:2*t/(1+2*t) for p,t in x.items()}
        B={p:rnd(log_int(p,20)[0],False) for p in pl}
        u=v=S=F(0)
        for j in range(1<<len(pl)):
            num=F(1)
            t=F(0)
            for i,p in enumerate(pl):
                if j>>i&1:
                    num*=2*x[p]
                    t+=B[p]
            S+=num
            u+=num*t
            v+=num*t*t
        assert S==z and u/z==sum(w[p]*B[p] for p in pl)
        assert v/z-(u/z)**2==sum(B[p]**2*w[p]*(1-w[p]) for p in pl)
    print('formal and tilted moments PASS')

def constants():
    # Elementary base inequalities used in the estimates beyond the cutoff.
    assert log_int(2,30)[0]>F(69,100) and log_int(2,30)[1]<F(7,10)
    assert log_int(3,30)[0]>F(109,100)
    assert F(1,3)+F(1,2)<1
    for a in [2**30,2**31,10**12,10**20]:
        L,U=log_int(a,30)
        assert L>20 and U<isqrt(a)
        assert (L-F(14,10))/4>4
        assert 2*U+17<4*isqrt(a)
        # e^(a/2) >= (a/2)^12/12! >= a^8, the ratio increases.
        assert F(a,2)**12>=479001600*a**8
        assert F(1,a**8)+F(20*a,2*a**16)<1/F(3*a)
        assert F(8*a**3,2*a**16)<F(1,2)
        assert (20*a+320)*a**8<=2*a**14
        assert 2*a**14>100*a
    print("analytic constants PASS")

def window(file,native):
    b=E=F(0)
    for row in Path(file).read_text().splitlines():
        if not row.startswith('bin '):continue
        k,i,j,t,n,c,d,r=map(int,row.split()[1:])
        w=F(1+t,10**19)*F(4,3)**i*2**j*(F(4,3) if k<=1 else 1)
        b+=w*(n+c)
        E+=w*(n+d)
    assert b<F(2791,10**6) and E<F(15615,10**6)
    x=F(1,64)+F(97,1000)
    upper=b+2*sq(E)*x+x*x
    assert upper<F(44,1000)
    print("window",show(b),show(E),"total",show(upper))
    # For D <= 200001 there are exactly two p>400000000.
    v=[(p,x[0]) for p,x in read(native,200001).items() if p>400000000 and p%4==3]
    assert len(v)==2 and len({x.ell for p,x in v})==2
    E=sum(multiplier(x.ell)*inflation(x.r)*F(1,x.H*x.L) for p,x in v)
    assert all(x.H==x.D for p,x in v)
    assert E<F(5,10**9)
    print("native",show(E,18))

if __name__=="__main__":
    test_product()
    check_formal()
    constants()
    window(*sys.argv[1:])
