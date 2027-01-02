"""Here: python3 -I -B -S code/productsieve.py"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm, prod
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from primeindex import fk, fac, phi, mu, logbounds, expbounds


def constants():
    lo, hi = expbounds(F(-1, 4), 30)
    lo, hi = lo / 2, hi / 2
    assert F('.38940039') < lo < hi < F('.38940040')
    a, b = (lo + F('.5')) / 3, (hi + F('.5')) / 3
    e = F(1, 2**18)
    assert a > F('.29646') and b+e < F('.29648')
    assert F('.5') - b - F(17, 16)*e > F('.2035')
    assert 1-b-2*e-hi > F('.3141')
    assert 1-b-F(2, 2**20) > F('.70353')
    assert hi+F(1, 2**20) < F('.389402')
    assert 2*a-F('.5') > F('.092') and a-(hi+e)/2 > F('.10')
    assert F('8.05')*4*4*3/(6*F('.389')**2) < 500
    M = F(9999, 10000)
    assert F(1, 8)-M/hi+e/(2*lo**2) < F('-2.43')
    # Majorize products linearly in eps over the entire range 0 < eps <= 2^-18.
    assert F(11, 10000)+10*e/10**8 < F('.0012')
    assert F('.25')*F('.0012') - F('2.43') < -F(8, 4)-F(1, 8)
    assert F(16, 200) < F(1, 4)
    assert F('.75')-a+3*e/100 < F('.454')
    for k in (18, 19, 20, 24, 40, 80, 100, 128):
        eps = F(1, 2**k)
        eta = eps/10000
        alpha = eps/200
        assert 200*2**k+10*k+100 < 2**(4*k-1)
        assert (alpha/4)*F('.68')*2**(4*k) >= logbounds(400/alpha**2)[1]
        top = ((1+10*eta)*(1+eta)/(F('.25')-eps/8)
               * (F(1, 4) + logbounds(1+eps/8, 90)[1]
                  - logbounds(1+(eps-eta)/hi, 90)[0]))
        assert top < 1-8*eps
        print('k, floor of 1000*(1-upper)/eps', k, (1-top)*1000//eps)
    print('constants PASS')


def divide(a,b):
    r = list(a)
    assert b[-1] == 1
    q = [0]*(len(a)-len(b)+1)
    for i in reversed(range(len(q))):
        q[i] = r[i+len(b)-1]
        for j,c in enumerate(b):
            r[i+j] -= q[i]*c
    return q, r


@lru_cache(None)
def cyclo(n):
    q = [-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if not n%d:
            q,r = divide(q,cyclo(d))
            assert not any(r)
    assert len(q)-1 == phi(n)
    return q


@lru_cache(None)
def units(p):
    for g in range(2,p):
        table = {pow(g,i,p):i for i in range(p-1)}
        if len(table) == p-1:
            return table
    raise AssertionError(p)


def characters(t, axes, actual):
    # Compute the sum of four transforms exactly in Z[x]/Phi_N(x).
    primes = list(fac(t))
    orders = [p-1 for p in primes]
    N = lcm(*orders)
    residues = [Counter(v%t for v in a if gcd(t,v)==1) for a in axes]
    counts = [0]*N
    choices = 0
    for indices in product(*(range(d) for d in orders)):
        def power(v):
            return sum(i*units(p)[v%p]*(N//d)
                       for i,p,d in zip(indices,primes,orders)) % N
        poly = {power(-6):1}
        for tab in residues:
            points = Counter()
            for v,m in tab.items():
                points[power(v)] += m
            out = Counter()
            for (i,a),(j,b) in product(poly.items(),points.items()):
                out[(i+j)%N] += a*b
            poly = out
        if not any(indices):
            assert not any(poly[i] for i in poly if i) and poly[0]==prod(sum(a.values()) for a in residues)
        for i,c in poly.items():
            counts[i] += c
        choices += 1
    assert choices == phi(t)
    counts[0] -= choices*actual
    _,rem = divide(counts,cyclo(N))
    assert not any(rem)
    return choices


def boxes():
    primes = fk.primes_upto(101)
    mods = (1,5,7,11,13,17,19,35,55,65,77,85,91,119,143,187)
    tests=chars=terms=tuples=hits=0
    for L,Z,R,S in ((17,5,7,6),(23,7,11,20),(29,13,17,34)):
        axes = [[p for p in primes if a<p<=b] for a,b in
                ((L,2*L),(Z,2*Z),(R,5*R))]+[[x for x in range(S+1,2*S+1) if x%2]]
        ns = [6*prod(w)+1 for w in product(*axes)]
        tuples += len(ns)
        count = sum(fk.is_inert(n) for n in ns)
        assert count and all(n%4==3 for n in ns)
        hits += count
        @lru_cache(None)
        def N(t):
            return sum(n%t==0 for n in ns)
        for t in mods:
            chars += characters(t,axes,N(t))
            m = sum(gcd(t,v)==1 for v in axes[-1])
            assert abs(m-F(S*phi(t),2*t)) <= 2*2**len(fac(t))
        for z in (5,7,13,19,26,35,49):
            ds = [d for d in range(1,z+1) if gcd(d,6)==1 and mu(d)]
            H = {d:F(1,phi(d)) for d in ds}
            G = sum(H.values())
            assert G >= sum(F(1,n) for n in range(1,z+1) if gcd(n,6)==1) >= logbounds(z)[1]/3
            weights = {d:d*sum(H[v]*mu(v//d)*mu(v) for v in ds if v%d==0)/G for d in ds}
            assert weights[1]==1 and max(map(abs,weights.values()))<=1
            base = score = F(0)
            for a,b in product(ds,repeat=2):
                t = lcm(a,b)
                base += weights[a]*weights[b]/t
                score += weights[a]*weights[b]*N(t)
                terms += 1
            direct = Counter(tuple(d for d in ds if n%d==0) for n in ns)
            assert base*G==1 and score>=count
            assert score==sum(c*sum(weights[d] for d in s)**2 for s,c in direct.items())
            tests += 1
    print('box tuples, prime tuples, characters, sieve tests, pairs',tuples,hits,chars,tests,terms,'PASS')


def positions():
    # Wider, short integer ranges for testing the decomposition, not a GRH test.
    for j in (18,20,22,24,26):
        X = 1<<j
        L,Z,H = 1<<(3*j//10),1<<(j//5),1<<(39*j//100)
        split = [0]*4
        unique = set()
        switched = 0
        for ell,d in product([p for p in fk.primes_upto(2*L) if p>L],
                             [p for p in fk.primes_upto(2*Z) if p>Z]):
            m = 3*ell*d
            for w in range(X//(2*m)+1, X//m+1):
                p = 2*m*w+1
                if not fk.is_inert(p):
                    continue
                assert X<p<=2*X and w%2
                if gcd(w,ell*d)>1:
                    split[0] += 1
                    continue
                D = m*w//ell
                fs = fac(D)
                q = max(fs)
                assert q>Z and D*ell==(p-1)//2
                if q**fs[q]<=H:
                    split[1] += 1
                    unique.add(p)
                elif fs[q]>=2:
                    split[2] += 1
                    assert w%q**fs[q]==0
                else:
                    split[3] += 1
                    v = w//q
                    assert p==6*ell*d*q*v+1 and v%2 and 1<=v<=X//(3*L*Z*H)
            for v in range(1,X//(3*L*Z*H)+1,2):
                for s in fk.primes_upto(X//(m*v)):
                    p = 2*m*v*s+1
                    if s>H and X<p<=2*X and gcd(v*s,ell*d)==1 and fk.is_inert(p):
                        assert qmax(v*s*d)==s and v%s
                        switched += 1
        assert switched == split[3] and unique
        print('j, square, kept, high-power loss, switched, unique', j, *split, len(unique),'PASS')


def qmax(n):
    return max(fac(n))


if __name__ == '__main__':
    constants()
    boxes()
    positions()
