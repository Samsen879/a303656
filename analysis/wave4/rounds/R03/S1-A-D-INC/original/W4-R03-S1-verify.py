#!/usr/bin/env python3
"""Exact replay of the scoped W4-R03-S1 trace revision. Python 3.10+, stdlib."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
from math import comb, gcd, isqrt, lcm
from time import perf_counter, process_time


def determinant(matrix):
    """Bareiss elimination with row pivots and exact division at every step."""
    a = [row[:] for row in matrix]
    size = len(a)
    assert size and all(len(row) == size for row in a)
    sign, last = 1, 1
    for k in range(size - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, size) if a[i][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        for i in range(k + 1, size):
            for j in range(k + 1, size):
                numerator = a[k][k] * a[i][j] - a[i][k] * a[k][j]
                a[i][j], remainder = divmod(numerator, last)
                assert remainder == 0
            a[i][k] = 0
        last = a[k][k]
    return sign * a[-1][-1]


def factor(n):
    """Complete trial division on the bounded witness progressions and their periods."""
    factors = []
    d = 2
    while d * d <= n:
        if n % d == 0:
            factors.append(d)
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def cycles(p, c=(0, 0)):
    assert p > 3 and p % 4 == 3 and all(p % d for d in range(2, isqrt(p) + 1))
    def orbit(first, step):
        values = [first]
        x = first * step % p
        while x != first:
            values.append(x)
            assert len(values) <= p - 1
            x = x * step % p
        assert len(set(values)) == len(values)
        return values
    return orbit(3 ** c[0], 9), orbit(5 ** c[1], 25)


def fibre(A, B, p, z):
    column = {v: j for j, v in enumerate(B)}
    return [(i, column[(z - u) % p]) for i, u in enumerate(A) if (z - u) % p in column]


def layer(A, B, p, ell, cell):
    def complementary_part(order):
        while order % ell == 0:
            order //= ell
        return order
    r, t = complementary_part(len(A)), complementary_part(len(B))
    a, b = cell
    assert 0 <= a < r and 0 <= b < t
    rows, cols = range(a, len(A), r), range(b, len(B), t)
    return rows, cols, max(len(rows), len(cols))


def norm25(i, j, b):
    # Rows: T^shift * (T^j - T^i - T^(i+b) + T^b) mod Phi_25(T).
    # T^25=1; for d=20,...,24 replace T^d by -sum_{k=1}^4 T^(d-5k).
    matrix = []
    for shift in range(20):
        row = [0] * 25
        for degree, coefficient in ((j, 1), (i, -1), (i + b, -1), (b, 1)):
            row[(degree + shift) % 25] += coefficient
        for d in range(20, 25):
            for k in range(1, 5):
                row[d - 5 * k] -= row[d]
        matrix.append(row[:20])
    return abs(determinant(matrix))


def conjugate_norm25(i, j, b):
    # Multiply all 20 conjugate four-term polynomials in Z[T]/(T^25-1).
    coeff = [1] + [0]*24
    for u in range(1,25):
        if u % 5 == 0:
            continue
        nxt = [0]*25
        for d,t in enumerate(coeff):
            for exponent,sign in ((j,1),(i,-1),(i+b,-1),(b,1)):
                nxt[(d+u*exponent) % 25] += sign*t
        coeff = nxt
    # Reduce the final product modulo Phi_25.
    for d in range(20,25):
        for k in range(1,5):
            coeff[d-5*k] -= coeff[d]
    assert not any(coeff[1:20])
    return abs(coeff[0])


def certificate5():
    triples = {tuple(sorted({a, (a + d) % 5, (a + 2*d) % 5}))
               for a in range(5) for d in range(1, 5)}
    assert triples == set(combinations(range(5), 3))
    rows = [(i,j,b) for i in (1,5) for b in (5,10,15,20)
            for j in range(1,25) if b != i and j != i]
    values = [norm25(*row) for row in rows]
    assert values == [conjugate_norm25(*row) for row in rows]
    assert len(values) == 161 and len(set(values)) == 24 and min(values) > 0
    assert max(values) == 503284375 < 3**19
    union = lcm(*values)
    assert union == 124794915899007780074474249453653567772139993628514153330078125
    def screen(n, m):
        return gcd(union, pow(9, n * 3**19, union) - 1,
                   pow(25, m * 3**19, union) - 1)
    survivors = (screen(5, 25), screen(25, 5))
    print("5 x 25: rows, distinct, max, two arithmetic gcds:",
          len(values), len(set(values)), max(values), survivors)
    # A putative characteristic must divide the corresponding gcd and be 1 mod 25.
    assert survivors == (11,11) and 11 % 25 != 1


def convolution(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i + j] += a * b
    return result


def poly_resultant(f,g):
    """Resultant via Euclidean remainders over Q, separate from the matrix method."""
    m,n = len(f)-1,len(g)-1
    if n == 0:
        return Fraction(g[0]**m)
    rem = list(map(Fraction,f))
    while len(rem) >= len(g):
        k = len(rem)-len(g)
        multiple = rem[-1] / g[-1]
        for i,b in enumerate(g):
            rem[i+k] -= multiple*b
        while rem and rem[-1] == 0:
            rem.pop()
    if not rem:
        return Fraction(0)
    den = lcm(*(a.denominator for a in rem))
    integral = [int(a*den) for a in rem]
    content = gcd(*integral)
    primitive = [a//content for a in integral]
    r = len(primitive)-1
    return ((-1)**(m*n) * g[-1]**(m-r) * Fraction(content,den)**n
            * poly_resultant(g,primitive))


def certificate7():
    C = {}
    for i in range(1, 7):
        coefficients = [(-1)**j * comb(49, j) for j in range(i, 50, 7)]
        assert all(a % 49 == 0 for a in coefficients)
        C[i] = [a // 49 for a in coefficients]
    def minor(i):
        return [a - b for a, b in zip(convolution(C[i], C[i + 2]),
                                        convolution(C[i + 1], C[i + 1]))]
    def resultant(left, right):
        assert len(left) == len(right) == 13 and left[-1] and right[-1]
        rows = [[0]*k + poly + [0]*(11 - k) for poly in (left, right)
                for k in range(12)]
        answer = abs(determinant(rows))
        assert answer == abs(poly_resultant(left,right))
        return answer
    first = resultant(minor(1), minor(3))
    second = resultant(minor(1), minor(4))
    assert (first.bit_length(), second.bit_length()) == (1387, 1377)
    assert gcd(first, second) == 2**26 * 5**13 * 7**144
    print("7 x 49: determinant bits:", first.bit_length(), second.bit_length(),
          "gcd = 2^26 * 5^13 * 7^144")


def certificate3():
    shapes = [(3, 9), (3, 27), (9, 27)]
    pairs = [(gcd(9**h - 1, 25**k - 1), gcd(9**k - 1, 25**h - 1))
             for h, k in shapes]
    assert pairs == [(56, 56), (56, 56), (1064, 1064)]
    assert [tuple(map(len, cycles(p))) for p in (7, 19)] == [(3, 3), (9, 9)]
    print("ascending 3: gcds", pairs)


def fixed_targets():
    rows = [
        (127, (0, 0), 1, 3, (6, 2), True, [(27, 9), (34, 2)]),
        (127, (0, 0), 3, 3, (3, 4), False, [(17, 4), (45, 11)]),
        (127, (0, 1), 0, 3, (0, 3), False, [(0, 10), (21, 3), (42, 17)]),
        (991, (0, 0), 3, 3, (28, 38), True, [(28, 423), (138, 93)]),
        (991, (0, 0), 3, 3, (0, 34), False, [(0, 89), (55, 474)]),
        (4051, (0, 0), 6, 5, (29, 26), True, [(29, 1970), (353, 1160)]),
        (4051, (0, 0), 6, 5, (7, 68), False, [(7, 68), (250, 1607)])]
    periods = {127: (63, 21), 991: (165, 495), 4051: (405, 2025)}
    for p, c, z, ell, cell, same, expected in rows:
        A, B = cycles(p, c)
        assert (len(A), len(B)) == periods[p]
        ra, rb, L = layer(A, B, p, ell, cell)
        direct = [(i, j) for i in ra for j in rb if (A[i] + B[j]) % p == z]
        by_fibre = [(i, j) for i, j in fibre(A, B, p, z) if i in ra and j in rb]
        assert direct == by_fibre == expected
        assert (pow(A[cell[0]], L, p) == pow(B[cell[1]], L, p)) == same
        print("witness", p, c, z, ell, cell, "S" if same else "D",
              f"{len(direct)}/{len(ra)*len(rb)}", [(A[i],B[j]) for i,j in direct])
    # Two prescribed fixed-target data sets from the red-team report, sections 3 and 4.
    for p, z, modulus, expected in [
        (991, 3, 55, {(28, 38), (0, 34), (1, 17)}),
        (4051, 6, 81, {(29, 26), (7, 68), (74, 57)})]:
        A, B = cycles(p)
        counts = Counter((i % modulus, j % modulus) for i, j in fibre(A, B, p, z))
        assert max(counts.values()) == 2
        assert {q for q, v in counts.items() if v == 2} == expected
        L = max(len(A)//modulus,len(B)//modulus)
        eq_same = {(i,j) for i,j in expected if pow(A[i],L,p) == pow(B[j],L,p)}
        assert eq_same == {991:{(28,38)}, 4051:{(29,26)}}[p]
        histogram = (modulus**2-len(counts), sum(v == 1 for v in counts.values()), len(expected))
        assert histogram == {991:(2938,84,3), 4051:(6360,198,3)}[p]
        area = len(A)*len(B)//modulus**2
        moment = Fraction(histogram[1]+4*histogram[2],modulus**2*area**2)
        assert moment == {991:Fraction(32,735075),4051:Fraction(14,6834375)}[p]
        print("all equality cells for", p, "z =", z, sorted(expected),
              "histogram", histogram, "Haar second moment", moment)
    # The seven possible uniquely oriented collisions for p=127, ell=3.
    p, g = 127, 3
    logs = {pow(g, j, p): j for j in range(126)}
    assert len(logs) == 126 and logs[5] == 87
    v = pow(g, 42, p)
    signatures = []
    for i in (1, 2, 4, 5, 6, 7, 8):
        u = pow(g, 14*i, p)
        x = (1-v) * pow((u-v) % p, -1, p) % p
        y = (1-x) % p
        signatures.append((logs[x] % 2, logs[y] % 6))
    assert signatures == [(0,0),(1,0),(0,5),(1,5),(1,3),(1,1),(0,1)]
    assert len(set(signatures)) == 7
    print("p=127 anchor signatures", signatures)


def subgroup_order(p, g):
    order = p - 1
    for d in factor(order):
        while order % d == 0 and pow(g, order // d, p) == 1:
            order //= d
    return order


def minimal_witnesses():
    # These are sublists of the frozen finite ranges in R02-S5 §§3–4.
    def prime_progression(start, stop, stride):
        return [p for p in range(start, stop+1, stride)
                if all(p % d for d in range(2, isqrt(p)+1))]
    def primary_part(k, ell):
        part = 1
        while k % ell == 0:
            k //= ell
            part *= ell
        return part
    small = []
    for p in prime_progression(19, 991, 36):
        h, k = subgroup_order(p, 9), subgroup_order(p, 25)
        if sorted((primary_part(h,3), primary_part(k,3))) == [3,9]:
            small.append((p,h,k))
    assert [p for p,_,_ in small] == [127,199,739,991]
    print("native {3,9} candidates through 991", small)
    # Only three earlier primes. For a common target, both anchor
    # coordinates must have the same parent-coset labels for both pairs.
    for p,h,k in small[:-1]:
        A, B = cycles(p)
        big, short = (A,B) if primary_part(h,3) == 9 else (B,A)
        eta = big[len(big)//9]
        v = pow(eta,3,p)
        types = {}
        for i in (1,2,4,5,6,7,8):
            u = pow(eta,i,p)
            x = (1-v) * pow((u-v) % p,-1,p) % p
            y = (1-x) % p
            same = pow(x,9,p) == pow(y,9,p)
            key = pow(x,len(big),p), pow(y,len(short),p)
            types.setdefault(key,set()).add(same)
        assert all(len(vset) == 1 for vset in types.values())
    progression = prime_progression(51, 4051, 100)
    candidates = []
    for p in progression:
        h,k = subgroup_order(p,9), subgroup_order(p,25)
        if sorted((primary_part(h,5), primary_part(k,5))) == [5,25]:
            candidates.append((p,h,k,max(factor(h*k))))
    assert len(progression) == 14
    assert [p for p,h,k,top in candidates if top == 5] == [4051]
    print("native {5,25} candidates through 4051 from 14 primes", candidates)


def classify_4051():
    # Enumerate ten target orbits, four parities, and admissible ordered
    # ratio pairs within the native 5 x 25 layer. No loop over field targets.
    p = 4051
    assert subgroup_order(p,10) == 4050
    A,B = cycles(p)
    g5,g25 = A[81], B[81]
    pairs = [(pow(g5,i,p),pow(g25,j,p)) for i in range(1,5) for j in range(1,25)]
    anchors = []
    for u,v in pairs:
        if u == v:
            continue
        x = (1-v)*pow((u-v)%p,-1,p) % p
        y = (1-x)%p
        anchors.append((x,y,pow(x,25,p) == pow(y,25,p)))
    assert len(anchors) == 92
    both = []
    for c1 in (0,1):
        for c2 in (0,1):
            for j in range(10):
                z = pow(10,j,p)
                oriented = [0,0]  # first different, then same
                for x,y,same in anchors:
                    if (pow(z*x,405,p) == pow(3**c1,405,p)
                            and pow(z*y,2025,p) == pow(5**c2,2025,p)):
                        oriented[int(same)] += 1
                assert all(t % 2 == 0 for t in oriented)
                diff,same_count = [t//2 for t in oriented]
                if diff and same_count:
                    both.append((c1,c2,j,same_count,diff))
    assert both == [(0,0,2,1,2),(0,1,2,1,2)]
    assert pow(6*pow(100,-1,p)%p,405,p) == 1
    print("4051 common-type orbits (c1,c2,j,same,different)", both)


def adverse_controls():
    p = 19
    A, B = cycles(p)
    pts = fibre(A, B, p, 2)
    assert pts == [(0, 0), (2, 8), (5, 5), (7, 2), (8, 4)]
    projected = {(i % 3, j % 3) for i, j in pts}
    section = [(i,j) for i,j in pts if i in {0,7,8} and j in {0,4,2}]
    terminal = [(i,j) for i,j in pts if i % 3 == j % 3 == 2]
    partial = [(i,j) for i,j in pts if i % 3 == 2]
    assert tuple(map(len,(pts,projected,section,terminal,partial))) == (5,4,3,2,3)
    print("p=19 full, projection, product section, terminal, partial: 5 4 3 2 3")
    p = 163
    A, B = cycles(p)
    assert (len(A),len(B)) == (81,27)
    rows = sorted(1+3*u+27*v for u in range(3) for v in range(3))
    cols = [3,4,5]
    pinned = [(a,b) for a in rows for b in cols if (A[a]+B[b]) % p == 10]
    assert pinned == [(4,5),(28,3),(31,4)]
    print("p=163 four canonical pins", pinned)
    # Reduced six-coset certificate for the specified forward projection.
    # Iterate the six frozen rectangles, avoiding a second all-target sweep.
    p = 1459
    A, B = cycles(p)
    assert (len(A),len(B)) == (729,243)
    short = [u for u in range(1,p) if pow(u,27,p) == 1]
    long = [u for u in range(1,p) if pow(u,243,p) == 1]
    reps = (1,2,3,6,9,18)
    assert len(short) == 27 and len(long) == 243
    assert len({pow(r,243,p) for r in reps}) == 6
    summaries = []
    for r in reps:
        hist = [0]*p
        for u in long:
            for v in short:
                hist[(r*u+v) % p] += 1
        summaries.append((min(hist[1:]), max(hist[1:]), hist[0]))
    assert summaries == [(1,10,0),(1,9,27),(1,8,0),(1,9,0),(1,9,0),(1,10,0)]
    pts = fibre(A,B,p,1)
    assert len(pts) == 121 and len({(a%3,b%9) for a,b in pts}) == 27
    print("p=1459 six coset summaries", summaries)


def compare_reference(path):
    """Optional: compare seven specified slices against the supplied fibrekit.py."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("frozen_fibrekit", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for p,c,z,ell,cell in [
        (127,(0,0),1,3,(6,2)), (127,(0,0),3,3,(3,4)), (127,(0,1),0,3,(0,3)),
        (991,(0,0),3,3,(28,38)), (991,(0,0),3,3,(0,34)),
        (4051,(0,0),6,5,(29,26)), (4051,(0,0),6,5,(7,68))]:
        A,B = cycles(p,c)
        assert module.periods(p) == (len(A),len(B))
        assert module.fibre(p,c,z) == fibre(A,B,p,z)
        ra,rb,_ = layer(A,B,p,ell,cell)
        N,e,f = module.slice_count(p,c,z,ell,*cell)
        assert (ell**e,ell**f) == (len(ra),len(rb))
        assert N == sum((A[i]+B[j])%p == z for i in ra for j in rb)
    print("supplied fibrekit: seven fixed slices, native periods and fibres agree")


if __name__ == "__main__":
    import sys
    if not __debug__:
        sys.exit("Run Python without -O or -OO so all assertions are active.")
    wall, cpu = perf_counter(), process_time()
    certificate3()
    certificate5()
    certificate7()
    fixed_targets()
    minimal_witnesses()
    classify_4051()
    adverse_controls()
    if len(sys.argv) == 2:
        compare_reference(sys.argv[1])
    elif len(sys.argv) > 2:
        sys.exit("Usage: python3 -I W4-R03-S1-verify.py [fibrekit.py]")
    print(f"PASS; wall={perf_counter()-wall:.6f} s; CPU={process_time()-cpu:.6f} s")
