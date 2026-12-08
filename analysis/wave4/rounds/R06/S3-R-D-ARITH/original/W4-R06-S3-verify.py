#!/usr/bin/env python3
"""Independent small exact controls. Optional inputs: fibrekit file, R05 report."""
import argparse
import hashlib
import re
import runpy
import subprocess
import sys
import tempfile
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd
from pathlib import Path


def multiply(z, w):
    a, b = z
    c, d = w
    return a*c - 2*b*d, a*d + b*c


def ideal(u, v):
    # Multiply ideal generators in the order they occur in R04.
    z = (1, 0)
    for factor in [(1, 1)]*u + [(1, -1)]*v:
        z = multiply(z, factor)
    return z


def corner_data(b, c, m, k, s, sign):
    u, v = (k, k-s) if sign == 1 else (k-s, k)

    def lattice(i, j):
        x, y = ideal(i, j)
        def word(u, v):
            return pow(b, u, m)*pow(c, v, m) % m
        return gcd(m, gcd(word(x, y)-1, word(-2*y, x)-1))

    return tuple(lattice(i, j) for i, j in
                 [(u-1, v-1), (u, v-1), (u-1, v), (u, v)])


def corner(b, c, m, k, s, sign):
    a, p, t, z = corner_data(b, c, m, k, s, sign)
    value, rem = divmod(a*z, p*t)
    assert rem == 0
    return value


def labels(s, sign):
    # Lift one trit at a time, with no use of A_s or B_s.
    root, h = (-sign) % 3, 3
    for level in range(1, s+1):
        digit = {((j*j+2)//h) % 3: j for j in [root, root+h, root+2*h]}
        assert len(digit) == 3 and all((j*j+2) % h == 0 for j in digit.values())
        root, h = digit[0], 3*h
    return digit[0], digit[1], digit[2]


def phi(b, H, m):
    u = pow(b, H//3, m)
    return (u*u+u+1) % m


def scalar(b, c, m, k, s, sign):
    H, n = 3**k, 3**(s+1)
    r, d1, d2 = labels(s, sign)
    F = gcd(m, phi(b, H, m))
    x, y = pow(b, H//n, m), pow(c, H//n, m)
    z = pow(x, r, m)
    D = gcd(F, y*y+y*z+z*z)
    factors = [gcd(F, y-pow(x, d, m)) for d in (d1, d2)]
    assert gcd(*factors) == 1 and factors[0]*factors[1] == D
    # Discriminant certificate for separation of the two roots modulo F.
    delta = pow(x, d1, m)-pow(x, d2, m)
    assert (delta*delta+3*z*z) % F == 0
    return D, *factors


def finite_lifts():
    clipped = Counter()
    comparisons = 0
    depth_pairs = [(1, 3), (2, 3), (3, 1), (3, 2), (2, 2), (3, 3)]
    for q, k in [(19, 2), (163, 3)]:
        m, H = q**3, 3**k
        assert all(q % j for j in range(2, q))
        t = pow(2, q*q*((q-1)//H), m)
        assert pow(t, H, m) == 1 and pow(t, H//3, q) != 1
        for d in range(H):
            for ib, ic in depth_pairs:
                b = t*(1+q**ib) % m
                c = pow(t, d, m)*(1+q**ic) % m
                for s in range(1, k):
                    h = 3**s
                    digit = (d*d+2)//h % 3
                    for sign in (-1, 1):
                        match = ((1+sign*d) % 3 == 0 and
                                 (d*d+2) % h == 0 and digit != 0 and d % 3 != 0)
                        valuation = min(ib, ic) if match else 0
                        wanted = q**valuation
                        src = corner(b*b, c*c, m, k, s, sign)
                        assert src == wanted
                        assert scalar(b*b, c*c, m, k, s, sign)[0] == wanted
                        for sb, sc in [(1,1), (-1,1), (1,-1), (-1,-1)]:
                            D, e1, e2 = scalar(sb*b, sc*c, m, k, s, sign)
                            common = gcd(src, gcd(phi(sb*b, H, m), phi(sc*c, H, m)))
                            assert D == common == (wanted if (sb, sc) == (1, 1) else 1)
                            assert (e1, e2) == (D if digit == 1 else 1,
                                                D if digit == 2 else 1)
                            if D > 1:
                                clipped[q, valuation, digit] += 1
                            comparisons += 1
    print("synthetic signed prime-power comparisons", comparisons)
    print("nontrivial cells by (q, exponent, digit)", sorted(clipped.items()))


def group_ring_controls():
    # Coefficients of averages in Q[(Z/n)^2], scaled by n^2.
    # A product of two subgroup averages is the average of their sum.
    checks = 0
    for k in (2,3):
        H = 3**k
        for signed in (False, True):
            n = 2*H if signed else H
            guards = [(H,0),(0,H)] if signed else []
            def average(gens):
                seen, queue = {(0,0)}, [(0,0)]
                while queue:
                    x,y = queue.pop()
                    for a,b in gens:
                        v = (x+a) % n, (y+b) % n
                        if v not in seen:
                            seen.add(v)
                            queue.append(v)
                coeff, rem = divmod(n*n,len(seen))
                assert rem == 0
                return Counter({v: coeff for v in seen})
            for s in range(1,k):
                scale = 3**(k-s-1)
                for sign in (-1,1):
                    u,v = (k,k-s) if sign == 1 else (k-s,k)
                    lhs = Counter()
                    for i,j,weight in [(u,v,1),(u-1,v,-1),(u,v-1,-1),(u-1,v-1,1)]:
                        A,B = ideal(i,j)
                        z = 2 if signed else 1
                        vec = average(guards+[(z*A,z*B),(-2*z*B,z*A)])
                        for idx,coef in vec.items():
                            lhs[idx] += weight*coef
                    rhs = Counter()
                    for d in labels(s,sign)[1:]:
                        linear = guards+[(-d*scale,scale)]
                        rhs.update(average(linear))
                        rhs.subtract(average(linear+[(H//3,0)]))
                    assert all(lhs[idx] == rhs[idx] for idx in lhs.keys() | rhs.keys())
                    checks += n*n
    assert checks == 15390
    print("group-ring coefficient equalities", checks, "on six oriented cells, two versions")


def raw_named_cell():
    # Full integers for the one tiny native cell already in the supplied report.
    stars = []
    for u,v in [(1,0),(2,0),(1,1),(2,1)]:
        x,y = ideal(u,v)
        def difference(i,j):
            f = Fraction(9)**i * Fraction(25)**j
            return abs(f.numerator-f.denominator)
        raw = gcd(difference(x,y),difference(-2*y,x))
        assert raw == 56
        for q in (2,3,5):
            while raw % q == 0:
                raw //= q
        stars.append(raw)
    r,d1,d2 = labels(1,1)
    F = 9**6+9**3+1
    polynomial = 25**2+25*9**r+9**(2*r)
    assert (r,d1,d2) == (5,8,2)
    assert (stars,F,polynomial,gcd(F,polynomial)) == ([7]*4,532171,3488261251,1)
    assert stars[0]*stars[3] == stars[1]*stars[2]*gcd(F,polynomial)
    print("raw pinned native cell", stars,F,polynomial,gcd(F,polynomial))


def signed_guards():
    # If either scalar guard is removed, squaring can hide a minus sign.
    m, k, s, sign, H = 19, 2, 1, -1, 9
    for b, c in [(-4,4), (4,-4)]:
        old = corner(b*b, c*c, m, k, s, sign)
        guards = tuple(gcd(m, phi(z, H, m)) for z in (b,c))
        assert old == m and sorted(guards) == [1,m]
        assert scalar(b,c,m,k,s,sign)[0] == 1
        print("formal twist", (b,c), "squared-input corner", old, "scalar guards", guards)


def digits_and_tori(path):
    for sign in (-1, 1):
        for s in range(1, 17):
            r, d1, d2 = labels(s, sign)
            n = 3**(s+1)
            a, b = ideal(s, 0)
            aa, bb = ideal(s+1, 0)
            assert (aa + sign*bb*r) % n == 0
            assert (a + sign*b*d1) % n == 0
            assert (a*d2 - 2*sign*b) % n == 0
    if path is None:
        return
    ref = runpy.run_path(str(path))
    zero = set(ref['fibre'](7, (0,1), 0))
    assert zero == {((1+2*v) % 3, v) for v in range(3)}
    points = set(ref['fibre'](19, (0,0), 2))
    low = {(u % 3, v % 3) for u, v in points}
    section = points.intersection((u, v) for u in (0,7,8) for v in (0,4,2))
    counts = Counter((u % 3, v % 3) for u,v in points)
    assert (len(points), len(low), len(section), max(counts.values())) == (5,4,3,2)
    print("fibrekit trap controls", sorted(zero), sorted(points), sorted(counts.items()))
    for p,k,d in [(86093443,16,24212572),(411782264189299,30,84686327651192)]:
        H = 3**k
        assert pow(9,H,p) == 1 and gcd(pow(9,H//3,p)-1,p) == 1
        assert (H+1)**2 > p and ref['is_inert'](p)
        assert ref['periods'](p) == (H,H) and p == 1+2*H
        assert pow(9,d,p) == 25 and 0 <= d < H and d % 3
        # Recover the frozen logarithm afresh, one base-3 digit at a time.
        cube = pow(9,H//3,p)
        trits = {pow(cube,j,p): j for j in range(3)}
        recovered, place = 0,1
        for _ in range(k):
            residual = (25*pow(9,-recovered,p)) % p
            delta = trits[pow(residual,H//(3*place),p)]
            recovered += delta*place
            place *= 3
        assert recovered == d
        result = []
        for s in range(1,k):
            for sign in (-1,1):
                old = corner(9,25,p,k,s,sign)
                assert old == scalar(9,25,p,k,s,sign)[0]
                for kappa in (-1,1):
                    D, e1, e2 = scalar(-3,5*kappa,p,k,s,sign)
                    assert D == gcd(old, gcd(phi(-3,H,p), phi(5*kappa,H,p)))
                    if D > 1:
                        result.append((s,sign,kappa,1 if e1 == p else 2))
        assert result == ([(1,-1,-1,2)] if k == 16 else [(2,1,1,2)])
        print("named p", p, "cells", 2*(k-1), "signed hits", result)


def crt_slope():
    # Both components carry digit 1. Their higher digits are incompatible.
    q, p, H = 163, 487, 27
    for mod in (q,p):
        assert all(mod % n for n in range(2,23) if n*n <= mod)
    t, u = pow(2,6,q), pow(2,18,p)
    for gen, mod in [(t,q),(u,p)]:
        assert pow(gen,H,mod) == 1 and pow(gen,H//3,mod) != 1
    def join(left,right):
        return left + q*((right-left)*pow(q,-1,p) % p)
    b, c, m = join(t,u), join(t,pow(u,10,p)), q*p
    assert corner(b,c,m,3,1,-1) == m
    assert scalar(b,c,m,3,1,-1) == (m,m,1)
    assert pow(c,3,m) == pow(b,3,m)
    assert all(pow(b,d,m) != c for d in range(H))
    print("formal CRT: common scaled digit, no full slope", m,b,c)


@lru_cache(None)
def exp_box(x):
    # For 0 <= x <= 4 the ratio past term 29 is at most x/30.
    assert 0 <= x <= 4
    term = total = Fraction(1)
    for j in range(1,29):
        term *= x/j
        total += term
    return total, total + (term*x/29)/(1-x/30)


@lru_cache(None)
def log_box(value):
    if value == 1:
        return Fraction(0),Fraction(0)
    assert 1 < value < exp_box(Fraction(4))[0]
    # Bracket log(value) through bounds for exp, without a library logarithm.
    lo, hi = Fraction(0),Fraction(4)
    for _ in range(26):
        mid = (lo+hi)/2
        low, high = exp_box(mid)
        if high < value:
            lo = mid
        elif low > value:
            hi = mid
        else:
            break
    return lo,hi


def strict_certificates():
    def Z(value):
        l,h = log_box(Fraction(value))
        return ((1+l)*(1+log_box(1+l)[0])**2,
                (1+h)*(1+log_box(1+h)[1])**2)
    for k,a,B,expected in [(16,1,3,1),(17,1,3,-1),(20,5,5,1),(21,5,5,-1)]:
        phi_a = sum(gcd(a,j) == 1 for j in range(1,a+1))
        scale = 100*(2304*Fraction(a,phi_a)**2+160)*B*k*a / 3**k
        kl, kh = Z(k)
        al, ah = Z(a)
        bl, bh = log_box(Fraction(B))
        low, high = scale*kl*al/(1+bh)**2, scale*kh*ah/(1+bl)**2
        low_int = int(10000*low)
        high_int = -((-10000*high)//1)
        if expected > 0:
            assert low_int > 10000
        else:
            assert high_int < 10000
        print("strict ratio enclosure /10000", k,a,B,low_int,high_int)


def cofactor_edges():
    # Arithmetic shapes only, fixed integers. D is not certified as a divisor
    # of a native component. The toy p's are taken from the frozen packet.
    for a, Q, sg, expected_bound in [(3,5,1,5),(3,3,-1,3)]:
        H = 9
        p = 1+2*H*a*Q
        D = p*p
        M = (D-1)//(2*H)
        assert p in (271,163) and Q == max(q for q in (3,5) if a*Q % q == 0)
        chi = (0,1,-1,-1,1)
        assert chi[p%5] == sg and chi[D%5] == 1
        residue = {i for i in range(10) if chi[(1+2*i)%5] == sg**i}
        c = next(i for i in range(1,10*a+1)
                 if (i-M+a) % (2*a) == 0 and H*i % 10 in residue)
        B = (M-c)//(a*(1+2*H*c))
        assert c == a*Q and B == Q == expected_bound
        print("proper repeated shape", p, D, M, c, B)
        if Q == 5:
            cp = next(i for i in range(1,10*a+1)
                      if (i-M+a) % (2*a) == 0 and (H*(i+M)+1) % 5 == 0)
            Bp = (M-cp)//(a*(1+2*H*cp))
            assert (cp,Bp) == (21,3)
            print("without Q=5 rescue", cp,Bp)
            # Using D=p makes c=0. Misapplying the proper-divisor formula to
            # the whole p would yield a spurious upper bound zero.
            Ms = (p-1)//(2*H)
            cs = next(i for i in range(1,10*a+1)
                      if (i-Ms+a) % (2*a) == 0 and H*i % 10 in residue)
            assert (Ms,cs,(Ms-cs)//(a*(1+2*H*cs))) == (15,6,0)

    for sg in (-1,1):
        allowed = ({0,1,3,4} if sg == -1 else {0,4,5,9})
        for h in (9,27):
            for a in (1,3,5,7,9,15):
                for M in range(1,10*a+1):
                    c0 = 1+(M-a-1) % (2*a)
                    fast = [c0+2*a*j for j in range(5)
                            if h*(c0+2*a*j) % 10 in allowed]
                    direct = [c for c in range(1,30*a+1)
                              if (c-M+a) % (2*a) == 0 and h*c % 10 in allowed]
                    assert bool(fast) == bool(direct)
                    if direct:
                        bound = lambda x: (M-x)//(a*(1+2*h*x))
                        assert min(fast) == min(direct)
                        assert bound(min(fast)) == max(map(bound,direct))


def replay(report, fibrekit):
    content = report.read_bytes()
    blocks = re.findall(rb'^\x60{3}python\n(.*?)^\x60{3}\s*$', content, re.M | re.S)
    assert len(blocks) == 1
    code = blocks[0]
    assert hashlib.sha256(code).hexdigest() == '60cdb23790bd6691e62f203371975eef7f3ec600f07e8d13344b321816be93d7'
    with tempfile.TemporaryDirectory() as folder:
        script = Path(folder)/"r05_frozen.py"
        script.write_bytes(code)
        subprocess.run([sys.executable, "-I", "-S", str(script)] +
                       ([str(fibrekit)] if fibrekit else []), check=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fibrekit", type=Path)
    parser.add_argument("--r05", type=Path)
    opts = parser.parse_args()
    finite_lifts()
    group_ring_controls()
    raw_named_cell()
    signed_guards()
    digits_and_tori(opts.fibrekit)
    cofactor_edges()
    crt_slope()
    strict_certificates()
    if opts.r05:
        replay(opts.r05, opts.fibrekit)
    print("INDEPENDENT CHECKS PASS")
