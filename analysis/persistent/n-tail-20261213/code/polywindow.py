#!/usr/bin/env python3
"""Replay: python3 -I -B -S code/polywindow.py"""
import sys
from fractions import Fraction as F
from itertools import product
from math import gcd, prod, comb, lcm, isqrt
from pathlib import Path
from resource import RLIMIT_AS, setrlimit
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk, divisors
from kummer import mu,phi

def crt(a,m,b,n):
    return a+m*((b-a)*pow(m,-1,n)%n)

def directions(t,u):
    def local(p,j):
        for i in range(p**j):yield 1,i
        for i in range(0,p**j,p):yield i,1
    for (a,b),(x,y) in product(local(3,t),local(5,u)):
        yield crt(a,3**t,x,5**u),crt(b,3**t,y,5**u)

def independent(U,V):
    assert gcd(gcd(U,V),15)==1
    for r,s in product(range(15),repeat=2):
        if gcd(U*s-V*r,15)==1:return r,s
    assert False

def rad(D,X,Y):
    U,V=X,(-Y)%D
    r,s=independent(U,V)
    return (3**U*5**V,3**r*5**s)

def inverse():
    count=accept=special=0
    for a,b in ((1,1),(2,1),(1,2),(2,2)):
        D=3**a*5**b
        table={(A,B):rad(D,A,B) for A,B in directions(a,b)}
        assert len(table)==8*D//5
        for m in range(1,441):
            p=1+2*D*m
            if not fk.is_prime(p): continue
            x,y=pow(9,m,p),pow(25,m,p)
            h,g=fk.order(x,p),fk.order(y,p)
            found=0
            for (A,B),(gamma,tau) in table.items():
                if pow(gamma,(p-1)//D,p)!=1:continue
                count+=1
                assert pow(x,A,p)==pow(y,B,p)
                good=sum(mu(v) for v in divisors(15) if pow(tau,(p-1)//v,p)==1)
                assert good==int(lcm(h,g)==D)
                if good:
                    found+=1
                    if gcd(m,30)==1:
                        accept+=1
                        special+=int(h!=D and g!=D)
                        E=crt(1,2*D,0,m)
                        assert fk.order(pow(9,E,p),p)==h
                        assert fk.order(pow(25,E,p),p)==g
                        assert (pow(3,E*(A+(A%2==0)*D),p)+pow(5,E*(B+(B%2)*D),p))%p==0
            assert found==int(lcm(h,g)==D)
        for t in (1,7,11*13,7*17*37):
            assert sum(F(mu(v)*mu(c),phi(2*D*t*c)*D*v)
                  for v,c in product(divisors(15),divisors(30)))==F(4,15*D**2*phi(t))
    assert special
    print("radical conditions",count,accept,special)

def trunc(n,k):
    return sum((-1)**j*comb(n,j) for j in range(k+1))

def costs(U,V):
    return prod(U)-sum((x-y)*prod(U[:i]+U[i+1:]) for i,(x,y) in enumerate(zip(U,V)))

def sieve():
    count=negative=0
    for cuts in ((0,2,4,6),(2,2,2,2),(4,6,8,10)):
        for n in product(range(12),repeat=4):
            big=[trunc(x,k) for x,k in zip(n,cuts)]
            small=[trunc(x,k+1) for x,k in zip(n,cuts)]
            lower=costs(big,small)
            assert lower<=int(not any(n))<=prod(big)
            count+=1
            negative+=int(lower<0)
    # Partition via squared powers, with no floating endpoints.
    for z in (7,60,3600,579200,10**6):
        prime=[True]*(z+1)
        for v in range(2,isqrt(z)+1):
            if prime[v]:
                for j in range(v*v,z+1,v):prime[j]=False
        groups={}
        for ell in range(7,z+1):
            if not prime[ell]:continue
            i=0
            while ell**(2<<i)<=z:i+=1
            groups.setdefault(i,[]).append(ell)
        for row in groups.values():
            # A rational upper bound with fixed denominator.
            assert sum((10**10+ell-2)//(ell-1) for ell in row)<=4*10**10
    # Independent probability model for the lower and upper polynomials.
    def trunc_real(row,k):
        co=[F(1)]+[F(0)]*k
        for q in row:
            for j in range(k,0,-1):co[j]-=co[j-1]/(q-1)
        return sum(co)
    for cuts in ((0,2,4),(2,4,6),(4,6,8)):
        rows=([67,71,73,79,83,89],[19,23,29,31,37,41,43,47,53,59,61],[7,11,13,17])
        U=[trunc_real(row,c) for row,c in zip(rows,cuts)]
        V=[trunc_real(row,c+1) for row,c in zip(rows,cuts)]
        target=prod(F(q-2,q-1) for row in rows for q in row)
        assert costs(U,V)<=target<=prod(U)
    assert F(3**8,8**101)*F(64,63)<F(1,100)
    assert sum(F(101+2*i,2**i) for i in range(100))<206
    print("Brun polynomials",count,negative)

def real():
    used=set()
    for a,b in ((1,1),(2,1),(1,2)):
        D=3**a*5**b
        todo={(A,B):rad(D,A,B) for A,B in directions(a,b)}
        tot=len(todo)
        for m in range(10**7//(2*D)+1,3000000):
            if gcd(m,30)!=1 or m in used or not fk.is_prime(m): continue
            p=1+2*D*m
            if not fk.is_prime(p):continue
            x,y=pow(9,m,p),pow(25,m,p)
            if lcm(fk.order(x,p),fk.order(y,p))!=D:continue
            if pow(9,D,p)==1 or pow(25,D,p)==1:continue
            hit=next(((A,B) for A,B in todo if pow(x,A,p)==pow(y,B,p)),None)
            if hit is None:continue
            assert all(p%i for i in range(2,isqrt(p)+1))
            gamma,tau=todo.pop(hit)
            assert pow(gamma,(p-1)//D,p)==1
            assert all(pow(tau,(p-1)//q,p)!=1 for q in (3,5))
            h,g=fk.periods(p)
            assert lcm(h,g)==D*m and min(h,g)>=m
            assert all(m%i for i in range(2,isqrt(m)+1)) and p>10**7
            for e in divisors(D):
                A,B=hit
                assert pow(x,A*(D//e),p)==pow(y,B*(D//e),p)
            used.add(m)
            if not todo:break
        assert not todo
        print("all directions",D,tot,m)

def constants():
    for n in (10**8,10**10,10**15,10**30):
        Q=2**20*n
        assert 5+4946*n<Q
        assert 31*Q+6*(Q+1)-88*(Q+1)<-40*Q
        assert 13*Q+Q-2**15*Q < -120*Q
        assert (2**360*n**3*(24*n)**15).bit_length()<9*n
        assert (2*n*n).bit_length()*4<n
        assert 5**8*2 < 9**8 and 24*n>=3**8
    print("polynomial-window endpoints OK")

if __name__=="__main__":
    assert __debug__
    setrlimit(RLIMIT_AS,(128<<20,128<<20))
    constants()
    inverse()
    sieve()
    real()
