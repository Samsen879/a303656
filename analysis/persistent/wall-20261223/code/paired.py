#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/paired.py"""
from collections import Counter
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk


def real(p,x,y):
    # x,y are a,b, so that A=2x, B'=2y+1.
    return (pow(3,2*x,p)+pow(5,2*y+1,p))%p


def point(D):
    return gcd(9**D-1,25**D-1)


def line(D,s):
    return gcd(5**D+1,abs(9-25**s))


def factors(n):
    assert n.bit_length()<=36
    return {p for p in fk.factorize(n) if fk.is_inert(p)}


def support():
    counts=Counter()
    for D in range(3,96,2):
        pts=factors(point(D))
        trials=set(fk.inert_primes(7,199))|pts
        for p in trials:
            h,g=fk.periods(p)
            # Cylinder test from three points.
            t=real(p,1,2)
            assert (p in pts)==(real(p,1+D,2)==t==real(p,1,2+D))
            assert (p in pts)==(D%lcm(h,g)==0)
            counts['point tests']+=1
            if p in pts:
                counts['witnesses']+=1
                for x in range(h):
                    for y in range(g):
                        assert real(p,x,y)==real(p,x+D,y)==real(p,x,y+D)
                        counts['point cells']+=1
        for s in range(1,D):
            if gcd(s,D)>1:
                continue
            hits=factors(line(D,s))
            assert hits<=pts
            counts['slopes']+=1
            if not hits:
                counts['empty']+=1
            if len(hits)>1:
                counts['several']+=1
            for p in trials:
                assert (p in hits)==(real(p,0,D//2)==real(p,D,D//2)
                                      ==real(p,1,s+D//2)==0)
                counts['line tests']+=1
                if p not in hits:
                    continue
                h,g=fk.periods(p)
                assert h==g and D%h==0
                counts['full' if h==D else 'proper']+=1
                assert pow(3,h,p) in (1,p-1)
                if pow(3,h,p)==p-1:
                    counts['other sign']+=1
                rows=dict(fk.fibre(p,(0,1),0))
                assert len(rows)==h
                for x in range(D):
                    y=(s*x+D//2)%D
                    assert rows[x%h]==y%h and real(p,x,y)==0
                    counts['line cells']+=1
    print('D=3,5,...,95',sorted(counts.items()))
    assert counts['other sign']>0


def allocation():
    D=33
    req=[('line',s) for s in (2,5,7,16)]+[('point',pair) for pair in ((1,0),(1,1),(12,4))]
    elig=[sorted(factors(line(D,t) if kind=='line' else point(D))) for kind,t in req]
    assert elig[1]==[7,23]
    primes=sorted(set().union(*elig))
    assert primes==[7,23,67]
    # All requests (including repetitions of a prime) are charged one unit.
    maxload=min(max(Counter(a).values()) for a in product(*elig))
    hall=max((len(S)+len(P)-1)//len(P) for mask in range(1,1<<len(req))
             for S in [[i for i in range(len(req)) if mask>>i&1]]
             for P in [set().union(*(elig[i] for i in S))])
    assert maxload==hall==3
    print('D=33',elig,'minimum integral load',maxload)
    tested=positive=conflicting=0
    for a in product(*elig):
        load=max(Counter(a).values())
        options={p:[] for p in primes}
        for p,(kind,t) in zip(a,req):
            options[p].append(0 if kind=='line' else real(p,*t))
        conflicting+=any(len(set(o))>1 for o in options.values())
        for x,y in product(range(D),repeat=2):
            n=sum((y-t*x-D//2)%D==0 if kind=='line' else (x,y)==t
                  for kind,t in req)
            # Enumerate the joint law by multiplying independent exact counts.
            den=prod(len(o) for o in options.values() if o)
            num=prod(len(o)-o.count(real(p,x,y)) for p,o in options.items() if o)
            tested+=1
            positive+=n>0
            assert num*load**n<=den*(load-1)**n
    print('assignments with conflicts',conflicting,'point checks',tested,positive)
    assert conflicting>0


if __name__=='__main__':
    support()
    allocation()
    print('PASS')
