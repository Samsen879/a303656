#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/packing.py"""
from collections import Counter
from functools import lru_cache
from math import prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import fk

# The total mass is 1. eps=1/1800. In units 1/7200 we have theta=1596.
W, U, E = 7200,399,4


def weight(g, x):
    return sum(x[i] for i in g)


def prefix(g, x, cap):
    taken, t = [], 0
    for i in g:
        taken.append(i)
        t += x[i]
        if t >= cap:
            return taken
    raise ArithmeticError((g,x,cap))


def subset(x, low, high):
    # All sums in the gap are tried, using an exact predecessor list.
    how = {0:[]}
    for i,v in enumerate(x):
        for t,g in tuple(how.items()):
            if low <= t+v <= high:
                return g+[i]
            if t+v < low and t+v not in how:
                how[t+v] = g+[i]


def solve(x):
    # x nonincreasing. Scaling by sum keeps all tests integral.
    t = sum(x)
    u = U*t
    x = [a*W for a in x]
    q = x[0]
    ids = list(range(len(x)))
    if q >= 1600*t:
        return [0], prefix(ids[1:],x,4*u), "large"
    if q >= 3*u:
        A = prefix(ids[1:],x,4*u)
        B = prefix(ids[1+len(A):],x,4*u)
        return A,B,"common"
    big = sum(v >= 2*u for v in x)
    if big >= 2:
        return ids[:2],prefix(ids[2:],x,4*u),"two"
    A = subset(x,4*u,5*u)
    if A is not None:
        return A,prefix([i for i in ids if i not in A],x,4*u),"gap"
    mid = [i for i in ids if u < x[i] < 2*u][::-1]
    k = len(mid)
    assert k >= 8 and big <= 1
    j = 3 if weight(mid[:3],x)>5*u else 4
    assert weight(mid[-j+1:],x)<4*u and weight(mid[:j],x)>5*u
    if not big:
        assert k >= (10 if j==3 else 14)
    else:
        assert k >= 9
    return mid[:j],mid[j:2*j],str(j)+"/"+str(big)


def allocate(x):
    t = sum(x)
    if 50*x[0]>23*t:
        return "wide"
    if W*x[0] < 1600*t and W*x[1]>U*t and W*(x[0]-x[1]) < 2*E*t:
        return "close"
    A,B,version = solve(x)
    a,b = weight(A,x),weight(B,x)
    assert not set(A).intersection(B) and len(set(A+B)) == len(A+B)
    assert W*min(a,b)>=4*U*t and 50*max(a,b)<=23*t
    rel = int(0 not in A+B)
    assert 1800*(a+b)+t <= max(900*t+1800*x[0],(3+rel)*1800*x[0]), (x,A,B)
    return A,B,version


def parts(n, hi):
    if not n:
        yield []
        return
    for top in range(min(n,hi),0,-1):
        for rest in parts(n-top,top):
            yield [top]+rest


def grid(n):
    C = Counter()
    for x in parts(n,23*n//50):
        res = allocate(x)
        C[res if isinstance(res,str) else res[2]] += 1
    print("grid",n,sum(C.values()),dict(sorted(C.items())),flush=True)


@lru_cache(None)
def bits(l):
    return (l**4096).bit_length()-1


def sample(k):
    X = 2**k
    for p in fk.inert_primes(X+1,2*X):
        n = (p-1)//2
        fac = fk.factorize(n)
        pieces = sorted((r**a for r,a in fac.items()),reverse=True)
        q = max(fac)
        if pieces[0] != q or pieces[0]**50 > n**23:
            continue
        res = allocate([bits(x) for x in pieces])
        if isinstance(res,str):
            continue
        A,B,v = res
        a,b = (prod(pieces[i] for i in I) for I in (A,B))
        c = n//(a*b)
        rel = int(c%q == 0)
        assert (a*b)*c == n
        # The raw masses were rounded. Verify the conclusions again using
        # the true weights log_n by exact integer powers.
        assert min(a,b)**600 >= n**133 and max(a,b)**50 <= n**23
        assert (a*b)**1800*n <= max(n**900*q**1800,q**((3+rel)*1800))
        yield p,a,b,c,v


def critical():
    C = Counter()
    for big, k in ((0,10), (0,14), (2100,9), (2500,12)):
        for i in range(1,6):
            d = (18000-big)//k
            arr = ([big] if big else [])+[d+21+i%5]+[d]*(k-2)+[d-21-i%5]
            arr[-1] += 18000-sum(arr)
            assert sum(arr) == 18000 and sorted(arr,reverse=True) == arr
            kind = allocate(arr)[2]
            C[kind] += 1
            assert kind == str(3 if k <= 10 else 4)+"/"+str(int(bool(big)))
    print("four critical families", dict(C))


if __name__ == "__main__":
    critical()
    for n in (36,48,56):
        grid(n)
    for k in (14,16,18,20,22):
        C = Counter()
        for p,a,b,c,v in sample(k):
            C[v] += 1
        print("dyadic", k, sum(C.values()), dict(sorted(C.items())), flush=True)
