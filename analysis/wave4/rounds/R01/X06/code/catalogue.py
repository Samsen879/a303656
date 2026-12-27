"""Independent exact-order catalogue using evaluated Möbius products."""
from functools import cache
from itertools import combinations
from math import gcd, isqrt, prod
import json
import sys


def small_factors(n):
    result=[]
    p=2
    while p*p<=n:
        if n%p==0:
            result.append(p)
            while n%p==0:
                n//=p
        p=3 if p==2 else p+2
    if n>1:
        result.append(n)
    return result


def rho(n):
    for c in (1,3,5,7,11,13,17,19):
        x=y=2
        for _ in range(125000):
            x=(x*x+c)%n
            y=(y*y+c)%n
            y=(y*y+c)%n
            g=gcd(x-y,n)
            if g==1:
                continue
            if g!=n:
                return g
            break
    raise ValueError(f"bounded factor search exhausted for {n}")


@cache
def prime_factors(n):
    if n==1:
        return ()
    for p in (2,3,5,7,11,13,17,19,23,29,31):
        if n%p==0:
            if n==p:
                return (n,)
            return tuple(sorted(set((p,)+prime_factors(n//p))))
    if n<100000:
        return tuple(small_factors(n))
    if all(pow(a,n-1,n)==1 for a in (2,3,5,7,11)):
        # Complete factorization of n-1, followed by an exact order-n-1 witness.
        factors=prime_factors(n-1)
        for a in range(2,81):
            if pow(a,n-1,n)==1 and all(gcd(pow(a,(n-1)//q,n)-1,n)==1 for q in factors):
                return (n,)
    d=rho(n)
    return tuple(sorted(set(prime_factors(d)+prime_factors(n//d))))


def cyclotomic(base,h,factors):
    groups=[[],[]]
    for size in range(len(factors)+1):
        for subset in combinations(factors,size):
            groups[size%2].append(base**(h//prod(subset))-1)
    numerator,denominator=map(prod,groups)
    polynomial,residue=divmod(numerator,denominator)
    assert residue==0
    return polynomial


def safe_order(base,h,p,factors):
    assert pow(base,h,p)==1
    for q in factors:
        while h%q==0 and pow(base,h//q,p)==1:
            h//=q
    return h


def main(start,end):
    result=[[],[]]
    for h in range(start,end+1,2):
        factors=small_factors(h)
        for i,base in enumerate((25,9)):
            other=34-base
            common=gcd(cyclotomic(base,h,factors),other**h-1)
            for p in prime_factors(common):
                if p<=3 or p%4!=3 or safe_order(base,h,p,factors)!=h:
                    continue
                order=safe_order(other,h,p,factors)
                result[i].append([p,order,h] if i==0 else [p,h,order])
    print(json.dumps(dict(start=start,end=end,forward=result[0],reverse=result[1])))


if __name__=="__main__":
    main(*map(int,sys.argv[1:]))
