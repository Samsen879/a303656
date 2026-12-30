"""Here: python3 -I -B -S code/jointband.py | cmp - code/receipts/jointband.txt"""
from fractions import Fraction as F
from math import gcd,lcm
from functools import lru_cache
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from moments import fac,divisors,logbounds
from thinband import phi,dv,scale
from raytrace import mu

def constants():
    # U >= 2^100, L=exp(U), X compensates powers of V up to 10000.
    a,b=logbounds(2)
    assert F('.693')<a<b<F('.694')
    assert F('.445')*2**102>2**100
    assert F('.445')*2**1024>2**1010
    u=2**100
    assert 2**(100*32)<u**40
    assert 40*100+50<u and 4*100+90<u
    assert 4096*72*1000<u**3
    assert F('2.3')*4<10*logbounds(7)[0]
    assert F('.445')-F('.055')-F('.388')>F('.001')
    assert F('.0003')-F('.00001')>F('.0002')
    assert F('.0002')-F('.00001')>F('.0001')
    assert F(1,4)-F('.001')-F(8,u)>F('.24')>F(44,7*32)
    assert 9*2**256*256<2**1010
    assert 2*512**256>513**256
    assert F('.445')*(1-F(6,128)-F('.001'))-F('.388')>F('.035')
    assert F(1,32)-F(1,1000)>F(1,40)
    assert F(10,6)*F('.026')<1
    print('rounding exponent x1e8',
          10**8*(F('.445')*(1-F(6,128)-F('.001'))-F('.388')))

def band(a,b):
    return 2 if (a*b)%5==0 else int((a*b)%3==0)

def strip(n,p):
    while n%p==0:n//=p
    return n

@lru_cache(None)
def term(n,a,b):
    # Two nonproportional test modes on a long and a short interval.
    return (11*n+3*a*a+5*b+7*a*b)%2029+1

@lru_cache(None)
def invert(n,a,b):
    return sum(mu(a//u)*mu(b//v)*term(n,u,v) for u in divisors(a) for v in divisors(b))

@lru_cache(None)
def root(n,a,b):
    return term(n,a,b)-term(n,strip(a,3),strip(b,3))

def mob(n,m):
    assert n%m==0
    if n%8==4 and m%2: return mu(n//m//2)
    return mu(n//m)

@lru_cache(None)
def rows(n):
    return tuple(product([k for k in divisors(n)if k%2],repeat=2))

def test():
    allrows=full=prim=nonzero=proper=0
    for n in dv(2**6*3**3*5**2*7):
        if n>900:continue
        for a,b in rows(n):
            t=lcm(a,b)
            lower=list(product(divisors(a),divisors(b)))
            assert sum(invert(n,u,v) for u,v in lower)==term(n,a,b)
            w=band(a,b)
            allrows+=1
            if w==0:continue
            full+=1
            # The defect is zero except for extension of the earlier layer.
            a0,b0=strip(a,5),strip(b,5)
            excess=sum(invert(n,u,v)for u,v in lower if 0<band(u,v)<w)
            assert excess==(root(n,a0,b0) if w==2 else 0)
            nonzero+=int(excess!=0)
            # Full degree by double incidence inversion. The synthetic data
            # also test non-product corrections that vary with the modulus.
            vals=0;back=0
            for u,v in lower:
                if not band(u,v):continue
                for m in dv(n):
                    if m%lcm(u,v):continue
                    prim+=1
                    vals+=phi(u)*phi(v)*scale(m,lcm(u,v))
                    back+=sum(mob(m,d)*invert(d,u,v)for d in dv(m) if d%lcm(u,v)==0)
                    proper+=int((n,a,b)!=(m,u,v))
            ua=strip(a0,3);vb=strip(b0,3)
            assert vals==phi(n)*(a*b-ua*vb)
            assert back==term(n,a,b)-term(n,ua,vb)
            assert sum(mob(n,m)*phi(m) for m in dv(n)if m%t==0)==scale(n,t)
    print('triples, affected, occurrences, defects, strict',allrows,full,prim,nonzero,proper)

def powers():
    count=0
    for u in range(1,160,2):
        for x in range(1,u+1):
            r=sum(mu(u//d)*d for d in divisors(u)if x%d==0)
            assert abs(r)<=phi(u)
            count+=1
    print('single-axis Ramanujan bounds',count)

if __name__=='__main__':
    constants();test();powers()
    print('PASS')
