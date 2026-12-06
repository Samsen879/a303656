#!/usr/bin/env python3
"""Independent native empty-bin, signed extraction and bulk-cut checks."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial, gcd, isqrt, prod

V = 2**12
X, H = V**96, V**64
PAN = [p for p in range(5, V+1, 4)
       if all(p % d for d in range(2, isqrt(p)+1))]
BINS = {}
for p in PAN:
    j = 0
    while p**(2**(j+1)) <= V:
        j += 1
    BINS.setdefault(j, []).append(p)
DYAD = [p for p in BINS[0] if 80 <= p < 160]
ANCHOR = 113


def m(s, t, j):
    return s*s+t*t+(2+s*j)**2+(2+t*j)**2-12


def primes_of(n):
    out = []
    p = 2
    while p*p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def row(phase):
    seed_j = next(j for j in range(108, 216) if m(11,8,j) % 216 == phase
                  and m(11,8,-j) % 216 != phase)
    small = BINS[1]+BINS[2]
    # Choose an address on the exact phase progression with z=0
    # in every small-prime coordinate.
    for j in range(seed_j, seed_j+108*1000, 108):
        n = m(11,8,j)
        if all(n*(n+24) % p for p in small) and (3*j*j-1) % ANCHOR and (1+j*j) % ANCHOR:
            break
    else:
        raise AssertionError("empty-bin address missing")
    d = prod(p for p in PAN if p <= 64)
    q = ANCHOR
    assert q in DYAD and gcd(q,d) == 1
    # Derive the anchor roots by completing the quadratic in T=s+t.
    # 2m(T)=(1+j^2)T^2+8jT+9(1+j^2)-8.
    inv = pow(2*(1+j*j),-1,q)
    square_root_minus_one = next(i for i in range(q) if i*i % q == q-1)
    rad = 2*square_root_minus_one*(3*j*j-1)
    T0 = (-8*j+rad)*inv % q
    z0 = d*((T0-19)*pow(432*d,-1,q) % q)
    target = isqrt(X//(4*(1+j*j)))
    z = z0+d*q*((target-11-216*z0)//(216*d*q))
    s,t = 11+216*z,8+216*z
    assert z%d == 0 and (s+t)%q == T0
    assert s%2 == 1 and t%2 == 0 and gcd(s,t)==1 and 2*(s-t)==6
    assert (F(2*(s+t),s*s+t*t) < 1)
    return s,t,j


def full_polynomial(numerators, denominators, cap):
    coef = [1]+[0]*cap
    for n,d in zip(numerators,denominators):
        coef = [coef[0]*d]+[coef[a]*d+coef[a-1]*n for a in range(1,cap+1)]
    return coef


def divide_out(coeffs, num, den):
    quotient = [0]*len(coeffs)
    prior = 0
    for a,c in enumerate(coeffs):
        q,r = divmod(c-num*prior,den)
        assert r == 0
        quotient[a] = prior = q
    return quotient


def bin_pair(cap, coeff, marked, d, n, h):
    prod_h = prod(h[p] for p in marked)
    for p in marked:
        coeff = divide_out(coeff,n[p],d[p])
    slack = cap-len(marked)
    U = sum((-1)**(a+len(marked))*coeff[a] for a in range(max(0,slack)))
    W = coeff[slack] if slack >= 0 else 0
    return U*prod_h, W*prod_h


def glue(pairs):
    return (prod(u for u,v in pairs) -
            sum(v*prod(x for k,(x,y) in enumerate(pairs) if k!=i)
                for i,(u,v) in enumerate(pairs)))


def check(phase):
    s,t,j = row(phase)
    A, M = s*s+t*t, m(s,t,j)
    center = A+F(36,A)-12
    assert M == center+A*(j+F(2*(s+t),A))**2
    assert M%216==phase and m(s,t,-j)%216!=phase
    assert M%ANCHOR==0 and M%ANCHOR!=(M+24)%ANCHOR
    assert F(X,3)<M-H<M<X and center<M-2*H
    assert (m(s,t,j+108)-M)%216 == 0
    for lo in (M-F(H,2), M-H, M):
        atom = int(M<=lo+H)-int(M<=lo)
        assert atom == int(lo!=M)
        for other in range(-j-2,j+3):
            if other != j and m(s,t,other)%216 == phase:
                assert abs(m(s,t,other)-M)>H
        assert min(m(s,t,-j-2),m(s,t,j+2))>M+H

    d,n,h,R,hit = {},{},{},{},set()
    for p in PAN:
        d[p] = p*(2*p-1)
        top, same = s%p,t%p
        # Count the true row roots directly, independent of the discriminant.
        r = sum((a:=m(top,same,x))* (a+24) % p == 0 for x in range(p))
        assert r == 4-2*(A%p==0)-((A-6)%p==0)-((A+6)%p==0)
        R[p] = r
        I = (M*(M+24))%p==0
        if I:
            hit.add(p)
        n[p] = r*(p+1)
        h[p] = (p*I-r)*(p+1)
    assert not hit.intersection(BINS[1]+BINS[2])
    assert ANCHOR in hit and set(DYAD)-hit
    triples = (ANCHOR, BINS[1][0], BINS[2][0])
    def gate(p, x):
        v=m(s%p,t%p,x%p)
        return p*(v*(v+24)%p==0)-R[p]
    assert sum(prod(gate(p,j+108*x) for p in triples)
               for x in range(prod(triples))) == 0
    centered = prod(gate(p,j) for p in triples)
    assert centered > 0
    # Integer-scaled inclusion-exclusion and all endpoint mean terms.
    # At this address the full physical gate fails at two marks.
    projection, mean = [], []
    for size in range(4):
        for dropped in combinations(triples,size):
            kept = set(triples)-set(dropped)
            real_gate = prod(p*int(gate(p,j)>0) for p in kept)
            projection.append((-1)**size*prod(R[p] for p in dropped)*real_gate)
            mean.append((-1)**size*prod(R[p] for p in triples))
    assert projection[0] == 0 and sum(projection) == centered
    assert sum(mean) == 0 and sum(mean[1:]) != 0

    polys = {k: full_polynomial([n[p] for p in pset],[d[p] for p in pset],13+2*k)
             for k,pset in BINS.items()}
    def sums(k, subsets):
        outputs = [bin_pair(13+2*k,polys[k],S,d,n,h) for S in subsets]
        return tuple(map(sum,zip(*outputs)))

    base = [sums(k,[()]) for k in BINS]
    probe = BINS[0][:13]
    assert all(h[p] for p in probe+[BINS[0][13]])
    at_cap = bin_pair(13,polys[0],probe,d,n,{p:1 for p in probe})
    over_cap = bin_pair(13,polys[0],BINS[0][:14],d,n,{p:1 for p in BINS[0][:14]})
    assert at_cap == (0,prod(d[p] for p in BINS[0][13:])) and over_cap == (0,0)
    assert glue([at_cap]+base[1:]) < 0 and glue([over_cap]+base[1:]) == 0

    for occ in (0,1,2):
        pairs = base.copy()
        for k in (1,2):
            pairs[k] = sums(k,(S for count in range(occ+1)
                               for S in combinations(BINS[k],count)))
        aq = [p for p in DYAD if p in hit]
        A1 = glue([sums(0,((p,) for p in aq))]+pairs[1:])
        A0 = glue([sums(0,((p,) for p in DYAD if p not in hit))]+pairs[1:])
        both = glue([sums(0,((p,) for p in DYAD))]+pairs[1:])
        assert A1 < 0 < A0 and both == A0+A1 < 0 and -A1 > 3*A0
        if occ:
            assert both < prior
        prior = both
        ratio = F(A0,-A1)
        print("Phase",phase,"address",j,"dyad hits",aq,"occupancy",occ,
              "miss/hit floor at 10^6", ratio*10**6//1)


def growing(phase):
    # Rebuild a separate supported rank-four address with two different
    # survivor assignments, lifting k rather than searching a row.
    chosen = [ANCHOR]+BINS[1][:3]
    k = 46 if phase == 73 else 100
    modulus = 108
    roots = {}
    for i,p in enumerate(chosen):
        offset = 24*(i%2)
        n = next(x for x in range(p) if (m(11,8,x)+offset)%p==0)
        k += modulus*((n-k)*pow(modulus,-1,p)%p)
        modulus *= p
        roots[p] = [x for x in range(p) if m(11,8,x)*(m(11,8,x)+24)%p==0]
    D = prod(chosen)
    assert D <= V**15 and 2 <= len(chosen)-1 <= 13
    target = isqrt(X//(4*(1+k*k)))
    z = D*((target-11)//(216*D))
    s,t=11+216*z,8+216*z
    A, M = s*s+t*t,m(s,t,k)
    assert M%216 == phase and F(X,3)<M-H<M<X and A+F(36,A)-12<M-2*H

    terms = []
    for size in range(len(chosen)+1):
        for kept in combinations(chosen,size):
            r = prod(kept)
            a, m0 = gcd(r,M), M%r
            b = r//a
            assert m0%a==0 and (m0+24)%b==0
            u,v = m0//a,(m0+24)//b
            assert gcd(b,u)==gcd(a,v)==1 and b*v-a*u==24
            assert max(r,2*m0+24,u*v) <= 2*r+24
            omitted = set(chosen)-set(kept)
            count = prod(len(roots[p]) for p in kept)
            norm = F(count,108*r)*prod(F(len(roots[p]),p) for p in omitted)
            terms.append((-1)**len(omitted)*norm)
    assert len(terms)==16 and set(terms)=={terms[-1],-terms[-1]} and sum(terms)==0
    print("Growing family finite check",phase,"rank",len(chosen),"D",D,
          "all 16 survivor/resultant and endpoint-mean terms agree")


def main():
    early = sum(F(9,factorial(11+2*j)) for j in range(10))
    late = F(2*3**9*4**31,factorial(31))
    assert 0 < early+late < F(1,100)
    assert sum(F(j+12,2**j) for j in range(1,21)) + F(34,2**20) == 14
    assert F(15,87) < F(1,4)
    print("Sum of uniform relative bin-error bounds is below",
          (early+late)*10**9//1+1,"units of 10^-9")
    for phase in (73,181):
        check(phase)
        growing(phase)
    print("PASS: true roots, distinct CRT fixtures, centered triple, cap signs, and both cuts")


if __name__ == "__main__":
    main()
