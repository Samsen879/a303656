#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/reserve.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import factorial, gcd, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from switch import fk, phi, square, divs


def constants():
    v = F(1, 10000)
    u = v / 2**256
    delta = u/10
    lo = (F(1, 2)-3*delta/2-9*v/10)/10000
    assert u < lo < lo+delta/1000000 < 85*v/100
    assert F(489,1000)+v < F(49,100)
    assert F(1, 2)-3*delta/2-F(489,1000)-v-delta/8 > F(1,100)
    assert F(1, 2)-3*delta/2-F(489,1000)+delta/8 < F(12,1000)
    assert delta/8+2*delta/100 < delta/2
    assert F(48,100)*(1+u/100) < F(1,2)
    assert F(69,100)*256-3 > 167
    assert F(1,167) < F(6,1000)
    assert sum(F(225,1000)**j/factorial(j) for j in range(6)) > (F(1,2)+2*delta)*F(5,2)
    assert 1-F(231,240) > F(1,40)
    assert v/10 < F(1,1000)
    print("parameters", u, delta, "OK")


def sieve():
    # 6*s = 2*B*7, B = 3*5. Filter q,L,R via qLR = 23 mod 30.
    B = 15
    a = 47
    z = 71
    lam, c = square(z, 35)
    primes = (11,13,17,19,23,29,31,37,41,43,47)
    selectors = list(combinations(primes,2))
    hall = sum(F(1,p) for p in primes)
    tests = nonunit = 0
    Q = (53,59,67,79)
    for q,(d,g) in product(Q, selectors):
        b = d*g
        t0 = (a-1)//2 * pow(q*b,-1,2*B) % (2*B)
        lo, hi = 500, 1500
        rs = [r for r in range(lo+1,hi+1) if r%(2*B)==t0]
        assert all((1+2*q*b*r)%(4*B)==a for r in rs)
        assert len(rs) in (33,34)
        for r in rs:
            p = 1+2*q*b*r
            left = sum(t for k,t in lam.items() if p%k == 0)**2
            right = sum(t for k,t in c.items() if p%k == 0)
            assert left == right and left >= fk.is_prime(p)
            nonunit += int(gcd(q*b,r) > 1)
            tests += 1
    assert sum(y/k for k,y in c.items()) <= F(2*B*7,phi(2*B*7))/sum(F(1,j) for j in range(1,z+1))
    count = 0
    for k in c:
        ff = fk.factorize(k)
        assert gcd(k,2*B*7)==1
        H = sum(F(1,p) for p in primes if k%p)
        H2 = sum(F(1,p*p) for p in primes if k%p)
        main = 1-2*H/hall+(H*H+H-H2)/(hall*hall)
        for t0 in range(1,2*B):
            if gcd(t0,2*B) != 1:
                continue
            rs = [r for r in range(lo+1,hi+1) if r%(2*B)==t0 and gcd(r,k)==1]
            cur = sum((1-sum(r%p==0 for p in primes)/hall)**2 for r in rs)
            # Exact expansion, the permitted classes in the fixed progression.
            exact = len(rs)-2*sum(sum(r%p==0 for r in rs) for p in primes)/hall
            exact += sum(sum(r%p == r%q == 0 for r in rs)
                         for p,q in product(primes,repeat=2))/hall**2
            assert cur == exact
            err = cur-F(hi-lo,2*B)*F(phi(k),k)*main
            assert abs(err) <= len(divs(ff))*(1+len(primes)/hall)**2
            count += 1
    print("unit class and square",tests,nonunit,"moduli",len(c),"weighted sums",count)


def profiles():
    X = 2**22
    pool = list(fk.primes_upto(43))[3:]
    assert pool[0]==7
    pos = {v:1<<i for i,v in enumerate(pool)}
    A, C = [], []
    data = Counter()
    for p in fk.primes_upto(2*X):
        if p<=X or p%60 != 47:
            continue
        data["progression"] += 1
        ff = fk.factorize((p-1)//2)
        if max(ff.values())>1 or max(ff)**5 > X**2:
            continue
        data["smooth squarefree"] += 1
        if min(fk.periods(p))**100 <= p**49:
            continue
        data["raw"] += 1
        for x,y,q in combinations(sorted(ff),3):
            for t,l in ((x,y),(y,x)):
                if t>23 or l>43 or q>257 or (l*q)**2>X or (l*q*t)**2<=p:
                    continue
                assert q==max(t,l,q) and (p-1)%(2*q*l*t)==0
                if q in pos:
                    A.append((p,pos[q]|pos[l]|pos[t]))
                else:
                    C.append((p,pos[l]))
    res = []
    for E in range(1<<len(pool)):
        a = {p for p,ss in A if ss&E==0}
        b = {p for p,ss in C if ss&E}
        res.append((max(len(a),len(b)),E,len(a),len(b)))
    m,U,a,b = min(res)
    assert m>0
    print("X", X, dict(data), "records", len(A), len(C),
          "primes", len(set(p for p,_ in A)), len(set(p for p,_ in C)))
    print("all E", len(res), "minimax", m, "multiplicity", sum(k==m for k,*_ in res),
          "first", [p for p in pool if U&pos[p]], a, b)


if __name__ == "__main__":
    constants()
    sieve()
    profiles()
