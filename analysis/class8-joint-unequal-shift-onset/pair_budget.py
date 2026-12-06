"""Directed costs for exact translated prefixes in the class-8 pair proof."""

from collections import defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from math import isqrt, prod


@dataclass(frozen=True)
class Prefix:
    gap: int
    modulus: int
    residue: int
    endpoint: F


def components(s, t, L, U, residue=8):
    """Signed transformed prefixes of an original pair on (L,U]."""
    assert 0 <= L <= U and 2 <= s < t and s%2 == t%2 == residue%2 == 0
    h = t-s
    if t > U:
        return
    offset = (residue-t)%4

    def emit(sign, gap, modulus, mark, scale):
        for direction, endpoint in ((1,U),(-1,L)):
            x = scale*(endpoint-t)
            if x >= 0:
                yield sign*direction, Prefix(gap,modulus,mark%modulus,x)

    if h%4:
        yield from emit(1,h,60,residue-t,F(1))
        return
    plans = ((1,2),) if offset==0 else ((1,1),(-1,2))
    for sign,k in plans:
        denominator = 2**k
        gap = h//denominator
        mark = (residue-t)*pow(denominator,-1,15)%15
        scale = F(1,denominator)
        if gap%2:
            gap *= 2
            mark *= 2
            scale *= 2
        yield from emit(sign,gap,15,mark,scale)


def group_terms(terms):
    coefficients = defaultdict(F)
    for coefficient,key in terms:
        coefficients[key] += coefficient
    return {key:a for key,a in coefficients.items() if a}


def two_sided_cost(terms, interval, correction=F(0)):
    """Extrema over the given prefix-error box, with exact signed correction."""
    lower = upper = correction
    for key,coefficient in group_terms(terms).items():
        lo,hi = interval(key)
        assert lo <= hi
        a,b = coefficient*lo,coefficient*hi
        lower += min(a,b)
        upper += max(a,b)
    return lower,upper


def norm_count(n):
    if n < 0:
        return 0
    return sum((b:=isqrt(k:=n-a*a))**2==k for a in range(isqrt(n//2)+1))


def prefix_count(key):
    return sum(norm_count(k)*norm_count(k+key.gap)
               for k in range(key.residue, key.endpoint.__floor__()+1,key.modulus))


def pair_count(s,t,L,U,residue=8):
    return sum(norm_count(n-s)*norm_count(n-t)
               for n in range(L+1,U+1) if n%60==residue)


def prime_pool(bits):
    """Largest initial prime set whose primorial is strictly below 2**bits."""
    limit = 2**16
    flags = bytearray(b"\1")*limit
    flags[:2] = b"\0\0"
    for p in range(2,isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p] = b"\0"*(1+(limit-1-p*p)//p)
    pool = []
    primorial = 1
    for p,flag in enumerate(flags):
        if not flag:
            continue
        if primorial*p >= 2**bits:
            return pool,p,primorial
        pool.append(p)
        primorial *= p
    raise ValueError("Prime sieve too short for the chosen bit cap")


def conductor_cap(bits):
    """Power-of-two upper bound on D(J) simultaneously for 1<=J<2**bits."""
    pool,successor,primorial = prime_pool(bits)
    M = 2**32
    increments = []
    for p in pool:
        a = isqrt(isqrt(M**4//p**3))
        assert a**4*p**3 <= M**4 < (a+1)**4*p**3
        increments.append(a+1)
    numerator = prod((M+a)*M**3 for a in increments)
    denominator = prod((M-a)**4 for a in increments)
    exponent = max(0,numerator.bit_length()-denominator.bit_length()-1)
    while numerator >= denominator*2**exponent:
        exponent += 1
    return exponent,(len(pool),pool[-1],successor,primorial.bit_length(),
                     (primorial*successor).bit_length())


def parity_counts():
    """Eight of the sixteen reduced mod-4 classes support either actual offset."""
    results = set()
    from itertools import product
    for factor,det in product((1,3),(1,3)):
        classes = []
        for A,B,c,d in product(range(4),repeat=4):
            if (A*d-B*c)%4 != det or (A+B)%2 != 1 or (c+d)%2 != 1:
                continue
            value = ((factor*A)**2+(factor*B)**2+c*c+d*d)%8
            classes.append(value)
        results.add((len(classes),classes.count(2),classes.count(6)))
    assert results == {(16,8,8)}


def analytic_controls():
    # At the old adjacent failure the unrounded polynomial still fits.
    ratio=F(24985,32768)**5
    assert F(2577,10000) < ratio < F(2578,10000)
    assert ratio+F(1,32) < 1
    exponent,pool=conductor_cap(24976)
    assert exponent==57 and pool==(2008,17467,17471,24969,24983)
    parity_counts()
    # Each component/sector cap halves. The minor stages use the old cap.
    top = 53+5*15+exponent-16384//16
    minor = 53+15-16384//6
    assert top==-839 and minor<=-840
    assert F(1,2**(-top))+F(1,2**(-minor)) < F(1,2**838)
    assert 24976+9 < 2**15 and 24976//6-(53+15) >= 85
    assert 16384//2-19 >= 80 and 16384//6-29 >= 80
    print(f"At B=24976 exact old leading share of 2^-80 is {ratio}.")
    print(f"Primorial cutoff controls {pool}; D(J) < 2^{exponent}.")
    print("Two-sided normalized analytic charge on 16384<=B<=24976 is <2^-838.")


def native_controls():
    from itertools import product

    X=F(723,4)
    cuts=((0,X//1),(X//1,(2*X)//1))
    assert tuple(U-L for L,U in cuts)==(180,181)
    for L,U in cuts:
        labels=[(c,d,3**c+5**d) for c,d in product(range(8),range(5)) if 3**c+5**d <= U]
        assert min(3**8+1,5**5+1)>U
        assert [(c,d) for c,d,s in labels if s==28]==[(1,2),(3,0)]
        for c,d,s in labels:
            for a,b,t in labels:
                if s>=t:
                    continue
                terms=components(s,t,L,U)
                exact=sum(w*prefix_count(k) for k,w in group_terms(terms).items())
                assert exact==pair_count(s,t,L,U)

        raw = tuple(components(6,26,L,U))
        assert raw and not group_terms(raw) and pair_count(6,26,L,U)==0
        # A false identification of the h/2 and h/4 components would lose an atom.
        s,t=(6,126) if L==0 else (2,10)
        assert pair_count(s,t,L,U)==1
        assert len({key.gap for _,key in components(s,t,L,U)})==2
        print(f"Window ({L},{U}], W={U-L}: gap 20 cancels exactly; gap {t-s} has a surviving atom.")

    assert pair_count(4,8,0,8)==1 and pair_count(4,8,8,17)==0
    assert sum(w*prefix_count(k) for k,w in group_terms(components(4,8,0,8)).items())==1
    # True common keys can cancel and yield endpoint-sharp asymmetric costs.
    x = Prefix(2,15,0,F(0))
    y = Prefix(2,15,1,F(0))
    assert prefix_count(x)==1 and prefix_count(y)==0
    box = lambda key: (F(-2),F(3))
    terms = [(4,x),(-3,x),(-2,y)]
    assert two_sided_cost(terms,box,F(-1))==(F(-9),F(6))
    assert two_sided_cost([(1,x),(-1,x)],box)==(0,0)
    assert two_sided_cost([(1,x),(-1,y)],box)==(-5,5)
    print("Zero atom, separately labelled shift 28 and asymmetric interval controls PASS.")


if __name__=="__main__":
    analytic_controls()
    native_controls()
