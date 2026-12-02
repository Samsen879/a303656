"""Deterministic local and native controls for the repeat-shift estimates."""

from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt


def powers(base, end):
    out = []
    value = 1
    while value <= end:
        out.append(value)
        value *= base
    return out


def eligible(end):
    return [(c,d,a+b) for c,a in enumerate(powers(3,end))
            for d,b in enumerate(powers(5,end)) if a+b<=end]


def valuation(n,p):
    assert n>0
    e = 0
    while n%p==0:
        n//=p
        e+=1
    return e


def distinct_primes(n):
    assert n>0
    out = []
    p = 2
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:
                n//=p
        p+=1
    return out+([n] if n>1 else [])


def norm_counts(end):
    r = Counter()
    signed = Counter()
    for y in range(isqrt(end)+1):
        for x in range(y+1):
            k = x*x+y*y
            if k<=end:
                r[k]+=1
                signed[k]+=1 if not y else 4 if x==0 or x==y else 8
    return r,signed


def chi(n):
    return 0 if n%2==0 else 1 if n%4==1 else -1


def at_prime(p,e):
    q = chi(p)
    return sum(q**i for i in range(e+1))


def conv(a,b,size):
    return [sum(a[i]*b[k-i] for i in range(len(a)) if 0<=k-i<len(b))
            for k in range(size)]


def norm_and_euler_controls():
    end = 1024
    canonical,signed = norm_counts(end)
    for k in range(1,end+1):
        f = sum(chi(d) for d in range(1,k+1) if k%d==0)
        boundary = (isqrt(k)**2==k or (k%2==0 and isqrt(k//2)**2==k//2))
        assert signed[k]==4*f and 2*canonical[k]==f+boundary
    assert canonical[0]==signed[0]==1
    size = 21
    zeta4 = [comb(e+3,3) for e in range(size)]
    for p in (2,3,5,7,13,17):
        L4 = [zeta4[e]*chi(p)**e for e in range(size)]
        if p==2:
            hp = [1,-3,3,-1]
        elif p%4==1:
            hp = conv([1,4,1],[(-1)**i*comb(4,i) for i in range(5)],7)
        else:
            hp = [1,0,-3,0,3,0,-1]
        assert conv(conv(zeta4,L4,size),hp,size)==[at_prime(p,e)**3 for e in range(size)]
    print("Canonical boundary correction and all three diagonal Euler-factor types matched.")


def multiplicity_controls():
    for end in (53,3**16+5**14):
        groups = {}
        for c,d,s in eligible(end):
            groups.setdefault(s,[]).append((c,d))
        for labels in groups.values():
            for (c,d),(cp,dp) in combinations(sorted(labels),2):
                assert c<cp and dp<d
                a,b = d-dp,cp-c
                assert valuation(5**a-1,3)==c==(0 if a%2 else 1+valuation(a//2,3))
                assert valuation(3**b-1,5)==dp==(0 if b%4 else 1+valuation(b//4,5))
        assert sorted(groups[28])==[(1,2),(3,0)]
        N = sum(map(len,groups.values()))
        extras = tuple(sum(len(labels)**k-len(labels) for labels in groups.values())
                       for k in (2,3))
        print(f"Label valuation controls at U={end}, N={N}, excess square/cube {extras}.")


def exact_parts(labels,L,U):
    lo,hi = L.__floor__(), U.__floor__()
    mult = Counter(s for _,_,s in labels)
    r,_ = norm_counts(hi)
    totals = Counter()
    for n in range(lo+1,hi+1):
        explicit = Counter()
        for a,b,c in product(labels,repeat=3):
            s,t,u = a[2],b[2],c[2]
            explicit[len({s,t,u})]+=r[n-s]*r[n-t]*r[n-u]
        equal = sum(m**3*r[n-s]**3 for s,m in mult.items())
        two = 3*sum(ms**2*mt*r[n-s]**2*r[n-t]
                    for (s,ms),(t,mt) in product(mult.items(),repeat=2) if s!=t)
        all_distinct = 6*sum(mult[s]*mult[t]*mult[u]*r[n-s]*r[n-t]*r[n-u]
                             for s,t,u in combinations(mult,3))
        assert explicit == Counter({1:equal,2:two,3:all_distinct})
        assert sum(explicit.values())==sum(m*r[n-s] for s,m in mult.items())**3
        totals.update(explicit)
    for s in mult:
        availability = max(0,hi-s+1)-max(0,lo-s+1)
        assert availability==sum(n>=s for n in range(lo+1,hi+1))
    return tuple(totals[k] for k in (1,2,3))


def physical_controls():
    X = F(107,4)
    labels = eligible((2*X).__floor__())
    for L,U in ((F(0),X),(X,2*X)):
        out = exact_parts([a for a in labels if a[2]<=U],L,U)
        print(f"Physical integer cut ({L.__floor__()},{U.__floor__()}], "
              f"ordered cube parts {out}.")
    pair28 = [(0,2,26),(1,2,28),(3,0,28)]
    assert exact_parts(pair28,F(27),F(28))==(9,18,0)
    assert exact_parts(pair28,F(28),F(28))==(0,0,0)
    r,_ = norm_counts(52)
    assert r[50]==2
    a,b = (0,0,2),(3,2,52)
    assert exact_parts((a,b),F(51),F(52))==(9,18,0)
    assert 3*r[50]**2*r[0]==12 and 3*r[0]**2*r[50]==6
    print("Shift-28 collision and open endpoint matched; the norm-50 atom has orientations 12 and 6.")


def local_sieve_controls():
    for p in (2,3,5,7,13):
        depth = 3
        mod = p**depth
        for h in (1,p,p*p):
            def clipped(n):
                return depth if n%mod==0 else valuation(n,p)
            counts = Counter((clipped(n),clipped(n+h)) for n in range(mod))
            for swapped in (False,True):
                def weight(a,b):
                    if swapped:
                        a,b=b,a
                    return at_prime(p,a)**2*at_prime(p,b)
                avg = sum(F(v,mod)*weight(a,b) for (a,b),v in counts.items())
                upper = 1+sum(F((2*e+1)*(e+1)**3,p**e) for e in range(1,depth+1))
                assert avg<=upper
                if h%p:
                    assert all(min(a,b)==0 for a,b in counts)
                    predicted = 1-F(2,p)
                    for e in range(1,depth+1):
                        mass = F(p-1,p**(e+1)) if e<depth else F(1,mod)
                        predicted += mass*(weight(e,0)+weight(0,e))
                    assert avg==predicted
    print("Good-prime single-valuation and bad-prime joint upper controls matched.")


def order3(q):
    if q==1:
        return 1
    x,length = 3%q,1
    while x!=1:
        x=x*3%q
        length+=1
    return length


def gap_expansion_control():
    end = 53
    labels = eligible(end)
    N = len(labels)
    shifts = [s for _,_,s in labels]
    mult = Counter(shifts)
    kappa = 3
    explicit = F(0)
    repeated = F(0)
    for s,t in product(shifts,repeat=2):
        if s==t:
            continue
        weight = F(1)
        for p in distinct_primes(abs(s-t)):
            weight *= 1+F(kappa,p)
        explicit += weight
        repeated += mult[s]*weight
    via_divisors = F(0)
    for d in range(1,end+1):
        primes = distinct_primes(d)
        prod_p = 1
        for p in primes:
            prod_p *= p
        if prod_p!=d:
            continue
        collision = sum(s!=t and (s-t)%d==0 for s,t in product(shifts,repeat=2))
        q=d//3 if d%3==0 else d
        assert F(collision,N*N) <= F(1,order3(q))+F(len(powers(5,end)),N)
        via_divisors += F(collision*kappa**len(primes),d)
    assert explicit==via_divisors and repeated>=explicit
    print(f"Unequal labelled gap product {explicit}; repeated-side weighted total {repeated}.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the exact checks execute.")
    norm_and_euler_controls()
    multiplicity_controls()
    physical_controls()
    local_sieve_controls()
    gap_expansion_control()
