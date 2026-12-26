#!/usr/bin/env python3
"""Replay from wall-20261223: python3 -I -B -S code/early.py"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from cover import fk
from shared import divs, project


def cutoff(p,S,c,z,stats):
    h,g = fk.periods(p)
    D,K = lcm(h,g),h*g
    u = prod(q**v for q,v in fk.factorize(gcd(h,g)).items() if q>=S)
    r = prod(q**v for q,v in fk.factorize(D).items() if q<S)
    sol = fk.fibre(p,c,z)
    for d in divs(r):
        G,cells = project(h,g,d,sol)
        assert G**2*D*u <= d**3*K
        v = F(G*max(cells.values(),default=0),K)
        if z:
            assert max(v-F(4,p),0)**3*K*D*u<=125*d**3
        else:
            assert v*D<=d
        stats["projections"] += 1
    for q in fk.support(p):
        if q>=S:
            assert (p-1)//(2*q)%r==0
    return sol


def trial(panel,early,c,mode,S,m,Cnt):
    # One real stopping tree.  Each node is a pair modulo M.
    D = {p:lcm(*fk.periods(p)) for p in panel}
    N = lcm(*D.values())
    primes = sorted(fk.factorize(N))
    U = [p for p in early if max(fk.support(p))>=S]
    assert U
    high = {p:tuple(q for q in fk.support(p) if q>=S) for p in U}
    R = max(map(len,high.values()))
    eta = F(1,6)
    C = next(i for i in range(1,4*R+1) if i**(m-1)>=4*R)
    t,K = m*C,6*m*C
    sol = {}
    for j,p in enumerate(panel):
        z = (3**c[0]+5**c[1])%p if mode==1 or (mode==2 and j%2) else 0
        sol[p] = cutoff(p,S,c,z,Cnt)
    def counts(M):
        out = {}
        for p in panel:
            h,g = fk.periods(p)
            a,b = gcd(M,h),gcd(M,g)
            G,ch = project(h,g,M,sol[p])
            scale = N*N*G//(h*g)
            out[p] = (a,b,{key:v*scale for key,v in ch.items()})
        return out
    def at(T,p,x,y):
        a,b,ch = T[p]
        return ch.get((x%a,y%b),0)
    M, T = 1,counts(1)
    alive = {(0,0):F(1)}
    paid = base = alarm = forcedmoment = F(0)
    V0 = None
    for q in primes:
        B = q**fk.factorize(N)[q]
        post = counts(M*B)
        nextalive = {}
        k = {p:sum(ell>=q for ell in high[p]) for p in U}
        here = [p for p in U if q in high[p]]
        future = {ell:[p for p in U if ell in high[p]] for ell in primes if ell>q and ell>=S}
        finish = [p for p in panel if max(fk.support(p))==q]
        weighted = F(0)
        for (a,b),mass in alive.items():
            old = {p:K**k[p]*at(T,p,a,b) for p in U}
            Z = sum(old[p] for p in here)
            futureV = sum(sum(old[p] for p in ps)**m for ps in future.values())
            before = futureV+Z**m
            weighted += mass*before
            survivors = []
            after = ordinary = flags = fire = 0
            for x in range(a,M*B,M):
                for y in range(b,M*B,M):
                    W = sum(K**(k[p]-1)*at(post,p,x,y) for p in here)
                    cut = W*t>Z
                    fire += int(cut)
                    if cut and any(k[p]>1 and at(post,p,x,y) for p in here):
                        Cnt["before last"] += 1
                    hits = [p for p in finish if at(post,p,x,y)]
                    usual = any(p not in U for p in hits)
                    ordinary += usual
                    if not cut and any(p in U for p in hits):
                        assert Z>=t*N*N
                        Cnt["late hits"] += 1
                    if hits or cut:
                        flags += 1
                    else:
                        survivors.append((x,y))
                        after += sum(sum(K**(k[p]-int(p in here))*at(post,p,x,y)
                                         for p in ps)**m for ps in future.values())
            assert 6*fire<=B*B
            cost = max(0,F(4*flags-B*B,3*B*B))
            assert cost<=1 and (cost==1)==(not survivors)
            step_base = max(0,(F(ordinary,B*B)+eta-F(1,4))*F(4,3))
            step_alarm = int(Z>=t*N*N)
            assert cost<=step_base+step_alarm
            paid += mass*cost
            base += mass*step_base
            alarm += mass*step_alarm
            forcedmoment += mass*Z**m
            Cnt["parents"] += 1
            Cnt["forced"] += fire
            Cnt["positive"] += cost>0
            cond = F(1)-cost
            if survivors:
                cond /= len(survivors)
                assert cond*B*B <= F(4,3)
                for w in survivors:
                    nextalive[w] = mass*cond
            if q>=S:
                assert 4*cond*after<=4*before-3*Z**m
        if q>=S and V0 is None:
            V0 = weighted
        alive,M,T = nextalive,M*B,post
        assert paid+sum(alive.values())==1
    assert paid<=base+alarm
    assert alarm*(t*N*N)**m <= forcedmoment <= F(4,3)*V0
    for x,y in alive:
        assert all(not at(T,p,x,y) for p in panel)
    Cnt["trees"] += 1
    Cnt["avoiders"] += len(alive)


def bounds():
    assert F(9771,10000)**2/F(99,100)+2*625**6*F(1,10**5)**7+2*F(1,10**5)<F(965,1000)
    assert 990+8+1+1==1000
    for k in (1,10,100,1000):
        rho = F(1,10**12*k**4)
        m = 24/rho
        assert 1-m*rho/8==-2
        assert rho-3*rho/10>=rho/2
        w = F(1,k*(k+1))
        count = 10/rho+1
        eta = w/(5000*count)
        assert eta*count==w/5000
    print("powers and joint budget PASS")


if __name__=="__main__":
    bounds()
    stats=Counter()
    for panel,U in [((7,11,31,43,71,211),(43,71,211)),
                    ((7,11,23,31,67,331),(31,331))]:
        for c,mode,S,m in product(fk.CLASSES,range(3),(3,5),(2,4)):
            trial(panel,U,c,mode,S,m,stats)
    print(dict(stats))
    assert stats["forced"] and stats["before last"] and stats["positive"]
