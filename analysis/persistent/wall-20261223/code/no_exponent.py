#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/no_exponent.py"""
from collections import Counter
from math import gcd, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from cover import fk, points, root
from switch import panels, phi


def crt():
    n = 0
    for m in (1, 3, 5, 7, 9, 15, 25, 27, 35, 105):
        a = [u for u in range(3, 4*m, 4) if gcd(u,m) == 1]
        assert len(a)*2 == phi(4*m)
        for M in (5*7, 11*17, 13*19, 23*29):
            if gcd(M, 2*m) > 1:
                continue
            for u in a:
                r0 = (u-1)//2*pow(M,-1,2*m)%(2*m)
                assert r0%2 == 1
                for R in range(1,4*m+1):
                    assert ((1+2*M*R-u)%(4*m) == 0) == (R%(2*m) == r0)
                    n += 1
                for k in (1, 7, 11, 35):
                    if gcd(k,2*m) > 1:
                        continue
                    assert sum(gcd(r,k) == 1 for r in range(r0,r0+2*m*k,2*m)) == phi(k)
    print("progression tests", n)


def projection(p, x, T):
    # Projection to the T-torsion subgroup, gcd(T,(p-1)/T)=1.
    N = (p-1)//T
    assert gcd(T,N) == 1
    return pow(x,N*pow(N,-1,T),p)


def check_targets(p, x, y, h, g):
    # Enumerate the orbit representatives of all pairs.
    t = gcd(h,g)
    generator = pow(x*x,h//t,p)
    torbit = fk._coset(1,generator,t,p)
    which = [0]*p
    for i in range(1,p):
        if not which[i]:
            for u in torbit:
                which[i*u%p] = i
    answers = []
    for c in fk.CLASSES:
        row = fk._coset(pow(x,c[0],p),x*x%p,h//t,p)
        col = fk._coset(pow(y,c[1],p),y*y%p,g,p)
        assert len(row)*len(col) == lcm(h,g)
        hits = Counter(which[(a+b)%p] for a in row for b in col)
        assert sum(hits.values()) == lcm(h,g)
        zero = hits.pop(0,0)*t
        assert zero in (0,t)
        hh,gg,rows = points(p,c,0,(x,y))
        assert (hh,gg,len(rows)) == (h,g,zero)
        z,nz = hits.most_common(1)[0]
        assert len(points(p,c,z,(x,y))[2]) == nz
        assert nz <= min(h,g)
        assert sum(hits.values())*t+zero == h*g
        answers.append((zero,nz))
    return answers


def labels(k):
    out = Counter()
    examples = []
    for p, candidates in panels(k):
        cand = [(q,l,R,d) for q,l,R,ok,ds in candidates if ok for d in ds]
        if not cand:
            continue
        q,l,R,d = min(cand)
        n = (p-1)//2
        F = 3**fk.factorize(n)[3]
        A, B = n//(F*q*l*d), q*l
        assert n == F*A*B*d == lcm(F,A,B,d)
        assert n == 3*R*B
        assert max(fk.factorize(n)) == q
        a, b, t = [root(p,w) for w in (A,B,d)]
        # d>=5, v=2 avoids every nonzero direction in the unit square.
        x = projection(p,3,2*F)*a*t%p
        y = projection(p,5,2*F)*b*t*t%p
        for native, fake in ((3,x),(5,y)):
            for w in (2,F,2*F):
                assert projection(p,native,w) == projection(p,fake,w)
        h,g = fk.order(x*x%p,p),fk.order(y*y%p,p)
        assert h == gcd(fk.order(9,p),F)*A*d
        assert g == gcd(fk.order(25,p),F)*B*d
        assert lcm(h,g) >= n//F and gcd(h,g) <= F*d
        assert max(fk.factorize(h*g)) == q
        out["p"] += 1
        out["both"] += int(min(h,g)**2 > p)
        out["hg"] += int(h*g >= p)
        for i in range(-3,4):
            for j in range(-3,4):
                if gcd(i,j) != 1:
                    continue
                e = fk.order(pow(x,2*i,p)*pow(y,2*j,p)%p,p)
                assert (e%d != 0) == ((i+2*j)%d == 0)
                if i*j != 0:
                    assert (e*i*j)%(A*B) == 0
                    assert (max(abs(i),abs(j))*phi(e))**2 >= A*B
                    if max(abs(i),abs(j)) <= 1:
                        assert e*F >= n
                out["W"] += 1
        if k in (16,18) and len(examples) < 8 and h*g >= p:
            answers = check_targets(p,x,y,h,g)
            examples.append((p,h,g,answers))
            out["orbits"] += len(answers)*lcm(h,g)
    print(k, tuple(out[a] for a in ("p","both","hg","W","orbits")),
          len(examples), examples[:1], flush=True)


if __name__ == "__main__":
    crt()
    for k in (16,18,20,22,23):
        labels(k)
