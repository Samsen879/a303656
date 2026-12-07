#!/usr/bin/env python3
"""Independent, exact R04 S1 checks. Python 3.10+ standard library only.
Run with: python3 -I -B -S W4-R04-S1-verify.py [path_to_frozen_fibrekit.py]
"""
from collections import Counter, defaultdict
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
from time import perf_counter, process_time
import hashlib
import sys


def prime(q):
    return q >= 2 and all(q % j for j in range(2, isqrt(q) + 1))


def prime_factors(value):
    factors = set()
    d = 2
    while d * d <= value:
        if value % d == 0:
            factors.add(d)
            while value % d == 0:
                value //= d
        d += 1
    if value > 1:
        factors.add(value)
    return factors


def primary(length, ell):
    part = 1
    while length % ell == 0:
        length //= ell
        part *= ell
    return part


def orbit(p, base, start=1):
    """Multiply until the starting value recurs; the list indexes a full period."""
    assert prime(p) and (base * start) % p
    found = []
    x = start % p
    while True:
        found.append(x)
        x = x * base % p
        if x == start % p:
            break
        assert len(found) < p
    assert len(set(found)) == len(found)
    return found


def order(p, base):
    assert prime(p) and base % p
    d = p-1
    for q in prime_factors(p-1):
        while d % q == 0 and pow(base, d//q, p) == 1:
            d //= q
    assert pow(base, d, p) == 1
    assert all(pow(base, d//q, p) != 1 for q in prime_factors(d))
    return d


def orders(p):
    return order(p, 9), order(p, 25)


def fibres(p, c, z):
    """Run through the *columns* and look up rows, independent of fibrekit.fibre."""
    rows, cols = orbit(p, 9, 3**c[0]), orbit(p, 25, 5**c[1])
    index = {v: i for i, v in enumerate(rows)}
    points = sorted((index[(z-y) % p], j) for j, y in enumerate(cols)
                    if (z-y) % p in index)
    return rows, cols, points


def grouped(p, c, z, ell):
    rows, cols, pts = fibres(p, c, z)
    n, m = primary(len(rows), ell), primary(len(cols), ell)
    r, t = len(rows) // n, len(cols) // m
    cells = defaultdict(list)
    for a, b in pts:
        cells[a % r, b % t].append((a, b))
    return cells, (n, m), (r, t), rows, cols


def census3():
    shapes = {(q**i, q**j) for q in range(3, 63, 2) if prime(q)
              for i in range(1, 6) for j in range(i+1, 6) if q**j <= 62}
    assert shapes == {(3, 9), (3, 27), (9, 27), (5, 25), (7, 49)}
    pairs = [(gcd(9**s - 1, 25**L - 1), gcd(9**L - 1, 25**s - 1))
             for s, L in ((3, 9), (3, 27), (9, 27))]
    assert pairs == [(56, 56), (56, 56), (1064, 1064)]
    assert orders(7) == (3, 3) and orders(19) == (9, 9)
    print('3-primary gcds, in both orders:', pairs)


def five_certificate():
    triples = set(combinations(range(5), 3))
    aps = {tuple(sorted(((mid-step) % 5, mid, (mid+step) % 5)))
           for mid in range(5) for step in (1, 2)}
    assert aps == triples
    units = [u for u in range(1, 25) if u % 5]
    short = (5, 10, 15, 20)
    patterns = {(i, b, j) for i in (1, 5) for b in short if i != b
                for j in range(1, 25) if j != i}
    # Check that changing primitive root really covers the unnormalized ratios.
    for v in range(1, 25):
        i = 1 if v % 5 else 5
        g = next(u for u in units if u*v % 25 == i)
        assert all((i, g*b % 25, g*j % 25) in patterns for b in short
                   for j in range(1, 25) if b != v and j != v)
    # All four moduli split Phi_25, hence the norm is a product in F_q.
    moduli = (1051, 1151, 1201, 1301)
    primitive = (55, 110, 96, 44)
    assert prod(moduli) > 4**20
    powers = []
    for q, root in zip(moduli, primitive):
        assert prime(q) and len(orbit(q, root)) == 25
        powers.append([pow(root, u, q) for u in range(25)])
    values = []
    for i, b, j in sorted(patterns):
        value, modulus = 0, 1
        for q, power in zip(moduli, powers):
            residue = prod((power[u*j % 25] - power[u*i % 25]
                            - power[u*(i+b) % 25] + power[u*b % 25]) % q
                           for u in units) % q
            value += modulus * ((residue - value) * pow(modulus, -1, q) % q)
            modulus *= q
        assert 0 < value <= 4**20
        values.append(value)
    expected = (5, 25, 505, 755, 1255, 2005, 2525, 3125, 3775, 5255,
                6275, 6505, 11255, 14255, 15005, 15025, 126755, 140755,
                176005, 200755, 585505, 1405505, 9765625, 503284375)
    assert len(patterns) == 161 and tuple(sorted(set(values))) == expected
    D = lcm(*values)
    assert D == 124794915899007780074474249453653567772139993628514153330078125
    assert max(values) < 3**19
    screens = []
    for n, m in ((5, 25), (25, 5)):
        first = gcd(D, pow(9, n * 3**19, D) - 1)
        second = gcd(D, pow(25, m * 3**19, D) - 1)
        screens.append((first, second, gcd(first, second)))
    assert screens == [(121, 16885312411, 11), (10980871, 11, 11)]
    print('5 x 25: CRT modulus', prod(moduli), 'norms', len(values),
          'distinct', len(set(values)), 'max', max(values), 'screens', screens)
    # Independent arithmetic interpretation: factor only the 24 small integers.
    characteristics = sorted({p for value in expected for p in prime_factors(value)
                              if p % 100 == 51})
    candidates = [(p, *orders(p)) for p in characteristics]
    assert candidates == [(151, 25, 75), (251, 125, 25), (1051, 105, 525),
                          (2251, 125, 1125), (2851, 19, 95),
                          (28151, 14075, 14075), (40151, 20075, 20075)]
    print('Inert norm characteristics supporting mu_25 (p,h,k):', candidates)


def trim(f):
    while f and f[-1] == 0:
        f.pop()
    return f


def add(f, g, sign=1):
    out = list(f) + [0]*max(0, len(g)-len(f))
    for j, x in enumerate(g):
        out[j] += sign*x
    return trim(out)


def multiply(f, g):
    out = [0]*(len(f)+len(g))
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            out[i+j] += x*y
    return trim(out)


def rational_division(f, g):
    rem = list(map(Fraction, f))
    quotient = [Fraction(0)]*max(0, len(f)-len(g)+1)
    while len(rem) >= len(g):
        j = len(rem)-len(g)
        coeff = rem[-1]/g[-1]
        quotient[j] = coeff
        for i, value in enumerate(g):
            rem[i+j] -= coeff*value
        trim(rem)
    return trim(quotient), rem


def bezout_constant(f, g):
    """Construct U,V with U*f + V*g = a nonzero constant in Z[A]."""
    a, b, c, d = [1], [], [], [1]
    r, s = f, g
    while s:
        q, t = rational_division(r, s)
        a, b, c, d = c, d, add(a, multiply(q, c), -1), add(b, multiply(q, d), -1)
        r, s = s, t
    assert len(r) == 1
    a, b = [[Fraction(x)/r[0] for x in v] for v in (a, b)]
    D = lcm(*(x.denominator for x in a+b))
    a, b = [[int(x*D) for x in v] for v in (a, b)]
    assert add(multiply(a, f), multiply(b, g)) == [D]
    return D


def shift_determinant(f, g):
    """Characteristic polynomial via traces, no pivot or resultant algorithm."""
    assert len(f) == len(g) == 13 and f[-1] and g[-1]
    matrix = [[0]*j + poly + [0]*(11-j)
              for poly in (f, g) for j in range(12)]
    n = len(matrix)
    columns = [[(k, x) for k, x in enumerate(col) if x] for col in zip(*matrix)]
    power = matrix
    traces, coeff = [0], [1]
    for k in range(1, n+1):
        traces.append(sum(power[i][i] for i in range(n)))
        numerator = -sum(traces[j]*coeff[k-j] for j in range(1, k+1))
        c, rem = divmod(numerator, k)
        assert rem == 0
        coeff.append(c)
        if k < n:
            power = [[sum(row[j]*x for j, x in col) for col in columns]
                     for row in power]
    return abs(coeff[-1])


def seven_certificate():
    # Multiply by 1-T exactly 49 times, wrapping T^7 to the indeterminate A.
    rem = [[1]] + [[] for _ in range(6)]
    for _ in range(49):
        rem = [add(rem[0], [0]+rem[6], -1)] + [
            add(rem[i], rem[i-1], -1) for i in range(1, 7)]
    C = []
    for i in range(1, 7):
        expected = [(-1)**j * comb(49, j) for j in range(i, 49, 7)]
        assert rem[i] == expected and all(x % 49 == 0 for x in expected)
        C.append([x//49 for x in rem[i]])
    H = [add(multiply(C[i], C[i+2]), multiply(C[i+1], C[i+1]), -1)
         for i in range(4)]
    dets = [shift_determinant(H[0], H[i]) for i in (2, 3)]
    assert [d.bit_length() for d in dets] == [1387, 1377]
    assert gcd(*dets) == 2**26 * 5**13 * 7**144
    constants = [bezout_constant(H[0], H[i]) for i in (2, 3)]
    assert [d.bit_length() for d in constants] == [933, 569]
    assert gcd(*constants) == 2**4 * 5**2 * 7**23
    # Two individual 7 x 49 coset rectangles. The five-hit control also catches
    # an accidental replacement of the six-root threshold by a five-root one.
    for p, a, b, expected, minors in (
            (197,84,196,[17,30,71,165,192],[64,83,90]),
            (491,223,101,[3,176,459],[325,138,119])):
        assert prime(p) and (p-1) % 49 == 0
        small = [x for x in range(1,p) if pow(x,7,p) == a]
        long = {y for y in range(1,p) if pow(y,49,p) == b}
        assert (len(small),len(long)) == (7,49)
        assert [x for x in small if (1-x) % p in long] == expected
        def evaluate(f, t):
            return sum(value*pow(t,j,p) for j,value in enumerate(f)) % p
        R = [evaluate(f,a) for f in rem]
        R[0] -= b
        assert all(evaluate(R,x) == (pow(1-x,49,p)-b) % p for x in small)
        assert [evaluate(H[i],a) for i in (0,2,3)] == minors
        print('7 x 49 individual cosets:', p, a, b, 'hit roots', expected)
    print('7 x 49: determinant bits', [d.bit_length() for d in dets],
          'gcd = 2^26 * 5^13 * 7^144')
    print('Two Z[A] Bezout identities checked coefficientwise; constant bits',
          [d.bit_length() for d in constants], 'gcd = 2^4 * 5^2 * 7^23')


PARITIES = ((0, 0), (0, 1), (1, 0), (1, 1))


def wide_same(rows, cols, cell, L, p):
    a, b = cell
    return pow(rows[a], L, p) == pow(cols[b], L, p)


def equality_data(p, c, z, ell):
    cells, (n, m), (r, t), rows, cols = grouped(p, c, z, ell)
    hist = Counter(map(len, cells.values()))
    hist[0] = r*t-len(cells)
    groups = {k: (pairs, wide_same(rows, cols, k, max(n, m), p))
              for k, pairs in cells.items() if len(pairs) == 2}
    return hist, groups


def check_anchor_bijection(p, c, z, ell):
    """Compare every valid ordered ratio with the actual pair of native lifts."""
    cells, (n, m), (r, t), rows, cols = grouped(p, c, z, ell)
    log_x = {x:a for a,x in enumerate(rows)}
    log_y = {y:b for b,y in enumerate(cols)}
    left = orbit(p, pow(9,r,p))
    right = orbit(p, pow(25,t,p))
    assert len(left) == n and len(right) == m
    actual = {(first,second) for pts in cells.values()
              for first in pts for second in pts if first != second}
    recovered = set()
    for u in left[1:]:
        for v in right[1:]:
            if u == v:
                continue
            X = z*(1-v)*pow(u-v,-1,p) % p
            Y = (z-X) % p
            if X not in log_x or Y not in log_y:
                continue
            first = (log_x[X],log_y[Y])
            second = (log_x[u*X % p],log_y[v*Y % p])
            assert (first,second) not in recovered
            recovered.add((first,second))
    assert actual == recovered


def shared_targets():
    h, k = orders(4051)
    assert (h, k) == (405, 2025) and prime_factors(h*k) == {3, 5}
    hist, groups = equality_data(4051, (0, 0), 6, 5)
    assert hist == {0: 6360, 1: 198, 2: 3}
    assert groups == {
        (29, 26): ([(29, 1970), (353, 1160)], True),
        (7, 68): ([(7, 68), (250, 1607)], False),
        (74, 57): ([(236, 462), (317, 138)], False)}
    assert Fraction(198+4*3, 81**2 * 125**2) == Fraction(14, 6834375)
    for cell, (points, same) in sorted(groups.items()):
        labels = (pow(9,25*cell[0],4051), pow(25,25*cell[1],4051))
        assert labels == {(29,26):(3373,3373),(7,68):(3641,1459),(74,57):(2480,3875)}[cell]
        print('4051 fixed z=6:', cell, 'S' if same else 'D', points,
              [(pow(9,a,4051),pow(25,b,4051)) for a,b in points])
    assert order(4051, 10) == 4050 and pow(6*pow(100, -1, 4051), 405, 4051) == 1
    mixed = []
    for c in PARITIES:
        counts = []
        for j in range(10):
            hist, pts = equality_data(4051, c, pow(10, j, 4051), 5)
            check_anchor_bijection(4051, c, pow(10,j,4051), 5)
            assert max(hist) <= 2
            same = sum(flag for pairs, flag in pts.values())
            counts.append((same, len(pts)-same))
            if 0 < same < len(pts):
                mixed.append((c, j, same, len(pts)-same))
        print('4051 (same, different), ten z-orbits, c =', c, counts)
    assert mixed == [((0, 0), 2, 1, 2), ((0, 1), 2, 1, 2)]
    hist10, eq10 = equality_data(4051,(0,0),10,5)
    assert hist10 == {0:6369,1:188,2:4}
    assert {k:flag for k,(pts,flag) in eq10.items()} == {
        (1,12):False, (4,26):False, (9,70):False, (70,19):False}
    admissible = [p for p in range(51, 4052, 100) if prime(p)]
    native = [(p, *orders(p)) for p in admissible
              if sorted(primary(v, 5) for v in orders(p)) == [5, 25]]
    assert len(admissible) == 14 and native == [(1051,105,525),(4051,405,2025)]
    print('14-prime progression; native shapes:', native)

    # Perturb just the last-prime condition, on the excluded prime in this list.
    cells, shape, lower, _, _ = grouped(1051, (1, 0), 107, 5)
    check_anchor_bijection(1051, (1,0), 107, 5)
    assert shape == (5, 25) and lower == (21, 21)
    assert cells[0, 14] == [(0,14),(21,308),(63,497)]
    assert [(3*pow(9,a,1051) % 1051,pow(25,b,1051)) for a,b in cells[0,14]] == [
        (3,104),(962,196),(28,79)]
    assert max(prime_factors(105*525)) == 7
    print('1051, c=10, z=107, full 5-layer but last=7:', cells[0, 14])

    cells, shape, lower, _, _ = grouped(4051, (1, 0), 0, 5)
    assert shape == (5,25) and lower == (81,81)
    assert pow(3,405,4051) == 4050 and (202,0) in cells[40,0]
    assert len(cells[40,0]) == 5
    print('4051, c=10, z=0:', cells[40,0])

    # New shared-target observations with an arbitrarily chosen full layer.
    # No new vote on the earlier arbitrary-order upper bound.
    check_anchor_bijection(991,(0,0),3,3)
    hist, eq = equality_data(991, (0,0), 3, 3)
    assert hist == {0:2938,1:84,2:3}
    assert {cell: value[1] for cell, value in eq.items()} == {
        (0,34):False, (1,17):False, (28,38):True}
    assert Fraction(84+4*3, 55**2 * 27**2) == Fraction(32,735075)
    selected = [p for p in range(19, 992, 36) if prime(p) and
                sorted(primary(v,3) for v in orders(p)) == [3,9]]
    assert selected == [127, 199, 739, 991]
    for p in selected[:-1]:
        h, k = orders(p)
        d = gcd(h, k)
        gen = next(x for x in range(2,p) if order(p,x) == p-1)
        for c in PARITIES:
            for j in range((p-1)//d):
                hist, eq = equality_data(p, c, pow(gen,j,p), 3)
                assert len({mark for pts, mark in eq.values()}) <= 1
                if p == 127:
                    assert len(eq) <= 1
    # Both types occur at 127 with different z, as recorded.
    _, eq1 = equality_data(127,(0,0),1,3)
    _, eq3 = equality_data(127,(0,0),3,3)
    assert eq1 == {(6,2): ([(27,9),(34,2)],True)}
    assert eq3 == {(3,4): ([(17,4),(45,11)],False)}
    assert grouped(127,(0,1),0,3)[0][0,3] == [(0,10),(21,3),(42,17)]
    # The seven primitive-anchor signatures specifically printed in §5.2.
    logs = {x:i for i,x in enumerate(orbit(127,3))}
    assert logs[5] == 87 and len(logs) == 126
    v = pow(3,42,127)
    tags = []
    for i in (1,2,4,5,6,7,8):
        u = pow(3,14*i,127)
        x = (1-v)*pow(u-v,-1,127) % 127
        tags.append((logs[x] % 2, logs[(1-x) % 127] % 6))
    assert tags == [(0,0),(1,0),(0,5),(1,5),(1,3),(1,1),(0,1)]
    print('991 common-z cells: ', sorted(equality_data(991,(0,0),3,3)[1]))
    print('Earlier 3-layer candidates: ', selected[:-1], '; 127 signatures', tags)


def boundary_controls():
    # Only the stated local examples, with their original denominators.
    _, _, pts = fibres(19,(0,0),2)
    assert pts == [(0,0),(2,8),(5,5),(7,2),(8,4)]
    five = (len(pts), len({(a%3,b%3) for a,b in pts}),
            sum(a in (0,7,8) and b in (0,4,2) for a,b in pts),
            sum(a%3 == b%3 == 2 for a,b in pts), sum(a%3 == 2 for a,b in pts))
    assert five == (5,4,3,2,3)
    rows, cols, pts = fibres(163,(0,0),10)
    assert (len(rows),len(cols)) == (81,27)
    subset = {1+3*i+27*j for i in range(3) for j in range(3)}
    assert [(a,b) for a,b in pts if a in subset and 3<=b<=5] == [(4,5),(28,3),(31,4)]
    w = next(x for x in rows if x != 1 and pow(x,3,163) == 1)
    assert sum((rows[a]+cols[b]-1-w) % 163 == 0
               for a in range(0,81,9) for b in range(0,27,9)) == 2
    assert orders(1459) == (729,243)
    long = {pow(9,3*i,1459) for i in range(243)}
    short = {pow(25,9*j,1459) for j in range(27)}
    reps = (1,2,3,6,9,18)
    assert len(long) == 243 and len(short) == 27
    assert set.union(*[{r*x % 1459 for x in long} for r in reps]) == set(range(1,1459))
    summaries = []
    for r in reps:
        hist = Counter((r*x+y)%1459 for x in long for y in short)
        positive = [hist[z] for z in range(1,1459)]
        summaries.append((min(positive),max(positive),hist[0]))
    assert summaries == [(1,10,0),(1,9,27),(1,8,0),(1,9,0),(1,9,0),(1,10,0)]
    _, _, pts = fibres(1459,(0,0),1)
    assert len(pts) == 121 and len({(a%3,b%9) for a,b in pts}) == 27
    # 127 nonproduct coupling in §7: every i and every j has the advertised marginal.
    cells = grouped(127,(0,0),1,3)[0]
    hits = {((a-6)//7,(b-2)//7) for a,b in cells[6,2]}
    law = [(i,(1-i)%3) for i in range(9)]
    assert len(set(i for i,j in law)) == 9 and Counter(j for i,j in law) == {0:3,1:3,2:3}
    assert hits == {(3,1),(4,0)} and sum(pt in hits for pt in law) == 2
    print('Original boundary controls: 19', five, '; 163 2/27 and 3/27;',
          '1459 six rectangles', summaries, '; 127 coupling 2/9')


def frozen_comparison(path):
    source = Path(path)
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    assert digest == 'ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674'
    spec = spec_from_file_location('frozen_fibrekit', source)
    kit = module_from_spec(spec)
    spec.loader.exec_module(kit)
    checks = [(4051,(0,0),6,5,(29,26)),(4051,(0,0),6,5,(7,68)),
              (4051,(0,0),6,5,(74,57)),(4051,(1,0),0,5,(40,0)),
              (1051,(1,0),107,5,(0,14)),(991,(0,0),3,3,(28,38)),
              (991,(0,0),3,3,(0,34)),(991,(0,0),3,3,(1,17)),
              (127,(0,0),1,3,(6,2)),(127,(0,0),3,3,(3,4)),(127,(0,1),0,3,(0,3))]
    for p, c, z, ell, cell in checks:
        assert kit.periods(p) == orders(p)
        assert kit.top_prime(p) == max(prime_factors(prod(orders(p))))
        assert kit.fibre(p,c,z) == fibres(p,c,z)[2]
        cells, (n,m), _, _, _ = grouped(p,c,z,ell)
        count, e, f = kit.slice_count(p,c,z,ell,*cell)
        assert (ell**e, ell**f, count) == (n, m, len(cells[cell]))
    print('Frozen fibrekit periods, last prime, fibre and slice:', len(checks), 'checks')


if __name__ == '__main__':
    if not __debug__ or len(sys.argv) > 2:
        sys.exit('Use python3 -I -B -S W4-R04-S1-verify.py [fibrekit.py], without -O.')
    wall, cpu = perf_counter(), process_time()
    census3()
    five_certificate()
    seven_certificate()
    shared_targets()
    boundary_controls()
    if len(sys.argv) == 2:
        frozen_comparison(sys.argv[1])
    print(f'PASS; wall={perf_counter()-wall:.6f} s; CPU={process_time()-cpu:.6f} s')
