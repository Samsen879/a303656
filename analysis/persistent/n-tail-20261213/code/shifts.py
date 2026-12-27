#!/usr/bin/env python3
"""Here: python3 -I -B code/shifts.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil,comb,gcd,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from energy import fk,fac,divisors


def phi(d):
    return prod((p-1)*p**(k-1) for p,k in fac(d).items())


def dist(t,d,M):
    f=F(1)
    for q,k in fac(d).items():
        m=fac(gcd(d,t)).get(q,0)
        if m>=k:f*=F(max(0,M-k),M)
        elif m>=M:return F(0)
        else:f*=F(1,M*phi(q**(k-m)))
    return f


def shift_formula(p,t,swap,M):
    X,Y=(25,9) if swap else (9,25)
    g=fk.order(Y,p)
    r=fk.order(X*pow(Y,-t,p)%p,p)
    assert r>1 and (pow(X,r,p)-pow(Y,t*r,p))%p==0
    assert (p-1)%(2*r)==0
    w=F(1,phi(r))
    if g%r:return F(0),r
    for q,e in fac(g).items():
        u=fac(r).get(q,0)
        w*=F(int(e-u<M),M) if u else F(max(0,M-e),M)
    assert w<=F(1,phi(r)*M**len(fac(r)))
    return w,r


def density(S,M):
    return prod(F(q**(M+1),(q-1)**2*M) for q in S)


def check_real():
    n=0
    positive=0
    lengths=set()
    for p in fk.primes_upto(10000):
        if not fk.is_inert(p):continue
        h,j=fk.periods(p)
        D=lcm(h,j)
        if D>125:continue
        lengths.add(D)
        inv=pow(2,-1,D)
        for swap,t in product((0,1),repeat=2):
            valid=Counter()
            for A in range(D):
                if gcd(D,A)>1:continue
                for T in range(D):
                    B=(A*t+T)%D
                    u,v=(B,A) if swap else (A,B)
                    if pow(9,u,p)!=pow(25,v,p):continue
                    valid[T]+=1
                    for c,d in fk.CLASSES:
                        i=(u-c)*inv%h
                        k=(v-d)*inv%j
                        z=(pow(3,c+2*i,p)+pow(5,d+2*k,p))%p
                        assert (not z)==(pow(3,c*h,p)*pow(5,d*j,p)%p==p-1)
            for M in (1,2,3,7):
                n+=1
                a,r=shift_formula(p,t,swap,M)
                row=[dist(T,D,M) for T in range(D)]
                assert sum(row)==1
                assert D*D*max(row)/phi(D)<=density(fac(D),M)
                assert a==sum(w*valid[i] for i,w in enumerate(row))/phi(D)
                if a:positive+=1
    print('p<=10000 D<=125: shifts',n,'positive before signs',positive,'distinct D',len(lengths))
    # c=00 and p=7 on the unit diagonal gives a nonzero obstruction.
    for A in [1,2]:
        i=A*2%3
        assert (pow(9,i,7)+pow(25,i,7))%7==6
    for M in [1,2,3,50]:
        assert dist(0,3,M)==F(M-1,M)


def bound(s,K,M):
    # H_K <= bit_length(K) by dyadic intervals.
    a=F(s*K.bit_length(),M)
    a+=sum(F(comb(s,t)*t*K**(t-1),(t-1)*M**t) for t in range(2,s+1))
    return F(13,4)*a


def budget(s,K):
    u=1
    while bound(s,K,u)>=F(1,4):u*=2
    a=0
    while u-a>1:
        b=(a+u)//2
        if bound(s,K,b)<F(1,4):u=b
        else:a=b
    assert bound(s,K,u)<F(1,4) and (u==1 or bound(s,K,u-1)>=F(1,4))
    return u


def raw(S,K,M):
    n=prod(q**K for q in S)
    w=F(0)
    for r in divisors(n):
        if r==1:continue
        v=max(fac(r).values())
        w+=F(1,M**len(fac(r))*v)
    return w


def nonzero():
    nn=0
    masses=Counter()
    axes=Counter(),Counter()
    for p in fk.primes_upto(18000):
        if not fk.is_inert(p):continue
        h,g=fk.periods(p)
        a=h*g
        if a<300**3:continue
        # x^h and (1-x)^g index the two cosets exactly.
        vals=Counter((pow(t,h,p),pow(1-t,g,p)) for t in range(2,p))
        n=max(vals.values())
        assert (20*(p*n-4*a))**3<=(41*p)**3*a
        nn+=1
        masses[lcm(h,g)]+=F(1,p)
        axes[0][h]+=1
        axes[1][g]+=1
    assert nn and all(d*w*w<=1 for d,w in masses.items())
    assert all(n<2*d for f in axes for d,n in f.items())
    assert F(41,20)*2+4<10 and 240**12>300**3
    print('nonzero coset pairs p<=18000, hg>=300^3:',nn,'primes,',len(masses),'common periods')


def test():
    assert 34**4<3**13 and F(13,4)*(F(1,16)+F(1,992))<F(21,100)
    assert 6**6<3*5**6
    for s,S in enumerate(([3],[3,5],[3,5,7],[3,5,7,11]),1):
        for K in range(1,9):
            for M in (1,2,7,19):
                assert raw(S,K,M)*F(13,4)<=bound(s,K,M)
        for t in range(2,s+1):
            for K in range(1,55):
                b=sum(F(j**t-(j-1)**t,j) for j in range(1,K+1))
                assert b<=F(t*K**(t-1),t-1)
    print('s,K,M,B (sufficient when h*g >= 2^B)')
    for S in [[3],[3,5],[3,5,7],[3,5,7,11]]:
        s=len(S)
        for K in [10**4,10**6,10**9,10**12]:
            M=budget(s,K)
            # Lambda <= rad(S)^M for M>=1. Bound log2 X by the upward dyadic length of each factor.
            B=12*((40*6**s).bit_length()+M*prod(S).bit_length())
            print(s,K,M,B)


if __name__=='__main__':
    assert __debug__
    check_real()
    nonzero()
    test()
