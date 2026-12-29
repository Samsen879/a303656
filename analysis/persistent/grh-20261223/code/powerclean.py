"""Here: python3 -I -B -S code/powerclean.py | cmp - code/receipts/powerclean.txt"""
from pathlib import Path
from fractions import Fraction as F
from math import gcd,lcm,prod,ceil
from itertools import product
from functools import cache
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from primeindex import fk,fac,phi,divisors,mu,expbounds,logbounds
from powercorr import all_roots

def constants():
    j=256
    x=2**j
    a,b=logbounds(2)
    delta=F(1,40)
    assert F('.69')<a<b<F('.70')
    assert 2*expbounds(delta)[1]<4 and expbounds(delta)[1]<2
    assert F(3*4*40,2048)<F(1,4)
    assert (b+delta)*expbounds((b+delta)/2)[1]<2
    assert F(257,256)**6<2
    err=8*b*j*(2048*j*(j+1))**2*(j+1)
    assert err<x and F(5,4)*a>F('.54') and F(4,5)*a>F('.54')
    assert F('.996')**2>F('.99') and F(1,x**3)<F('.004')
    print('combined tail at 256 divided by X^-5 up x1e55',ceil(10**55*err/x))

@cache
def H(m,e,b):
    return frozenset(a for a in range(1,m) if pow(a,e,m)==1 and (a-1)%b==0)
def make(m,u,v,e):
    rr=tuple(fac(m))
    def drop(z,x):
        return prod(r**max(0,fac(z).get(r,0)-fac(e).get(r,0))
                    for r,j in zip(rr,x) if j==2)
    for x in product(range(3),repeat=len(rr)):
        z=prod(r for r,j in zip(rr,x) if j)
        U,V=drop(u,x),drop(v,x)
        h=H(m,e,z)
        assert len(h)%2 and 1 in h and m-1 not in h
        assert all((a-1)%lcm(U,V)==0 for a in h)
        d=phi(m)*U*V
        assert d%len(h)==0
        yield (-1)**x.count(1),U,V,h,d//len(h)

def enumerations():
    tests=cancel=degrees=proper=allg=0
    for m in range(3,92,2):
        ds=tuple(d for d in range(1,m+1) if m%d==0)
        for e in (1,3,5,7,11,13,15,21,35):
            for u,v in product(ds,repeat=2):
                if lcm(u,v)!=m:continue
                terms=list(make(m,u,v,e))
                assert len(terms)==3**len(fac(m))<=m
                eq=0
                for a in range(1,m):
                    if pow(a,e,m)!=1:continue
                    t=sum(pow(a,h,m) for h in range(e))%m
                    count=gcd(t,u)*gcd(t,v)
                    eq+=count
                    if m<=23:
                        # Explicit semidirect product powers in the two root coordinates.
                        for i in range(u):
                            for j in range(v):
                                b,k,l=1,0,0
                                for _ in range(e):
                                    k,l,b=(i+a*k)%u,(j+a*l)%v,a*b%m
                                assert b==1 and (k,l)==(i*t%u,j*t%v)
                                hit=sum(s for s,U,V,r,d in terms if a in r and i%U==j%V==0)
                                assert hit==int(k==l==0);allg+=1
                    proper+=a!=1
                assert F(eq,phi(m)*u*v)==sum(F(s,d) for s,U,V,r,d in terms)
                degrees+=1;tests+=len(terms);cancel+=sum(s<0 for s,*_ in terms)
    print('rows, signed terms, negative, nontrivial a, group elements',degrees,tests,cancel,proper,allg)

@cache
def ok(l,n,u,v):
    t=l**n-1
    return t%lcm(u,v)==0 and pow(9,t//u,l)==pow(25,t//v,l)==1

def check():
    cases=levels=hits=removed=changed=cube=ctr=0
    ls=[l for l in fk.primes_upto(131) if l>=7 and l%4==3]
    ns=tuple(range(1,42,2))+(45,63,105)
    loc={n:[e for e in range(1,n+1,2) if n%e==0 and mu(e)] for n in ns}
    for m in (*range(3,96,2),121,169,205,273,315):
        ds=[i for i in range(1,m+1) if m%i==0]
        for u,v in product(ds,repeat=2):
            if lcm(u,v)!=m:continue
            lists={e:list(make(m,u,v,e)) for e in set(t for n in ns for t in loc[n])}
            for l in ls:
                if m%l==0:continue
                for n in ns:
                    cases+=1
                    direct=int(ok(l,n,u,v))
                    if m<=31 and n<=11:
                        assert direct==int(pow(l,n,m)==1 and all_roots(l,n,u,9)
                                           and all_roots(l,n,v,25))
                        ctr+=1
                    total=0
                    for e in loc[n]:
                        k=n//e;a=pow(l,k,m)
                        sign=sum(s for s,U,V,r,d in lists[e] if a in r and ok(l,k,U,V))
                        assert sign==direct
                        levels+=1;total+=mu(e)*sign
                        changed+=sign and a!=1
                    assert total==direct*(n==1)
                    hits+=direct;removed+=direct and n>1
                    if n==3 and u==v==m==l*l+l+1:
                        assert direct and not total
                        cube+=1
    assert cube and changed and removed
    print('prime powers, levels, hits, removed, nontrivial, cube rows, independent maps',
          cases,levels,hits,removed,changed,cube,ctr)
if __name__=='__main__':
    constants();enumerations();check();print('PASS')
