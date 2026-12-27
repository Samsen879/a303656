#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/whole.py"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import fk, root, points
from background import vectors, phi


def choices(c):
    return [v for v in range(c) if gcd(v*(v-1)*(v+1),c) == 1]


def remove(e,m):
    while gcd(e,m)>1:
        e //= gcd(e,m)
    return e


def local(p):
    n = (p-1)//2
    f = 3**fk.factorize(n).get(3,0)
    pieces = sorted((r**a for r,a in fk.factorize(n//f).items()),reverse=True)
    if len(pieces)<2:
        return
    a,b = pieces[:2]
    c = prod(pieces[2:])
    assert prod([f,a,b,c]) == n
    u = n//f
    proj = u*pow(u,-1,2*f)
    r,s = pow(3,proj,p),pow(5,proj,p)
    B,A,T = root(p,b),root(p,a),root(p,c)
    vs = choices(c)
    assert vs and len(vs)*3**len(fk.factorize(c)) >= c
    for v in vs:
        x,y = (r*B*T)%p,(s*A*pow(T,v,p))%p
        assert pow(x,proj,p) == r and pow(y,proj,p) == s
        h,g = fk.order(x*x%p,p), fk.order(y*y%p,p)
        assert (h,g)==(b*c*gcd(f,fk.periods(p)[0]),a*c*gcd(f,fk.periods(p)[1]))
        assert lcm(h,g)*f>=n and h*g*f*f*a*b>=n*n
        yield (p,f,a,b,c,v,x,y,h,g,len(vs))


def sample(k):
    X = 1<<k
    counts = Counter()
    freq, mass = Counter(),defaultdict(F)
    omega = Counter()
    for p in fk.inert_primes(X+1,2*X):
        row = list(local(p))
        if not row:
            continue
        counts["p"] += 1
        counts["C>1"] += row[0][4]>1
        counts["C repeated"] += any(j>1 for j in fk.factorize(row[0][4]).values())
        for p,f,a,b,c,v,x,y,h,g,nv in row:
            counts["slopes"] += 1
            for i,j in vectors(4):
                e = fk.order(pow(x,2*i,p)*pow(y,2*j,p)%p,p)
                assert e == lcm(gcd(e,f),a//gcd(j,a),b//gcd(i,b),c//gcd(i+v*j,c))
                if not i*j:
                    assert e in (h,g)
                    continue
                assert (e*i*j)%(a*b)==0 and max(abs(i),abs(j))**2*phi(e)**2>=a*b
                d = gcd(c,e)
                assert d == remove(e,a*b*f) and (i+v*j)%(c//d)==0
                if max(abs(i),abs(j))==1:
                    assert e%(a*b*c)==0
                freq[i,j,e] += 1
                counts["directions"] += 1
            if k <= 13 and c>1 and counts["fibres"]<8:
                for par in fk.CLASSES:
                    for target in (0,(x**par[0]+y**par[1])%p):
                        h1,g1,pts = points(p,par,target,(x,y))
                        assert (h1,g1)==(h,g)
                        if target==0:
                            assert len(pts) in (0,gcd(h,g))
                        assert all((pow(x,2*u+par[0],p)+pow(y,2*w+par[1],p))%p==target
                                   for u,w in pts)
                        counts["fibres"] += 1
        for (i,j,e),hits in freq.items():
            # One residue modulo c/d, hence at most d slopes.
            assert hits <= gcd(e,c)
            mass[i,j,e,f,a,b] += F(hits,nv)
            omega[f,a,b] = max(omega[f,a,b],len(fk.factorize(c)))
        freq.clear()
    for (i,j,e,f,a,b),val in mass.items():
        # For small primes >=5 local survival (r-3)/r >= 1/3.
        assert val <= 2*3**omega[f,a,b]
    counts["groups"] = len(mass)
    print("dyadic",k,dict(counts),flush=True)


def cost():
    big = F(9771,10000)**2 / F(99,100)
    near = 2*(F(5000,9)**6)*F(1,10**5)**7
    high = F(1,10**5)
    assert big + near + high < F(965,1000)
    for d in (F(1,4),F(1,5)):
        for a,b,c in product(range(21),repeat=3):
            x,y,z = (F(m,20) for m in (a,b,c))
            left = max(0,min(1,x+y+z)-d)/(1-d)
            right = x*x/(4*d*(1-d)*F(99,100))+2*y**7/(F(9,1000)*d)**6
            right += 2*z**4/(F(1,1000)*d)**3
            assert left <= right
    print("cost", big+near+high, "split",2*21**3)


if __name__=="__main__":
    cost()
    for k in (12,13,15,17):
        sample(k)
