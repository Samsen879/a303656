"""Exact finite controls for the ordinary fourth-moment diagonal split."""

from collections import Counter,defaultdict
from fractions import Fraction as F
from itertools import combinations,permutations,product
from math import comb,prod

from repeat_input import (
    at_prime,chi,conv,distinct_primes,eligible,norm_counts,order3,powers,valuation,
)


PATTERNS = ((4,),(3,1),(2,2),(2,1,1),(1,1,1,1))


def good_exponent(pattern):
    return sum(2**(m-1)-1 for m in pattern)


def euler_controls():
    size = 24
    zeta8 = [comb(e+7,7) for e in range(size)]
    split = conv([1,11,11,1],[(-1)**i*comb(11,i) for i in range(12)],15)
    assert sum(split[:2])==1 and split[1]==0
    inert = [(-1)**(i//2)*comb(7,i//2) if i%2==0 else 0 for i in range(15)]
    even = [(-1)**i*comb(7,i) for i in range(8)]
    for p in (2,3,5,7,13,17,19,29):
        L8 = [chi(p)**e*zeta8[e] for e in range(size)]
        hp = even if p==2 else split if p%4==1 else inert
        assert conv(conv(zeta8,L8,size),hp,size)==[at_prime(p,e)**4 for e in range(size)]
    for norm in (25,50,65,125,225,325):
        canonical,signed = norm_counts(norm)
        f = signed[norm]//4
        assert signed[norm]==4*f
        boundary = int(any(x*x==norm or 2*x*x==norm for x in range(1,19)))
        assert 2*canonical[norm]==f+boundary
    exponents = tuple(map(good_exponent,PATTERNS))
    assert exponents==(7,3,2,1,0)
    for p in (5,7,13):
        for pattern in PATTERNS:
            k = len(pattern)
            shifts = (2,4,6,8)[:k]
            assert len({a%p for a in shifts})==k
            first = sum(at_prime(p,1)**m for m in pattern)
            Euler = (1-F(k,p))*(1+F(first,p))
            assert Euler==1+F(first-k,p)-F(k*first,p*p)
            assert first-k==good_exponent(pattern)+chi(p)*sum(2**(m-1) for m in pattern)
    print("Fourth-power Euler coefficients, canonical correction, and sieve exponents matched.")
    print(f"Patterns {PATTERNS} have log powers {exponents}.")


def multiplicity_controls():
    for U in (53,3**16+5**14):
        labels = eligible(U)
        fs = defaultdict(list)
        for c,d,s in labels:
            fs[s].append((c,d))
        for fiber in fs.values():
            for (c,d),(cp,dp) in combinations(sorted(fiber),2):
                assert c<cp and dp<d
                a,b = d-dp,cp-c
                assert valuation(5**a-1,3)==c==(0 if a%2 else 1+valuation(a//2,3))
                assert valuation(3**b-1,5)==dp==(0 if b%4 else 1+valuation(b//4,5))
        N = len(labels)
        excess = tuple(sum(len(f)**m for f in fs.values())-N for m in (2,3,4))
        assert excess==(2,6,14)
        print(f"Label fibers at U={U}: N={N}, excess powers 2,3,4 = {excess}.")


def grouped(values):
    return {
        (4,):sum(x**4 for x in values),
        (3,1):4*sum(x**3*y for i,x in enumerate(values) for j,y in enumerate(values) if i!=j),
        (2,2):6*sum(x*x*y*y for x,y in combinations(values,2)),
        (2,1,1):12*sum(x*x*values[j]*values[k] for i,x in enumerate(values)
                     for j,k in combinations([b for b in range(len(values)) if b!=i],2)),
        (1,1,1,1):24*sum(prod(t) for t in combinations(values,4)),
    }


def exact_parts(labels,left,right):
    L,U = left.__floor__(),right.__floor__()
    r,_ = norm_counts(U)
    mult = Counter(s for _,_,s in labels)
    totals = Counter()
    for n in range(L+1,U+1):
        # Keeping only positive factors speeds up the finite expansion.
        original = [s for _,_,s in labels if r[n-s]]
        raw = Counter()
        for shifts in product(original,repeat=4):
            pattern = tuple(sorted(Counter(shifts).values(),reverse=True))
            raw[pattern]+=prod(r[n-s] for s in shifts)
        compressed = [m*r[n-s] for s,m in mult.items()]
        assert raw==Counter(grouped(compressed))
        assert sum(raw.values())==sum(compressed)**4
        totals.update(raw)
    diagonal = 0
    for s,m in mult.items():
        lo,hi = max(0,L-s+1),U-s
        D = max(0,U-s+1)-max(0,L-s+1)
        assert D==max(0,hi-lo+1)
        diagonal += m**4*sum(r[k]**4 for k in range(lo,hi+1))
    assert diagonal==totals[(4,)]
    return tuple(totals[p] for p in PATTERNS)


def physical_controls():
    X = F(107,4)
    for left,right in ((F(0),X),(X,2*X)):
        result = exact_parts(eligible(right.__floor__()),left,right)
        print(f"Integer cut ({left.__floor__()},{right.__floor__()}]: ordered quartic parts {result}.")
    labels = [(1,1,8),(0,2,26),(1,2,28),(3,0,28)]
    atom = exact_parts(labels,F(27),F(28))
    assert atom==(18,88,54,96,0)
    assert exact_parts(labels,F(28),F(28))==(0,0,0,0,0)
    assert exact_parts([(0,0,2),(3,2,52)],F(51),F(52))==(17,40,24,0,0)
    print(f"Closed n=28 atom {atom}, including 16 from shift 28 alone; open cut zero.")


def gap_weight(h,C):
    return prod(1+F(C,p) for p in distinct_primes(h))


def weighted_graph_controls():
    U = 53
    labels = [s for _,_,s in eligible(U)]
    mult = Counter(labels)
    C = 2
    for anchor in mult:
        for d in range(1,U+1):
            q = d
            while q%3==0:
                q//=3
            exact = sum(s!=anchor and (s-anchor)%d==0 for s in labels)
            assert exact<=F(len(labels),order3(q))+len(powers(5,U))
    for pattern in PATTERNS[1:]:
        k = len(pattern)
        edges = tuple(combinations(range(k),2))
        r = len(edges)
        enlarged = 2*((1+F(C,2))**r-1)
        lhs = F(0)
        holder = [F(0)]*r
        for row in permutations(mult,k):
            weight = prod(mult[s]**m for s,m in zip(row,pattern))
            gaps = [abs(row[i]-row[j]) for i,j in edges]
            factors = [gap_weight(h,C) for h in gaps]
            assert gap_weight(prod(gaps),C)<=prod(factors)
            lhs += weight*prod(factors)
            for j,(h,z) in enumerate(zip(gaps,factors)):
                assert z**r<=gap_weight(h,enlarged)
                holder[j] += weight*z**r
        assert lhs**r<=prod(holder)
    print("Anchored original-label rows and weighted Holder checks passed for all four graphs.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    euler_controls()
    multiplicity_controls()
    physical_controls()
    weighted_graph_controls()
