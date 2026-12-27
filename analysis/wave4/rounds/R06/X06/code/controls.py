"""Independently written bounded R06 checks."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm
import sys


def log_bounds(x):
    # Positive series ln(x) = 2 atanh((x-1)/(x+1)); bound omitted terms.
    r = Fraction(x-1, x+1)
    n = 128
    lo = sum(2*r**(2*j+1)/(2*j+1) for j in range(n))
    return lo, lo+2*r**(2*n+1)/((2*n+1)*(1-r*r))


def s1_log():
    a, b = log_bounds(3)
    c, d = log_bounds(5)
    for depth, u, v, error, gap, height in (
        (25,265823332237880,181452653224483,Fraction(6,10**15),31,22),
        (35,13071407583168838018,8922623786922130851,Fraction(1,10**19),41,28),
    ):
        cap = 78*3**depth
        lo, hi = u*a-v*d, u*b-v*c
        assert a > 1 and -error < lo <= hi < error
        assert v > cap and gcd(u,v)==1 and cap*error < Fraction(1,2)
        beta = cap.bit_length()
        f = 1+min(66*cap,16+34*beta+1024*beta*3**((depth-1)//2))
        assert 2*v < 3**gap and f < 3**height
        print(depth, cap, u, v, error, f, "layer cutoff", depth+gap+height)


def s2_kernel():
    primes = (7,11,31,71)
    targets = (0,10,20,20)
    periods = {p: tuple(next(j for j in range(1,p) if pow(b,j,p)==1)
                        for b in (9,25)) for p in primes}
    assert list(periods.values()) == [(3,3),(5,5),(15,3),(35,5)]
    kernels = []
    for axis in (0,1):
        support = {p: {q for q in (5,7) if periods[p][axis] % q == 0} for p in primes}
        capacity = {q:q-1-sum(s == {q} for s in support.values()) for q in (5,7)}
        deficiency = {}
        for qs in (set(),{5},{7},{5,7}):
            deficiency[frozenset(qs)] = (sum(len(s)>=2 and s<=qs for s in support.values())
                                          -sum(capacity[q] for q in qs))
        assert max(deficiency.values()) == deficiency[frozenset()] == 0
        assert all(value < 0 for qs,value in deficiency.items() if qs)
        kernels.append({p for p,s in support.items() if not s})
    assert kernels == [{7},{7,31}] and set.intersection(*kernels)=={7}
    amax, bmax = (lcm(*(h[axis] for h in periods.values())) for axis in (0,1))
    assert (amax,bmax)==(105,15)
    cells = {(a,b):tuple(p for p,z in zip(primes,targets)
                        if (pow(9,a,p)+5*pow(25,b,p))%p == z)
             for a,b in product(range(amax),range(bmax))}
    witnesses = {}
    projection = Counter()
    rows = set()
    digits = Counter()
    for (a,b),hits in cells.items():
        if hits:
            continue
        seed = a%3,b%3
        projection[seed] += 1
        witnesses.setdefault(seed,(a,b))
        rows.add(b)
        if b==7 and gcd(a,105)==1:
            digits[a%3] += 1
    assert projection == {(0,0):151,(0,2):151,(1,1):151,(1,2):151,(2,0):151,(2,1):117}
    assert len(rows)==15 and digits=={1:17,2:11}
    for seed in product(range(3),repeat=2):
        assert (seed in witnesses) == (7 not in cells[seed])
        if seed in witnesses:
            a,b = witnesses[seed]
            assert (a%3,b%3)==seed and not cells[a,b]
    assert (22%3,7%3) in witnesses and (1,0) not in witnesses
    print("1575 points; kernels", kernels, "protected moduli (3,3);", sum(projection.values()),
          "avoiders; counts", sorted(projection.items()), "witnesses", sorted(witnesses.items()),
          "all 15 rows; centered unit splits", sorted(digits.items()))


def s3_guards():
    for p,k,d,expected_depth in ((86093443,16,24212572,1),(411782264189299,30,84686327651192,2)):
        h = 3**k
        assert p==1+2*h and (h+1)**2>p
        assert pow(9,h,p)==1 and gcd(pow(9,h//3,p)-1,p)==1
        # Every prime divisor would have order h, hence would be at least h+1.
        assert pow(9,d,p)==25 and d%3 and 0<d<h
        quotient, remainder = divmod(d*d+2,3**expected_depth)
        assert remainder==0 and quotient%3==2
        print(p, "order", h, "log", d, "depth", expected_depth, "error digit", quotient%3, "m=1")
    h,a,q = 9,3,5
    p = 1+2*h*a*q
    m = (p*p-1)//(2*h)
    value = lambda c: (m-c)//(a*(1+2*h*c))
    allowed = [c for c in range(1,10*a+1) if (m-c-a)%(2*a)==0]
    valid = min(c for c in allowed if pow((1+2*h*c)%5,2,5)==1)
    refined = min(c for c in allowed if (h*(c+m)+1)%5==0)
    assert (p,m,valid,value(valid),refined,value(refined))==(271,4080,15,5,21,3)
    for b,c in ((-4,4),(4,-4)):
        assert (b*b-c*c)%19==0
        signed = [gcd(19,1+pow(x,3,19)+pow(x,6,19)) for x in (b,c)]
        assert signed == ([1,19] if b<0 else [19,1])
    print("Q=5 toy boundary: proper bound 5, inapplicable refinement 3; both signed twists rejected")
def s4_pairing():
    p = 17982707297185911173328698426234220871
    h = 999039294288106176296038801457456715
    factors = (5, 17, 31, 181, 237693994591, 419648690089638199)
    assert pow(729, h, p) == 1
    assert all(pow(729, h//q, p) != 1 for q in factors if h % q == 0)
    quotient = h//gcd(h, 315)
    phases = ((29, 134, 209, 314), (29, 104, 209, 239))
    labels = (5291672781685909325859454413420812982,
              17214426203399959042620439502391134065)
    for j, (i, k, delta) in enumerate(((3, 0, 75+315*44240347796),
                                        (0, 2, -75+315*21563890700))):
        a, b = (pow(25, phases[j][t], p) for t in (i, k))
        u = pow(729, delta, p)
        label = (u*b-a)*pow(u-1, -1, p) % p
        assert label == labels[j]
        def hits(v):
            x = (pow(25, v, p)-label) % p
            return (pow(x, quotient, p) == pow(729, v*quotient, p)
                    and all(pow(x, h//q, p) != 1 for q in factors if h % q == 0))
        assert tuple(filter(hits, phases[j])) == phases[j]
        assert tuple(filter(hits, phases[1-j])) == (29, 209)
        print(label, phases[j], "crossed:", (29, 209))
    x = (pow(25, 134, p)-labels[1]) % p
    assert pow(x, quotient, p) == 8300805014751122383138648400291644122
    assert pow(729, 134*quotient, p) == 3552713678800500929355621337890625


def s4_head():
    primes = (7, 11, 19, 31, 43, 71, 127, 211, 379, 631, 883)
    labels = (5, 9, 5, 9, 21, 60, 89, 97, 105, 369, 729)
    for slope, expected in ((1, {0:54, 1:90}), (2, {1:79, 2:56, 3:9})):
        histogram = Counter(sum((pow(9, 3*t, p)+pow(25, slope*t, p)) % p == z
                                for p, z in zip(primes, labels))
                            for t in range(315) if gcd(t, 315) == 1)
        assert histogram == expected, histogram
        print("slope", slope, "hit histogram", sorted(histogram.items()))



if __name__ == "__main__":
    globals()[sys.argv[1]]()
