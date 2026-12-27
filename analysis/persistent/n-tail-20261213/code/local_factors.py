# python3 -I -B -S code/local_factors.py
from math import gcd, isqrt, prod
from itertools import product
from fractions import Fraction
from functools import cache
from collections import Counter
from random import Random

rng = Random(11453)


def primes(d):
    return [p for p in (3, 5) if d % p == 0]


def add(v, w, k=1):
    return v[0]+k*w[0], v[1]+k*w[1]


def mul(v, k):
    return v[0]*k, v[1]*k


def dot(v, w):
    return v[0]*w[0]+v[1]*w[1]


def det(v, w):
    return v[0]*w[1]-v[1]*w[0]


def n2(v):
    return dot(v, v)


def center(n, d):
    return (n+d//2) % d-d//2


def normceil(v):
    return 1+isqrt(n2(v)-1)


def nearest(x, y):
    return (2*x+y)//(2*y)


def primitive(d, v):
    return gcd(d, *v) == 1


@cache
def basis(d, v):
    a, b = v
    g = gcd(d, a)
    u = d//g, 0
    w = (-b*pow(a//g, -1, d//g)) % (d//g), g
    while True:
        if n2(w) < n2(u):
            u, w = w, u
        k = nearest(dot(u, w), n2(u))
        if not k:
            break
        w = add(w, u, -k)
    w = mul(w, 1 if det(u, w) > 0 else -1)
    assert det(u, w) == d and not dot(v, u) % d and not dot(v, w) % d
    assert n2(u) <= 2*d and n2(u)*n2(w) <= 2*d*d
    return u, w


@cache
def offset(d, v, p):
    u, w = basis(d, v)
    a, b = v
    g = gcd(d, a)
    y = pow(b, -1, g)*(d//p) % g
    x = pow(a//g, -1, d//g)*((d//p-b*y)//g) % (d//g)
    z = (x, y)
    z = add(z, u, -nearest(det(z, w), d))
    z = add(z, w, -nearest(det(u, z), d))
    assert dot(z, v) % d == d//p
    assert abs(2*det(z, w)) <= d and abs(2*det(u, z)) <= d
    return z


def ideal(d, v, xi, vector=False):
    u, w = basis(d, v)
    q = d//gcd(d, det(v, xi))
    assert q > 1
    for j in range(3):
        z = add(u, w, j)
        r = dot(z, xi) % d
        if d//gcd(r, d) == q:
            return z if vector else r
    raise AssertionError


def arch(d, v, xi, L, c):
    u, w = basis(d, v)
    assert L**2*n2(u) >= (32*d)**2
    best = 0
    residual = []
    for z in (u, w):
        r = center(dot(z, xi), d)
        residual.append(r)
        k = isqrt(L*L//n2(z))
        assert k >= 16
        best = max(best, 4*k*abs(r))
    if best >= d:
        c['large by powers'] += 1
        return
    a, b = residual
    yy = (a*w[1]-b*u[1], b*u[0]-a*w[0])
    assert yy[0] % d == yy[1] % d == 0
    dr = (yy[0]//d, yy[1]//d)
    xp = add(xi, dr, -1)
    assert all(dot(xp, t) % d == 0 for t in (u, w))
    g = gcd(d, *xp)
    if g == 1:
        assert n2(dr) and (2*best)**2 >= L**2*n2(dr)
        c['near'] += 1
        return
    z = offset(d, v, primes(g)[0])
    assert 64*abs(center(dot(z, xi), d)) < d and n2(z) <= L**2
    c['imprimitive recovery'] += 1


def lines(d, only_units):
    if only_units:
        return [(1, i) for i in range(d) if gcd(d, i) == 1]
    seen = set()
    ans = []
    for v in product(range(d), repeat=2):
        if v in seen or not primitive(d, v):
            continue
        ans.append(v)
        for u in range(d):
            if gcd(u, d) == 1:
                seen.add(tuple(a*u % d for a in v))
    return ans


@cache
def ram(d, a):
    h = d//gcd(d, a)
    if h not in (1, 3, 5, 15):
        return 0
    return (-1)**len(primes(h))*(d//prod(primes(d)))*prod(
        l-1 for l in primes(d) if h % l)


def test_trace(d, xi, S, only_units, c, stats=True):
    ratios = [ideal(d, v, xi) for v in S]
    cnt = Counter(d//gcd(d, r) for r in ratios)
    for p in primes(d):
        pp = p
        while d % pp == 0:
            if d % (pp*p) == 0:
                bound = (p-1)*(pp//p)
            else:
                bound = (p-2)*(pp//p) if only_units else pp
            assert cnt[pp] <= bound
            if stats:
                c['top needs extra'] += cnt[pp] > (p-1)*(pp//p)
            pp *= p
    # Tr(zeta^k / P) by the cyclic inverse of (1-zeta^r)
    numer = [ram(d, k) for k in range(d)]
    denom = 1
    for r in ratios:
        q = d//gcd(d, r)
        old = numer
        numer = [0]*d
        for k in range(d//q):
            z = sum((q-1-i)*old[(k+i*r) % d] for i in range(q-1))
            for j in range(q):
                m = (k+j*r) % d
                numer[m] = z
                z -= q*old[m]
            assert z == numer[k]
        denom *= q
    scale = 1 if only_units else prod(primes(d))
    assert all((scale*v) % denom == 0 for v in numer)
    if not stats:
        return [scale*v//denom for v in numer]
    c['traces'] += d
    c['nonintegral'] += sum(v % denom != 0 for v in numer)
    c['orbits'] += 1


def projector(d, unit, c):
    # joint projector of the bad coordinates after clearing d^2
    def conv(x, y):
        out = Counter()
        for v, a in x.items():
            for w, b in y.items():
                out[tuple(z % d for z in add(v, w))] += a*b
        return {v: a for v, a in out.items() if a}
    A = {(0, 0): d*d}
    for p in primes(d):
        k = d//p
        jumps = ([(k*i, 0) for i in range(p)], [(0, k*i) for i in range(p)]) if unit else (
            [(k*i, k*j) for i, j in product(range(p), repeat=2)],)
        for J in jumps:
            fac = {v: -Fraction(1, len(J)) for v in J}
            fac[0, 0] += 1
            A = conv(A, fac)
            assert all(z.denominator == 1 for z in A.values())
    assert conv(A, A) == {v: z*d*d for v, z in A.items()}
    for xi in product(range(d), repeat=2):
        good = all(gcd(i, d) == 1 for i in xi) if unit else primitive(d, xi)
        # Exact trace of a 0/1 projector
        assert sum(int(a)*ram(d, dot(xi, v) % d) for v, a in A.items()) == (
            d*d*ram(d, 0) if good else 0)
        c['projector'] += 1


def test_lift(d, unit, c):
    # Test the inverse on all good orbits outside S by integral convolution
    V = lines(d, unit)
    scale = 1 if unit else prod(primes(d))
    for start in (0, 1, 2):
        S = V[start::3]
        if not S:
            continue
        for xi in V:
            if xi in S:
                continue
            A = test_trace(d, xi, S, unit, c, stats=False)
            B = [scale*ram(d, i) for i in range(d)]
            gens = [ideal(d, v, xi, vector=True) for v in S]
            # Each array index represents dot(-x,xi); convolution by
            # (1-T^z) acts by subtracting the forward shift by dot(z,xi)
            for z in gens:
                r = dot(z, xi)
                A = [A[i]-A[(i+r) % d] for i in range(d)]
            assert A == B
            c['inverse'] += 1
            # exact switching: multiply the padded two-coordinate relation
            # by the two row products, check zero as cyclic arrays
            if d <= 15:
                def step(D, z):
                    return [D[i]-D[((i//d-z[0]) % d)*d + (i-z[1]) % d]
                            for i in range(d*d)]
                def multi(vecs):
                    D = [1]+[0]*(d*d-1)
                    for w in vecs:
                        D = step(D, w)
                    return D
                for k, v in enumerate(S):
                    h = next(z for z in basis(d, v) if z != gens[k])
                    alt = gens[:k]+[h]+gens[k+1:]
                    assert step(multi(gens), h) == step(multi(alt), gens[k])
                    c['switch'] += 1


def main():
    c = Counter()
    for d in (3, 5, 9, 15, 25, 27, 45, 75, 81, 125):
        for unit in (True, False):
            V = lines(d, unit)
            for xi in V:
                S = [t for t in V if t != xi]
                test_trace(d, xi, S, unit, c)
                test_trace(d, xi, S[::2], unit, c)
            if d <= 45:
                projector(d, unit, c)
    for d in (3, 5, 9, 15, 25, 27, 45):
        for unit in (True, False):
            test_lift(d, unit, c)
    print(dict(c))
    for d in (3**10, 5**8, 3**6*5**4, 3**7*5**4):
        for _ in range(150):
            s = rng.randrange(d)
            v = (1, s)
            u, w = basis(d, v)
            L = (32*d-1)//isqrt(n2(u))+1
            for j in list(primes(d))+[1]:
                for t in ((0, 1), (1, -1), (2, 0)):
                    xi = add(mul(v, j), t)
                    if primitive(d, xi) and det(v, xi) % d:
                        arch(d, v, xi, L, c)
                        c['subperiod'] += L < d
    print(dict(c))


if __name__ == '__main__':
    main()
