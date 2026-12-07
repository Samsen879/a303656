"""Independent R01 controls using direct modular arithmetic and exact counts."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, lcm
import json
import sys

PARITIES = tuple(product(range(2), repeat=2))


def factors(number):
    for divisor in range(2, isqrt(number) + 1):
        if number % divisor == 0:
            yield divisor
            while number % divisor == 0:
                number //= divisor
        if divisor * divisor > number:
            break
    if number > 1:
        yield number


def sieve(limit):
    prime = bytearray(b"\1") * (limit + 1)
    prime[:2] = bytes(2)
    for p in range(2, isqrt(limit) + 1):
        if prime[p]:
            prime[p*p::p] = bytes((limit - p*p) // p + 1)
    return prime


def orbit(base, p):
    result = [1]
    while (value := result[-1] * base % p) != 1:
        result.append(value)
    return result


def value(p, c, a, b):
    return (3**c[0] * pow(9, a, p) + 5**c[1] * pow(25, b, p)) % p


def points(p, c, z):
    x, y = orbit(9, p), orbit(25, p)
    return {(a,b) for a,b in product(range(len(x)),range(len(y)))
            if (3**c[0]*x[a] + 5**c[1]*y[b]) % p == z}


def distortion_controls():
    p31 = points(31, (1,0), 0)
    projected = {(a%3,b%3) for a,b in p31}
    assert p31 == {(2,2),(7,0),(12,1)}
    assert points(7,(1,0),0) == projected
    assert points(7,(1,0),1).isdisjoint(projected)
    moments = [Fraction(len(projected - points(7,(1,0),z)),
                        25*(9-len(points(7,(1,0),z)))) for z in (0,1)]
    assert moments == [0,Fraction(3,200)]
    universe = set(product(range(9), repeat=2))
    old = {(a,b) for a,b in universe if value(7,(0,0),a,b)==3}
    new = points(19,(0,0),1)
    assert (len(old),len(new),len(old|new)) == (18,4,21)
    assert (Fraction(21,81)-Fraction(1,4))/Fraction(3,4) == Fraction(1,81)
    print("S1 fixed-target moments 0 and 3/200; combined bad mass 1/81")


def coverage_head():
    p = 86093443
    assert list(factors(p)) == [p]
    order = []
    for base in (9,25):
        h = (p-1)//2
        for q in factors(h):
            while h % q == 0 and pow(base,h//q,p)==1:
                h //= q
        assert pow(base,h,p)==1
        order.append(h)
    print("S1 scope witness",p,*order,"order support",
          *sorted(set(factors(lcm(*order)))))


def incidence_attainments():
    specs = ((127,(0,0),6,2,1,9,3),(127,(0,0),3,4,3,9,3),
             (127,(0,1),0,3,0,9,3),(19,(0,0),2,0,2,3,9))
    counts = []
    for p,c,a,b,z,n,m in specs:
        h,k = len(orbit(9,p)),len(orbit(25,p))
        counts.append(sum(value(p,c,a+i*(h//n),b+j*(k//m))==z
                          for i,j in product(range(n),range(m))))
    assert counts == [2,2,3,3]
    print("S2 p=127 counts 2,2,3; p=19 partial 3/27")


def ordered_collisions():
    checks = 0
    for p in (7,11,19,23,31,43):
        x,y = orbit(9,p),orbit(25,p)
        for c in PARITIES:
            xs,ys = [a*3**c[0]%p for a in x],[b*5**c[1]%p for b in y]
            for ell in factors(len(x)*len(y)):
                r,t = len(x),len(y)
                while r%ell==0:
                    r//=ell
                while t%ell==0:
                    t//=ell
                n,m = len(x)//r,len(y)//t
                groups = [Counter((a+b)%p for a,b in product(xs[i::r],ys[j::t]))
                          for i,j in product(range(r),range(t))]
                assert all(group[0] in (0,min(n,m)) for group in groups)
                ratios = [(u,v,pow(u-v,-1,p)) for u,v in product(x[r::r],y[t::t])
                          if u!=v]
                for z in range(1,p):
                    direct = sum(g[z]*(g[z]-1) for g in groups)
                    ratio = sum(z*(1-v)*inverse%p in xs and z*(u-1)*inverse%p in ys
                                for u,v,inverse in ratios)
                    assert direct == ratio <= (n-1)*(m-1)-(min(n,m)-1)
                    checks += 1
    assert points(7,(0,1),0) == {(1,0),(0,1),(2,2)}
    print("S2 ordered-ratio checks",checks,"and full zero line")


def cubic_samples():
    checks = 0
    for p in (7,19,31,43,67,79,103,127,139,151,163,199,211,223,271):
        h=(p-1)//2
        x,y=orbit(9,p),orbit(25,p)
        if len(x)!=h or len(y)!=h or h%3:
            continue
        for c in PARITIES:
            for z in (1,2,p-1):
                bins=Counter((a%3,b%3) for a,b in points(p,c,z))
                signed=tuple(pow(z*base**bit,(p-1)//2,p) for base,bit in zip((3,5),c))
                assert 9*sum(n*n for n in bins.values())-sum(bins.values())**2 == (
                    2*p if signed==(p-1,p-1) else p+1)
                checks+=1
    print("S2 native cubic variance checks",checks)


def memo_controls():
    first, second, target = 561229,3061937,21241
    assert all(list(factors(p)) == [p] for p in (first,second))
    hit = Counter()
    for p in (7,19,31,43,67):
        assert first%p!=1 and second%p!=1
        assert pow(first,3,p)==pow(second,3,p)==1
        hit.update((a,b) for a,b in product(range(3),repeat=2)
                   if (pow(first,a,p)+pow(second,b,p))%p==target%p)
    assert len(hit)==9 and set(hit.values())=={1}
    for q in range(45):
        assert q%3 in (0,1,2) or q%5 in range(5)
    bound=1-Fraction(1,9*25)
    assert bound==Fraction(224,225)
    print("S3 altered-base 3x3 partition and odd multiset bound 224/225; comparison controls")


def memo_divisors():
    limit = 10000
    sums = [0]*(limit+1)
    for d in range(1,limit+1,2):
        for n in range(d,limit+1,2*d):
            sums[n]+=d
    counts=Counter()
    for n in range(1,limit+1,2):
        if sums[n]<2*n:
            counts["union"]+=1
            continue
        ps=list(factors(n))
        unit=n
        for p in ps:
            unit=unit//p*(p-1)
        assert sums[n]-n-sum(n//p for p in ps)<unit
        counts["unit"]+=1
    assert counts=={"union":4977,"unit":23}
    print("S3 odd divisor controls",dict(counts))


def b0_rows():
    primes=(11,71,7,19,5167,163,271,1171,169831,487)
    residues=(0,1,0,1,4,7,16,7,43,25)
    targets={p:value(p,(0,0),0,b) for p,b in zip(primes,residues)}
    orders=[(len(orbit(9,p)),len(orbit(25,p))) for p in primes]
    b9,b10=lcm(*(h for h,_ in orders[:-1])),lcm(*(h for h,_ in orders))
    assert (b9,b10)==(950453595,2851360785)
    def row(a,pool,labels):
        result=set(range(135))
        for p in pool:
            result.difference_update(b for b in range(135)
                                     if value(p,(0,0),a,b)==labels[p])
        return result
    n=row(0,primes[:-1],targets)
    assert len(n)==28 and {b for b in n if b%3!=2}=={79}
    assert len(row(0,primes[:-1],targets|{p:value(p,(0,0),0,b)
               for p,b in [(1171,2),(169831,38)]}))==24
    groups=[row(b10//123*j,primes,targets) for j in range(123)]
    assert [j for j,r in enumerate(groups) if len({b%3 for b in r})<2]==[0]
    assert len(groups[0])==27
    print("B0 nine row counts 28/24; 123 ten-prime rows; only j=0 fails, with 27 points")


def b0_lifts():
    affected=points(19,(0,0),2)
    assert len(affected)==5
    assert len({(a%3,b%3) for a,b in affected})==4
    assert len(affected.intersection(product((0,7,8),(0,4,2))))==3
    assert sum(a%3==b%3==2 for a,b in affected)==2
    projection={(a%3,b) for a,b in points(31,(0,0),2)}
    assert projection=={(0,0),(0,1),(2,2)}
    assert len({value(7,(0,0),a,b) for a,b in projection})==3
    assert all(len({value(19,(0,0),a+3*j,b) for j in range(3)})==3
               for a,b in projection)
    p=31051
    intercepts=[[j for j in range(23) if value(p,(0,0),225*j,b)==2]
                for b in (0,225,450,675,1350)]
    assert intercepts==[[0],[],[],[0],[0]]
    print("B0 native/projection/section/block 5/4/3/2; 31 lift obstruction; 31051 intercepts",intercepts)


if __name__=="__main__":
    globals()[sys.argv[1]]()
