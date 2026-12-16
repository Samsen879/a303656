#!/usr/bin/env python3
"""Replay here with python3 -I -B code/depth.py"""
from fractions import Fraction as F
from math import gcd,isqrt,lcm,prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[3]/"wave4"/"tools"))
import fibrekit as fk


def spf(n):
    sieve=bytearray(b"\x01")*(n+1)
    sieve[:2]=bytes(2)
    for p in range(2,isqrt(n)+1):
        if sieve[p]:
            sieve[p*p::p]=bytes((n-p*p)//p+1)
    return sieve


def mob(d):
    f=fk.factorize(d)
    if any(x>1 for x in f.values()): return 0
    return (-1)**len(f)


def phi(d):
    return prod(p**(e-1)*(p-1) for p,e in fk.factorize(d).items())


def sieve_test(t,z,Y):
    ds=[d for d in range(1,z+1) if mob(d) and gcd(d,t)==1]
    G=sum(F(1,phi(d)) for d in ds)
    assert G>=sum(F(1,d) for d in range(1,z+1) if gcd(d,t)==1)
    lam={d:d*sum(F(mob(m//d)*mob(m),phi(m)) for m in ds if m%d==0)/G for d in ds}
    assert lam[1]==1 and all(abs(lam[d])<=d for d in ds)
    assert sum(lam[d]*lam[e]/lcm(d,e) for e in ds for d in ds)==1/G
    weighted=sum(sum(lam[d] for d in ds if (1+t*t*n)%d==0)**2 for n in range(1,Y+1))
    actual=sum((p:=1+t*t*n)>z and fk.is_prime(p) for n in range(1,Y+1))
    assert actual<=weighted<=Y/G+z**4


def linear_rank(mat,p):
    a=[row[:] for row in mat]
    r=0
    for j in range(len(a[0])):
        for i in range(r,len(a)):
            if a[i][j]%p: break
        else: continue
        a[r],a[i]=a[i],a[r]
        c=pow(a[r][j],-1,p)
        for i in range(r+1,len(a)):
            v=a[i][j]*c
            a[i]=[(x-y*v)%p for x,y in zip(a[i],a[r])]
        r+=1
    return r


def algebra_test():
    good=0
    for p in fk.primes_upto(5000):
        if p%9!=1 or pow(3,(p-1)//3,p)!=1: continue
        zs=[x for x in range(1,p) if (x**6+x**3+1)%p==0]
        ts=[x for x in range(1,p) if (x**3-3)%p==0]
        rows=[[pow(x,i,p)*pow(y,j,p)%p for i in range(6) for j in range(3)] for x in zs for y in ts]
        assert len(zs)==6 and len(ts)==3 and linear_rank(rows,p)==18
        good+=1
    assert good>0
    print("algebraic split, 18 independent rows",good)


def sample():
    X,Y=10**7,30*10**6
    Q=4097
    sieve=spf(Y)
    scale=10**15
    eligible=cubic=excluded=kept=harmonic=0
    labels=set()
    example=None
    for p in range(19+36*((X-19)//36+1),Y+1,36):
        if not sieve[p]: continue
        eligible+=1
        if pow(3,(p-1)//3,p)==1:
            cubic+=1
            continue
        fs=fk.factorize((p-1)//2)
        if any(q**(e//2)>=Q for q,e in fs.items()):
            excluded+=1
            continue
        assert fk.is_inert(p)
        h,g=fk.periods(p)
        assert h%9==0 and pow(-3,h,p)==1 and (3*pow(9,(h-1)//2,p)+1)%p==0
        order=lcm(h,g)
        assert (p-1)%order==0 and order%9==0
        exp,q=max((e,q) for q,e in fk.factorize(order).items())
        assert q<Q and 2<=exp<=15
        labels.add((exp,q))
        if not example: example=(p,h,g,exp,q)
        kept+=1
        harmonic+=scale//p
    assert eligible==kept+cubic+excluded and kept>0
    print("19 mod 36, cubes, excluded, selected, depth-last labels, floor harmonic *10^15",
          eligible,cubic,excluded,kept,len(labels),harmonic)
    print("example p,h,g,j,q",example)


if __name__=="__main__":
    assert __debug__
    assert F(1,12)-F(1,18)-F(56,4096)>F(1,72)
    for t in (3,9,11,17,49):
        for z in (1,7,15,30,45):
            sieve_test(t,z,1000)
    print("Selberg quadratic form and finite bounds PASS")
    algebra_test()
    sample()
