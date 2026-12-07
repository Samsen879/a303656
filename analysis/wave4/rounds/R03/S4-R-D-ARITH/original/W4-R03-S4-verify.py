#!/usr/bin/env python3
"""Scoped independent W4-R03-S4 verifier. Standard library, Python >= 3.9.
Usage: python3 -IS W4-R03-S4-verify.py [path/to/fibrekit.py]
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, gcd, isqrt, lcm, prod
from pathlib import Path
import runpy
import sys
from time import perf_counter, process_time


def factors(n):
    ans = {}
    q = 2
    while q*q <= n:
        while n % q == 0:
            n //= q
            ans[q] = ans.get(q, 0) + 1
        q += 1
    if n > 1:
        ans[n] = 1
    return ans


def small_prime(n):
    return n >= 2 and all(n % q for q in range(2, isqrt(n)+1))


def tripling_level(t, p, max_level):
    """Smallest i <= max_level with t^(3^i)=1. p may be composite."""
    x = t % p
    for i in range(max_level+1):
        if x == 1:
            return i
        x = (x*x % p)*x % p
    return None


def window():
    hits, counts = [], Counter()
    # Reverse the nesting of the candidate generation. isqrt three times is
    # the exact integer eighth root. Stop at the frozen k=30.
    cap = isqrt(isqrt(isqrt(3**30)))
    mods = set()
    pairs = 0
    for m in range(1, cap+1, 2):
        for k in range(1, 31):
            h = 3**k
            p = 1 + 2*m*h
            if h < m**8 or p <= 10**7:
                continue
            pairs += 1
            mods.add(p)
            levels = tuple(tripling_level(t, p, k) for t in (9,25))
            counts[tuple(i is not None for i in levels)] += 1
            if None in levels or max(levels) != k:
                continue
            # A separate primality witness, searched independently of 9,25.
            # If q | p is prime, g^(h/3) has exact order 3 modulo q,
            # hence g has order h modulo q, so q >= h+1 > sqrt(p).
            for g in range(2, 65):
                u = pow(g, h//3, p)
                if pow(u,3,p) == 1 and gcd(u-1,p) == 1:
                    break
            else:
                raise AssertionError(("missing primality witness",p))
            assert (h+1)**2 > p
            hits.append((p,m,k,*levels,g))
    assert pairs == 217 and max(mods)==25118718115547179
    assert counts == {(False,False):211,(True,False):2,(False,True):1,(True,True):3}
    assert [z[:5] for z in hits] == [
        (86093443,1,16,16,16),(258280327,1,17,15,17),(411782264189299,1,30,30,30)]
    assert pow(9,3**15,86093443)==pow(25,3**15,86093443)==56412582
    pure_misses = [2*3**r+1 for r in range(15,31) if r not in (16,17,30)]
    assert all(pow(2,p-1,p)!=1 for p in pure_misses)
    # Generate allowed exponent classes from modular arithmetic, independently
    # of any list of residues in the report.
    admissible = {i for i in range(12) if gcd(2*3**i+1,35)==1}
    exp_list = [i for i in range(31,289) if i%12 in admissible]
    assert len(exp_list)==172
    for r in exp_list:
        p = 2*3**r+1
        last_excluded = (8*r-1)//9
        assert 9*last_excluded < 8*r <= 9*(last_excluded+1)
        for t in (9,25):
            assert pow(t,3**last_excluded,p)!=1
    first = lambda n: sorted(n+1 + ((i-n-1)%12) for i in admissible)
    lower = sum(F(1,3**item[2]) for item in hits)
    unit_upper = lower + sum(F(1,3**i) for i in first(30))/(1-F(1,3**12))
    assert 3**31 < 71**8 and 3*6**8 < 7**8
    grow_upper = lower + F(1,2*3**31)*(F(1,1-F(1,3))+F(71,1-F(7,18)))
    union_upper = grow_upper + sum(F(1,10*(i-6)**2) for i in first(288))
    assert lower==F(6377293,205891132094649)
    assert unit_upper == F(282429056503,9118231936698355380)
    assert unit_upper-lower == F(21529,27354695810095066140)
    assert grow_upper-lower == F(863,9059209812164556)
    assert grow_upper == F(280601755,9059209812164556)
    assert union_upper < F(1,100000)
    assert (10**7-1)**3>30**3*2**55
    assert F(36,275)+F(1,100000)<F(131,1000)
    print("window pairs, distinct candidates, flags",pairs,len(mods),dict(counts))
    print("order certificates (p,m,k,i9,i25,witness)",hits)
    print("pure composites, checked exponents",len(pure_misses),len(exp_list))
    print("starts after 30 and 288",first(30),first(288))
    print("endpoints",lower,unit_upper,grow_upper,union_upper)
    print("union strict margin",F(1,100000)-union_upper)


def linear_solve(mat, target):
    # Exact Gauss-Jordan elimination; no precomputed sieve weights.
    n = len(target)
    rows = [list(row)+[v] for row,v in zip(mat,target)]
    for i in range(n):
        k = next(k for k in range(i,n) if rows[k][i])
        rows[i],rows[k]=rows[k],rows[i]
        pivot = rows[i][i]
        rows[i] = [x/pivot for x in rows[i]]
        for k in range(n):
            if k != i and rows[k][i]:
                a = rows[k][i]
                rows[k] = [v-a*w for v,w in zip(rows[k],rows[i])]
    return [row[-1] for row in rows]


def sieve():
    checked = 0
    for A,z in ((2,1),(6,5),(10,13),(14,21),(30,23)):
        ds = [d for d in range(1,z+1) if gcd(A,d)==1 and
              all(ex==1 for ex in factors(d).values())]
        for nu in (1,2):
            def val(n):
                return F(nu**len(factors(n)),n)
            matrix = [[val(lcm(d,e)) for e in ds] for d in ds]
            dual = linear_solve(matrix,[F(d==1) for d in ds])
            G = sum(prod(F(nu,q-nu) for q in factors(d)) for d in ds)
            assert G==dual[0]
            weights = [a/G for a in dual]
            assert weights[0]==1 and max(map(abs,weights))==1
            loss = sum(nu**len(factors(d)) for d in ds)**2
            for L in (1,2,7,29,128,628):
                weighted,actual = 0,0
                for n in range(1,L+1):
                    v = 1+A*n
                    relevant = v if nu==1 else v*n
                    weighted += sum(w for d,w in zip(ds,weights) if relevant%d==0)**2
                    actual += (v>z and small_prime(v) and
                               (nu==1 or (n>z and small_prime(n))))
                assert actual<=weighted and abs(weighted-L/G)<=loss
                checked += 1
    # A=6, L=628, z=L^(1/4)>=5. A single least common multiple already
    # violates an erroneous "1 per modulus" error for the two-form case.
    A,q,L=6,5,628
    roots=[x for x in range(q) if x*(1+A*x)%q==0]
    count=sum(n%q in roots for n in range(1,L+1))
    err=count-F(L*len(roots),q)
    assert roots==[0,4] and err==-F(6,5)
    print("rational sieve table/cutoff tests",checked,"CRT witness",roots,count,err)


def orbit(t,p):
    x=1
    out=[]
    while True:
        out.append(x)
        x=x*t%p
        if x==1:
            return out


def local(ref):
    checked=0
    for p in [7,11,19,31,43,59,163,271]:
        assert small_prime(p) and p%4==3
        a,b=orbit(9,p),orbit(25,p)
        H,D=max(len(a),len(b)),lcm(len(a),len(b))
        if ref:
            assert tuple(map(len,(a,b)))==ref["periods"](p)
        for c in product(range(2),repeat=2):
            counts=Counter((3**c[0]*x+5**c[1]*y)%p for x,y in product(a,b))
            sign=pow(3**c[0]*5**c[1],(p-1)//2,p)
            assert F(counts[0],len(a)*len(b))==F(int(sign==p-1),D)
            assert max(counts.values())<=min(len(a),len(b))
            i,j=(p-1)//len(a),(p-1)//len(b)
            u=i+j+gcd(i,j)-3
            v=i*j-1-u
            excess=max(0,max(counts[z] for z in range(1,p))*i*j-(p-2+u))
            assert excess**2<=p*v*v
            if max(factors(D))==3 and c==(1,0):
                assert F(counts[0],len(a)*len(b))==F(1,H)
            if p==7 and c==(1,0):
                assert [counts[z] for z in range(p)]==[3,1,1,1,1,1,1]
            if p==59:
                assert counts[0]==0 and max(counts.values())==15
            if ref:
                assert ref["fibre_counts"](p,c)==[counts[z] for z in range(p)]
            checked+=p
    print("native counts (p,c,z)",checked,"fibrekit cross-check",bool(ref))


def primitive():
    cases=[(1,1),(3,3),(9,9),(3,9),(9,3),(15,27),(27,15),(81,27),(27,27)]
    values=[]
    for a,b in cases:
        n=gcd(9**a-1,25**b-1)
        # Directly factor these small gcds and independently select exact orders.
        powers=factors(n)
        bucket=prod(q**e for q,e in powers.items()
                    if (q==2 and (a,b)==(1,1)) or
                    (q>2 and (len(orbit(9,q)),len(orbit(25,q)))==(a,b)))
        values.append(bucket)
    assert values==[8,7,19,1,1,271,1,163,109]
    old=8
    quotients=[]
    for k in range(1,5):
        h=3**k
        n=gcd(9**h-1,25**h-1)
        quotients.append(n//old)
        assert n%old==0 and gcd(n//old,old)==1
        old=n
    assert quotients==[7,19,109,163]
    print("exact-order buckets",values,"new factors",quotients)


def packing():
    assert sum(F(comb(3,i),factorial(i)*factorial(3-i)) for i in range(4))/8==F(5,12)
    # Enumerate all 125 translations on the denominator-five grid.
    # Double-count the counts by enumerating points in the dilated body.
    p,r,H=163,4,81
    signed=[next(g for g in (t,-t) if pow(g,H,p)==1) for t in (2,3,5)]
    def inside(point):
        coords=[x*w for x,w in zip(point,(4,6,9))]
        return max(sum(max(v,0) for v in coords),sum(max(-v,0) for v in coords))<=3*r*5
    hist=Counter()
    for shift in product(range(5),repeat=3):
        residues=set()
        for z in product(range(-4,5),repeat=3):
            if inside([5*x-y for x,y in zip(z,shift)]):
                g=prod(pow(s,i,p) for s,i in zip(signed,z))%p
                assert g not in residues
                residues.add(g)
        assert len(residues)<=H
        hist[len(residues)]+=1
    radial_count=sum(inside(z) for z in product(range(-15,16),repeat=3))
    assert radial_count==sum(n*mult for n,mult in hist.items())
    assert F(5*r**3,12)<=H
    print("translated packing at 163: min/max/mean",min(hist),max(hist),F(radial_count,125))


def strict_scope():
    # For K=0,J=1 and lambda=2^31, the very first named outside prime
    # belongs to the residual. Literal checks of (*), without a full scan.
    p=86093443
    H=b=3**16
    j=H.bit_length()-1
    scale=2**31
    L=1+j.bit_length()
    T=scale*(j+1)*L**2
    assert (p-1)//(2*H)==1 and j==25 and L==6
    # The exact parameter where this prime first enters the remainder.
    first_scale=H//((j+1)*L**2)+1
    assert first_scale==45991
    assert (first_scale-1)*936==43046640 < H < first_scale*936==43047576
    assert 2**j < 32*first_scale*L**2
    assert 2**j < 2*first_scale*(j+1)**2  # P_j>=2 from q=3.
    assert H*(p.bit_length()-1) < b*first_scale*936
    assert first_scale >=16
    assert T>H and H*(p.bit_length()-1)<b*T
    assert 2**j < scale*(j+1)**2  # W <= 2^j/(lambda*(j+1)^2) < 1.
    assert 2**j < 32*scale*L**2   # U=0.
    assert 16 <= scale and F(40,scale)<F(1,H)
    assert (j+1)*L**2 <= H  # with lambda=1 it fails the first condition.
    # Keeping only A,B < p fails for the signed generators 2 and 5 at p=7.
    assert 2 == (-5)%7 and 2+5==7
    # Two honest fixed zero fibres on the common 9x9 torus.
    sets=[{(a,b) for a,b in product(range(9),repeat=2)
           if (3*pow(9,a,q)+pow(25,b,q))%q==0} for q in (7,19)]
    seven,nineteen=sets
    assert (len(seven),len(nineteen),len(seven&nineteen),len(seven|nineteen))==(27,9,3,33)
    assert (0,0) not in seven|nineteen
    fibre={(a,b) for a,b in product(range(9),repeat=2)
           if (pow(9,a,19)+pow(25,b,19))%19==2}
    assert len(fibre)==5 and len({(a%3,b%3) for a,b in fibre})==4
    print("residual witness",p,scale,F(40,scale),F(1,H))
    print("common torus sizes 27/9/3/33; signed boundary 2+5=7; projection 5/4")

def log_bounds(n):
    """Rational enclosures from log(y)=2*atanh((y-1)/(y+1)), 1<=y<=2."""
    def normalized(y):
        t=(y-1)/(y+1)
        pieces=10
        lower=2*sum(t**(2*i+1)/(2*i+1) for i in range(pieces))
        error=2*t**(2*pieces+1)/((2*pieces+1)*(1-t*t))
        return lower,lower+error
    k=n.bit_length()-1
    lo2,hi2=normalized(F(2))
    lo,hi=normalized(F(n,2**k))
    return k*lo2+lo,k*hi2+hi


def legal_sieve_edges():
    # Integer changes in floor(L^(1/4)), odd steps for the single form,
    # and the small primes omitted by the main square.
    cases=0
    for L in (1,2,3,15,16,17,80,81,82,255,256,257,624,625,626,628,1295,1296,1297):
        z=isqrt(isqrt(L))
        assert z**4<=L<(z+1)**4
        _,hi=log_bounds(L)
        for A in (1,2,3,6):
            C=prod((F(q,q-1) for q in factors(A)),start=F(1))
            ds=[d for d in range(1,z+1) if gcd(d,A)==1 and
                all(e==1 for e in factors(d).values())]
            for nu in ((1,2) if A%2==0 else (1,)):
                G=sum(prod((F(nu,q-nu) for q in factors(d)),start=F(1)) for d in ds)
                if nu==1:
                    assert C*G>=sum(F(1,n) for n in range(1,z+1))
                    total=sum(small_prime(1+A*n) for n in range(1,L+1))
                    low=sum(1+A*n<=z and small_prime(1+A*n) for n in range(1,L+1))
                    price=8*C+(2 if A+1>z else 4)
                else:
                    U=isqrt(z)
                    assert G>=sum(F(1,n) for n in range(1,U+1) if gcd(n,A)==1)**2
                    total=sum(small_prime(n) and small_prime(1+A*n) for n in range(1,L+1))
                    low=sum(small_prime(n) and small_prime(1+A*n) for n in range(1,z+1))
                    price=256*C*C+160
                assert low<=z
                assert total*(1+hi)**nu<=price*L
                if (A,L,nu)==(1,256,1):
                    assert low==2  # 2 and 3.
                if (A,L,nu)==(2,256,2):
                    assert low==2  # (2,5) and (3,7).
                cases+=1
    print("legal cutoff and small-prime boundary tests",cases)


if __name__=="__main__":
    start,cpu=perf_counter(),process_time()
    ref=runpy.run_path(str(Path(sys.argv[1]))) if len(sys.argv)>1 else None
    window()
    sieve()
    local(ref)
    primitive()
    packing()
    strict_scope()
    legal_sieve_edges()
    print("PASS; wall_s=%.6f cpu_s=%.6f"%(perf_counter()-start,process_time()-cpu))
