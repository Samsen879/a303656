"""From here: python3 -I -B -S code/twin.py | cmp - code/receipts/twin.txt"""
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primitive import red,rays,ds,fac,fk,psi,logbounds
from needle import gamma16
from rays import invI,price

def congruent(x,y,t):
    return (x[0]*y[1]-x[1]*y[0])%t==0

@lru_cache(None)
def local(p,b,a,x):
    P=p**b
    if not a:
        return (((1,0,1),),((0,1,1),))
    # Pick the first two lifts above x that differ already at level a+1.
    row=[y for y in rays(P) if congruent(x,y,p**(a-1))]
    plus=next(y for y in row if congruent(x,y,p**a))
    minus=plus if a==b else next(y for y in row if congruent(x,y,p**a)
                                         and not congruent(y,plus,p**(a+1)))
    r=next(y for y in row if not congruent(x,y,p**a))
    s=next(y for y in row if not congruent(x,y,p**a) and not congruent(r,y,p**a))
    return ((*plus,1),(*r,-1)),((*minus,1),(*s,-1))

def stencils(M,d,x):
    forms=[[(0,0,1)],[(0,0,1)]]
    for p,b in fac(M).items():
        P=p**b
        a=fac(d).get(p,0)
        L=local(p,b,a,red(d,x,p**a))
        B=(M//P)*pow(M//P,-1,P)
        for f,D in enumerate(L):
            forms[f]=[((i+B*u)%M,(k+B*v)%M,z*e) for (i,k,z),(u,v,e) in product(forms[f],D)]
    for t in forms:
        assert len(t)==2**len(fac(d)) and sum(z for i,k,z in t)==0
        assert all(gcd(M,i,k)==1 for i,k,z in t)
    return forms

def run(M,ptrue,formal):
    n=2*M+1
    if ptrue:
        h,g=fk.periods(n)
        joined=lcm(h,g)
        x0=next(x for x in rays(joined) if pow(9,x[0],n)==pow(25,x[1],n))
        assert (h,g)==(joined//gcd(x0[1],joined),joined//gcd(x0[0],joined))
    count=nonzero=fs=occ=trials=0
    # Each column is an arbitrary joint order and primitive direction.
    states=[(D,y) for D in ds(M) for y in rays(D)] if formal else []
    for d in ds(M):
        if d==1:continue
        assert len(rays(d))==psi(d)
        q=max(fac(d));r=d//q**fac(d)[q]
        kappa=F(4,3) if q<=31 else 1
        assert sum(price(e) for e in ds(r))==r*invI(r)
        for x in rays(d):
            A,B=stencils(M,d,x)
            count+=1
            hs,gs=d//gcd(x[1],d),d//gcd(x[0],d)
            assert lcm(hs,gs)==d
            assert gamma16(d,hs,gs)**2<=16**2*d
            assert kappa*4**len(fac(d))<=9*d*invI(r)
            for D,y in states:
                w=[sum(z for i,k,z in a if congruent((i,k),y,D)) for a in (A,B)]
                assert w[0]*w[1]==(d==D and x==y) and max(map(abs,w))<=1
                fs+=1;occ+=int(w[0]*w[1]!=0);trials+=int(bool(w[0])!=bool(w[1]))
            if ptrue:
                a,b=(sum(z*(pow(9,i,n)==pow(25,k,n)) for i,k,z in L) for L in (A,B))
                assert a*b==(d==joined and x==x0)
                nonzero+=a*b
                if a*b:
                    assert (hs,gs)==(h,g)
                    assert gamma16(d,hs,gs)==gamma16(joined,h,g)
    assert nonzero==int(ptrue)
    return count,nonzero,fs,occ,trials

def constants():
    assert F(8**3,3*5*7)<9
    assert 1+39*logbounds(2)[1]<29
    assert 13+159==172 and 3*39>100
    # 9/8 * 2*(log X + 2)/sqrt X < 2^-13.
    assert (F(9,8)*2*(39*logbounds(2)[1]+2)*(1<<13))**2<1<<39
    for n in range(3,20000,2):
        S=sum(psi(d) for d in ds(n))
        harm=sum(F(1,k) for k in ds(n))
        assert S<=n*harm*harm
        assert 8**len(fac(n))<=9*n
    print('9999 odd moduli, error and degree constants PASS')

if __name__=='__main__':
    constants()
    cols=[0]*5
    for M in list(range(3,66,2))+[75,81,91,99,105,117,125,135,165,189,225,315]:
        vals=run(M,fk.is_inert(2*M+1),M<=105 or M in (135,165,225,315))
        cols=[u+v for u,v in zip(cols,vals)]
    print('forms, true primes, formal tests, formal hits, one-sided hits',*cols,'PASS')
