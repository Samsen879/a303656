"""TMPDIR="$PWD/.work" python3 -I -B -S code/commonheight.py | cmp - code/receipts/commonheight.txt"""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb, gcd, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "wave4" / "tools"))
import fibrekit as fk


def iroot(n, k):
    """Floor of a positive rational root by integer bisection, n integral."""
    lo, hi = 0, 1 << ((n.bit_length() + k - 1) // k)
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**k <= n:
            lo = mid
        else:
            hi = mid
    assert lo**k <= n < (lo + 1)**k
    return lo


def root_bounds(i, a):
    # Enclose 2**(i/a).  Use the lower bound on the RHS of each prime test.
    s = 1 << 40
    x = 2**i * s**a
    v = iroot(x, a)
    return F(v, s), F(v + (v**a != x), s)


def top_counts():
    qs = fk.primes_upto(2**19)[1:]
    counts = Counter()
    for q in qs:
        v = 1
        for a in range(1, 13):
            v *= q
            counts[(v.bit_length() - 1, a)] += 1
    tested = rh_tests = 0
    for a in range(1, 13):
        for i in range(a, 19*a):
            n = counts[(i, a)]
            x_upper = root_bounds(i, a)[1]
            y_lower = root_bounds(i + 1, a)[0]
            assert n <= min(y_lower, 1 + y_lower - x_upper)
            if i >= 16*a:
                v = root_bounds(3*(i+1), 4*a)[0]
                assert n*F(69*i, 100*a) <= y_lower - x_upper + F(9, 10)*v
                rh_tests += 1
            tested += 1
    print("odd prime bases <2^19", len(qs), "power bins", tested, "psi branch", rh_tests)
    return counts


@lru_cache(maxsize=None)
def infl(r):
    return prod((F(4, 3) if t <= 31 else F(2) for t in fk.factorize(r)), start=F(1))


@lru_cache(maxsize=None)
def tau(r):
    return prod(e + 1 for e in fk.factorize(r).values())


def gamma(D, h, g):
    k = D // gcd(h, g)
    if 16*k*k <= D:
        return F(1)
    m = 1 + iroot((41**3*k*k - 1)//D, 3)
    assert (m-1)**3*D < 41**3*k*k <= m**3*D
    return min(F(D, max(h, g)), F(m, 16))


def sample(counts):
    # Small real labels only. No inference from them to b >= 256.
    ps = fk.inert_primes(7, 2**18 - 1)
    bins = defaultdict(list)
    by_h = defaultdict(lambda: 1)
    by_g = defaultdict(lambda: 1)
    by_D = defaultdict(lambda: 1)
    fibres = n_gamma = shared = 0
    for p in ps:
        h, g = fk.periods(p)
        D = lcm(h, g)
        q = fk.top_prime(p)
        a = fk.factorize(D)[q]
        Q = q**a
        b, i = D.bit_length() - 1, Q.bit_length() - 1
        assert D == h*g//gcd(h, g) and ((p-1)//2) % D == 0
        assert 1 <= a <= i <= b and (h % Q == 0 or g % Q == 0)
        if h % Q == 0 and g % Q == 0:
            shared += 1
        by_h[h] *= p
        by_g[g] *= p
        by_D[D] *= p
        gp = gamma(D, h, g)
        if gp > 1:
            n_gamma += 1
            assert (h*g)**2 < 16*D**3
            assert (gp-1)**3 * (h*g)**2 <= 27*D**3
        if p <= 500:
            for parity in [(0, 0), (0, 1), (1, 0), (1, 1)]:
                e = fk.fibre_counts(p, parity)
                assert sum(e) == h*g and e[0] in {0, gcd(h, g)}
                assert max(e[1:]) <= min(h, g)
                fibres += 1
        # ln(2)<.694. Rounding up is conservative for these upper bounds.
        lp = F((p**64).bit_length()*694, 64000)
        bins[(b, i, a)].append((q, D, h, g, lp, gp))
    for h, n in by_h.items():
        assert pow(9, h, n) == 1
    for g, n in by_g.items():
        assert pow(25, g, n) == 1
    for D, n in by_D.items():
        assert pow(9, D, n) == pow(25, D, n) == 1
    print("inert <2^18", len(ps), "h,g,D products", len(by_h), len(by_g), len(by_D))
    print("both orders contain Q", shared, "Gamma>1", n_gamma, "parity fibres", fibres)
    schur_pairs = schur_rows = high_a = 0
    for (b, i, a), rows in bins.items():
        Y, U, L = 1 << b, 1 << i, b + 2
        Z = counts[(i, a)]
        R = 2*Y//U
        A, B = defaultdict(F), defaultdict(F)
        A_fixed = defaultdict(F)
        coeff = defaultdict(lambda: defaultdict(F))
        axis = sparse = 0
        if a >= 2:
            high_a += 1
        thetas = {}
        for q, D, h, g, lp, gp in rows:
            Q = q**a
            r = D//Q
            assert r < R
            K = (F(4, 3) if q <= 31 else 1)*infl(r)
            thetas[D] = infl(r)*tau(r)
            A[D] += lp/D
            A_fixed[q] += lp/D
            if (h*g)**2 < 16*D**3:
                B[D] += lp/iroot((h*g)**2, 3)
            coeff[q][r] += gp*lp/D
            W = max(F(g, h), F(h, g), F(U*g, Z*h)*(h % Q == 0),
                    F(U*h, Z*g)*(g % Q == 0))
            axis += lp*W/(h*g)
            sparse += lp*K/(h*g)
        assert axis <= 12*L and sparse**2 * U <= (16*L**4)**2*Z
        assert sum(v*v for v in thetas.values()) <= Z*R*L**15
        assert sum(A.values())**2 <= 1000**2*min(Y, Z*Z*R)
        for v in A_fixed.values():
            assert v*v <= 1000**2*R
        for rank, v in enumerate(sorted(A.values(), reverse=True), 1):
            assert rank * v**4 <= 44**4
        A2 = sum(v*v for v in A.values()) / 2**16
        B2 = sum((v*v for v in B.values()), start=F(0))
        assert A2**3 <= min(Y, R*Z*Z) and A2**2 <= R*Z
        assert B2**4*U**2 <= 2**28*(a+1)**2*L**24*Y*Z**2
        for q, col in coeff.items():
            lhs = rhs = F(0)
            for r, v in col.items():
                s = F(0)
                for t, w in col.items():
                    d = gcd(r, t)
                    pair = d*infl(r)*infl(t)/infl(d)
                    s += pair
                    lhs += pair*v*w
                schur_pairs += len(col)
                schur_rows += 1
                cap = R*L*infl(r)*tau(r)
                assert s <= cap
                rhs += cap*v**2
            assert lhs <= rhs
    print("b,i,a groups", len(bins), "a>=2", high_a, "rows", schur_rows,
          "ordered pairs including diagonal", schur_pairs)


def constants():
    assert 192 + F(2*44**4, 192**2) < 2**9
    assert 512*100 <= 2**16 and 2*44**2 <= 2**16
    assert 512**3 * (32*10**54)**2 <= 2**(3*133)
    assert 7*32*10**54 < 2**(250-62)
    assert 8*3**2 < 2**7 and 2*(44**2+9) < 2**12
    assert 9*2**7 <= 2**(112-101)
    assert sum(F(1, 2**i) for i in (98, 91, 101, 102)) < F(1, 2**90)
    assert F(16, 3) < 8 and F(2, 255) < F(1, 2**6) and 8**2 < 255
    assert F(4*4000, 3) < 2**13
    assert 2**13*1000 <= 2**(120-97)
    assert 2**13*32*10**54 < 2**(27*11-99)
    assert 2*(F(1, 2**97)+F(1, 2**99)) < F(1, 2**95)
    assert 140 < 255 and F(1056*80) < 2**17
    assert sum(F(1, 2**i) for i in (47, 62, 60, 51)) < F(1, 2**46)
    assert F(47, 100)**2 * F(100*250, 317*1161) > F(1, 80)
    assert 60 + 3*13 < F(4096, 40) and 60 + 6*13 < F(3*4096, 20)
    for m in range(4, 257):
        assert 4*m*(8*m+1) <= 2**(4*m) and 4*m*(73+64*m) <= 2**(8*m)
    for e in range(1, 2049):
        assert 4*e+2 <= comb(e+5, 5)
        assert (e+1)**4 <= comb(e+15, 15)
    checked = 0
    for k in range(1, 1001):
        for j in (100*k*k, 100*k*k+1, 103*k*k-1, 1000*k*k, 2**256):
            m = (j-2*k*(k+1))//(2*k*k)
            u, v = 1+100*m//317, 1+250*m//1161
            assert m*100*k*k >= 47*j and u*v*80*k**4 >= j*j and k*v <= j
            checked += 1
    print("constant checks OK; (3740) parameter cases", checked)


def zero_projections():
    # Only small toy moduli. Directly evaluate the two powers on [0,r)^2.
    bins = defaultdict(list)
    for p in fk.inert_primes(7, 4095):
        D = lcm(*fk.periods(p))
        q = fk.top_prime(p)
        Q = q**fk.factorize(D)[q]
        r = D//Q
        u = [pow(9, Q*i, p) for i in range(r)]
        v = [pow(25, Q*j, p) for j in range(r)]
        line = [(i,j) for i,s in enumerate(u) for j,t in enumerate(v) if s == t]
        assert len(line) == r
        proj = {}
        for e in range(1, r+1):
            if r % e == 0:
                proj[e] = frozenset((x % e,y % e) for x,y in line)
                assert len(proj[e]) == e
        bins[(D.bit_length()-1, q, Q)].append((p, D, r, proj))
    nclass = pairs = d_big = disagree = 0
    for (b, q, Q), col in bins.items():
        R = 2**(b+2-Q.bit_length())
        J = {1: F(1)}
        val, mass = defaultdict(F), defaultdict(F)
        total = F(0)
        for p,D,r,proj in col:
            lp = F((p**64).bit_length()*694, 64000)
            total += lp/D
            for e,xi in proj.items():
                J[e] = F(e, infl(e)) - sum(J[f] for f in proj if f < e and e % f == 0)
                assert 0 <= J[e] <= e
                mass[(e,xi)] += lp/D
                val[(e,xi)] += lp/(D*tau(r))
            for _,_,t,pr in col:
                pairs += 1
                d = gcd(r,t)
                size = len(proj[d] & pr[d])
                match = [e for e in proj if e in pr and pr[e] == proj[e]]
                assert size == max(match) and set(match) == {e for e in proj if size % e == 0}
                assert F(size,infl(d)) <= sum(J[e] for e in match) == F(size,infl(size))
                d_big += d > 1
                disagree += size < d
        nclass += len(mass)
        assert all(e**2*x**2 <= 4000**2*R for (e,_),x in mass.items())
        lhs = F(4,3)*sum(J[e]*x**2 for (e,_),x in val.items())
        assert lhs**2 <= 2**26*R*total**2
    print("zero projections <2^12", nclass, "classes", pairs, "ordered pairs, d>1",
          d_big, "different on d", disagree)


def exponent(z, a):
    g0 = min(F(2, 3)-z/2, 2*(1-z)/3 + z/(3*a), 3*(1-z)/4 + z/(4*a),
             F(1, 3)+(1-z)/8)
    if z >= F(4, 9):
        assert F(5, 8) - 3*z/4 + z/(4*a) <= g0
    else:
        assert g0 > F(1, 3)
    base = min(F(2, 5), g0)
    gn = F(1, 3)-z/6 + z/(6*a)
    gl = min(F(1, 2)-z/4, (1-z)/2+z/(2*a), F(4, 11)+(1-z)/22)
    return base, min(base, max(gn, gl))


def exponent_table():
    for j in range(1, 901):
        for a in (1, 2, 3, 4, 16, 256):
            exponent(F(j, 900), a)
    for z in (F(1, 2), F(1)):
        for ix,name in enumerate(["gamma", "gamma_plus"]):
            print("sigma", z, name, "(a=1,2,4,16)", *(exponent(z, a)[ix] for a in (1, 2, 4, 16)))


if __name__ == "__main__":
    constants()
    exponent_table()
    zero_projections()
    sample(top_counts())
