"""Small exact R05 controls. This file does not import author code."""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm
import sys


def s1_margins():
    m = 3**9
    margins = (Fraction(m, 3000)-Fraction("6.558061"),
               Fraction(m, 3500)-Fraction("5.264985"),
               Fraction(m, 3150)-Fraction("5.686226")-Fraction(11068, m))
    assert margins == (Fraction(2939, 10**6), Fraction(502221, 1400000),
                       Fraction(2257747, 68890500000))
    print("quoted rational margins:", *(str(value) for value in margins))


def s2_scalar():
    count = 0
    for k in range(2, 6):
        h = 3**k
        for b, c in ((9, 25), (-3, 5), (-3, -5)):
            f = b**(2*h//3) + b**(h//3) + 1
            for s, sign in product(range(1, k), (-1, 1)):
                n = 3**(s+1)
                root, = [r for r in range(n) if r % 3 == sign % 3 and (r*r+2) % n == 0]
                lifts = [r for r in range(root % (n//3), n, n//3) if r != root]
                x, y = pow(b, h//n, f), pow(c, h//n, f)
                z = pow(x, root, f)
                whole = gcd(f, y*y+y*z+z*z)
                left, right = (gcd(f, y-pow(x, r, f)) for r in lifts)
                assert whole == left*right and gcd(left, right) == 1
                count += 1
    # Prescribed order-nine lifts in two prime-power rings, joined by CRT.
    q, r = 19**3, 37**2
    xq, xr = pow(4, 19**2, q), pow(2, 4*37, r)
    combine = lambda u, v: u + q*((v-u)*pow(q, -1, r) % r)
    b = combine(xq, xr)
    f = gcd(b**6+b**3+1, q*r)
    assert f == q*r
    for exponent, expected in ((7, (19**2*37**2, 19**2, 37**2)),
                               (4, (19**2, 19**2, 1))):
        c = combine(xq*(1+19**2) % q, pow(xr, exponent, r))
        z = pow(b, 4, f)
        got = (gcd(f, c*c+c*z+z*z), gcd(f, c-b), gcd(f, c-pow(b, 7, f)))
        assert got == expected, got
        print("CRT", exponent, got)
    print("scalar split cases:", count)


def s2_native():
    for p, k, d, depth in ((86093443, 16, 24212572, 1),
                            (411782264189299, 30, 84686327651192, 2)):
        h = 3**k
        assert pow(9, h, p) == 1 and gcd(pow(9, h//3, p)-1, p) == 1
        assert (h+1)**2 > p and pow(9, d, p) == 25
        error = d*d+2
        valuation = 0
        while error % 3 == 0:
            error //= 3
            valuation += 1
        assert valuation == depth and p == 1+2*h
        print("p, order, log, valuation, cofactor:", p, h, d, valuation, (p-1)//(2*h))


def s2_cofactor():
    tested = 0
    for h, a, sign in product((9, 27, 81, 243), (1, 3, 5, 7, 9), (-1, 1)):
        allowed = set()
        for residue in range(10):
            square = pow(1+2*residue, 2, 5)
            character = {0: 0, 1: 1, 4: -1}[square]
            if character == sign**residue:
                allowed.add(residue)
        assert allowed == ({0, 4, 5, 9} if sign == 1 else {0, 1, 3, 4})
        for base in range(1, 10*a+1):
            for m in (base, base+1000*a*h):
                first = (m-a-1) % (2*a) + 1
                candidates = [d for d in range(first, first+10*a, 2*a) if h*d % 10 in allowed]
                score = lambda d: (m-d)//(a*(1+2*h*d))
                bound = score(min(candidates)) if candidates else None
                brute = [score(d) for d in range(1, 20*a+1)
                         if (m-d-a) % (2*a) == 0 and h*d % 10 in allowed]
                assert bound == max(brute, default=None)
                tested += 1
    assert tested == 4000
    print("cofactor residue progression maxima:", tested)


def s3_pairing():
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


def s3_head():
    primes = (7, 11, 19, 31, 43, 71, 127, 211, 379, 631, 883)
    labels = (5, 9, 5, 9, 21, 60, 89, 97, 105, 369, 729)
    for slope, expected in ((1, {0:54, 1:90}), (2, {1:79, 2:56, 3:9})):
        histogram = Counter(sum((pow(9, 3*t, p)+pow(25, slope*t, p)) % p == z
                                for p, z in zip(primes, labels))
                            for t in range(315) if gcd(t, 315) == 1)
        assert histogram == expected, histogram
        print("slope", slope, "hit histogram", sorted(histogram.items()))


def order(base, p):
    for n in range(1, p):
        if pow(base, n, p) == 1:
            return n
    raise ValueError((base, p))


def s5_premise():
    periods = [(order(9, p), order(25, p)) for p in (7, 19, 163)]
    assert periods == [(3, 3), (9, 9), (81, 27)]
    assert all(a % 3 == b % 3 == 0 for a, b in periods)
    print("empty lower family has a survivor; all three top primes double-active at 3:", periods)


def s5_phases():
    top = (1123, 1723, 211, 691, 1291, 1831, 6871)
    targets = (1090, 1682, 189, 150, 2, 482, 4810)
    lower = (47, 83, 239, 947, 3539, 5039)
    orders = {p: (order(9, p), order(25, p)) for p in (*top, *lower, 431, 191)}
    assert [orders[p] for p in top] == [(3*m, m) for m in (187,287,35,115,215,305,1145)]
    m = lcm(*(orders[p][1] for p in top))
    assert m == 3707277680645
    for extra, expected in ((431, 15), (191, 15), (None, 59)):
        family = lower + ((extra,) if extra else ())
        a0, b0 = (lcm(*(orders[p][axis] for p in family)) for axis in (0, 1))
        step = lcm(a0, m)
        outcomes = {}
        for i, j, phase in product(range(step//a0), range(lcm(b0,m)//b0), range(3)):
            a = a0*i + step*((phase-a0*i)*pow(step, -1, 3) % 3)
            b = b0*j
            assert all((pow(9,a,p)+pow(25,b,p)) % p == 2 for p in family)
            assert all((pow(9,0,p)+pow(25,1,p)) % p != z
                       for p,z in [*zip(top,targets), *((p,10) for p in family)])
            outcomes[i,j,phase] = sum((pow(9,a,p)+pow(25,b,p)) % p == z
                                      for p,z in zip(top, targets))
            if extra is None and (i,j,phase) == (1,1,0):
                assert (a,b) == (129013263286446,21502210547741)
        assert len(outcomes) == (15 if extra else 75)
        assert sum(bool(v) for v in outcomes.values()) == expected
        if extra:
            assert set(outcomes.values()) == {1}
        else:
            assert {cell for cell, hits in outcomes.items() if not hits} == {
                (i,j,0) for i,j in product(range(1,5),repeat=2)}
            assert sum(bool(hits) for (i,j,_),hits in outcomes.items() if i == 0) == 15
            assert sum(bool(hits) for (i,j,_),hits in outcomes.items() if j == 0) == 15
        print("extra prime", extra, "covered", expected, "/", len(outcomes))


if __name__ == "__main__":
    globals()[sys.argv[1]]()
