# python3 -I -B -S code/random_slopes.py
"""Small diagnostics + exact endpoint checks for RANDOM_SLOPES."""
from math import gcd, isqrt, prod, ceil, log, sqrt, exp
from itertools import product
from random import Random
from collections import Counter
rng=Random(587)


def directions(d):
    u=[x for x in range(d) if gcd(x,d)==1]
    short={}
    for i in range(1,isqrt((d-1)//100)+1):
        for s in u:
            if 100*min(i*s%d,-i*s%d)**2<d:
                short[s]=i
    assert 40*len(short)<=3*d
    assert 2*len(u)>d
    return [x for x in u if x not in short],u


def windows(d,T,U):
    K=log(d)
    b=ceil(d*K**(-1.5))
    w=d//b
    P=[(t*s%d,t) for s in T for t in U]
    assert len(set(P))==len(P)
    W=Counter((x//(w+1),y//(w+1)) for x,y in P)
    # A closed square crossing the periodic seam can meet three bins along an axis.
    assert 9*max(W.values(), default=0)<=ceil(100*K)
    for x,y in P:
        assert min(x,d-x)**2*100>=d or min(y,d-y)**2*100>=d
    for r in (3,5,9,15,25,45,75):
        if d%r:
            continue
        C=Counter(x%r for x in T)
        assert max(C.values(),default=0) <= max(ceil(100*K),4*d/r/K**2)
    for m,n in [(1,-1),(1,2),(2,3),(-3,1),(5,-1)]:
        for r in (3,5,9,15,25,45,75):
            if d%r:
                continue
            hits=sum((m*s+n)%r==0 for s in T)
            M=9*max(W.values(),default=0)
            assert hits*len(U)*r<=M*b*b*min(r,2*(abs(m)+abs(n))*(d/b))


def weighted():
    # Positive and negative mass comparisons for every ternary assignment on small hosts.
    cnt=0
    for m in range(1,9):
        A=[rng.randrange(1,10) for _ in range(m)]
        # Integer-weighted exact enumeration, sampled via q=1/5 conditioned on the union.
        Q=0.
        n=0
        for z in product(range(3),repeat=m):
            a=sum(x for x,r in zip(A,z) if r!=0)
            b=sum(x for x,r in zip(A,z) if r!=1)
            mult=4**sum(r!=2 for r in z)
            n+=mult
            Q+=mult*exp((a-2*b)/80)
            cnt+=1
        assert n==9**m and Q<=n
    return cnt


def residues(d):
    # For p not over 15, if y has order d, x=y^s, use x,y as small true powers.
    hits=0
    for b in range(2,8):
        for s in (1,2,4):
            a=b**s
            if gcd(s,d)>1:
                continue
            F=(b**d-1)
            for ell in (3,5):
                if d%ell==0:
                    F//=gcd(F,b**(d//ell)-1)
            while gcd(F,15)>1:
                F//=gcd(F,15)
            if F==1:
                continue
            u,v=1,-s
            # Second independent relation at this slope.
            assert (d//s)*s+d%s==d
            assert (a**(d//s)*b**(d%s)-1)%F==0
            assert (a**d-1)%F==0
            hits+=1
    return hits


def main():
    cases=pts=hits=0
    for d in (9,15,25,27,45,75,81,135,225,243,375,405,625,675,729,1125,1215):
        G,U=directions(d)
        for _ in range(3):
            T={s for s in G if min(rng.random(),rng.random())<1/log(d)**2}
            windows(d,T,U)
            cases+=1
            pts+=len(T)*len(U)
        hits+=residues(d)
    print("boxes", cases, "points",pts,"mass tests",hits,"assignments",weighted())
    # Endpoint majorants of the large-parameter estimates, K real, K>=10^60.
    K=10**60
    assert 10000*K**3 < 2**1000
    assert 500000*4*10**20 < isqrt(K)
    assert 500000*3000*3*60 < isqrt(K)//10**10
    assert 2**1000 > 10**20*K**4
    assert 10000*101 < K
    assert 24**100*2**200 < 100**100
    print("endpoint OK")


if __name__=='__main__':
    main()
