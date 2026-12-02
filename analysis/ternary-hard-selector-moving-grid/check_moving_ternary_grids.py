from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


p, n, m = 5, 5**4, 6
q, T, B = p**2, n, 9
length = 36
assert gcd(m, n) == 1 and q*q == n


def phase(rho, x):
    return F(rho*x*x, 2*m*n) + F(x*x, 200*T*T)


def reference(x):
    return F(x*x, 2*m*n)


def gamma(rho, h):
    return F((rho-1)*h, n) + F(m*h, 100*T*T)


def level(x):
    return x[0] + x[1] - x[2]


def add(x, half, sign):
    return tuple(a+sign*b for a, b in zip(x, half))


def admit(j, left_closed, right_closed):
    return (0 < j or (left_closed and j == 0)) and (
        j < B or (right_closed and j == B)
    )


def cyclotomic_reduction(terms):
    step = n//p
    top = n-step
    out = [0]*top
    for exponent, count in terms.items():
        if exponent < top:
            out[exponent] += count
        else:
            for j in range(p-1):
                out[exponent-top+j*step] -= count
    return out


# After stripping the common amplitude eta^2, the exact reference coefficient
# is n at a=h and zero at all other modes, including nonunit mode differences.
h = -3
for a in range(n):
    exponents = Counter(((h-a)*x) % n for x in range(n))
    expected = Counter({0: n}) if a == h % n else Counter()
    assert cyclotomic_reduction(exponents) == cyclotomic_reduction(expected)

for rho in (0, 3, 5):
    inverse = {b: set() for b in range(q)}
    for h in range(q):
        k = round(n*gamma(rho, h))
        eps = gamma(rho, h) - F(k, n)
        assert k == (rho-1)*h and abs(eps) <= F(1, 100*T)
        if h:
            assert n*gamma(rho, h) != k
        raw_modes = range(h, n, q)
        actual_bins = {(a+k) % q for a in raw_modes}
        assert actual_bins == {rho*h % q}
        for b in actual_bins:
            inverse[b].add(h)
        for x in (-17, 0, 11, 42):
            half = m*h//2
            assert reference(x+half)-reference(x-half) == F(h*x, n)
            pair = phase(rho, x+half)-phase(rho, x-half)
            assert pair == F(h*x, n) + gamma(rho, h)*x
    g = gcd(rho, q)
    assert Counter(map(len, inverse.values())) == Counter(
        {multiplicity: count for multiplicity, count in ((g, q//g), (0, q-q//g))
         if count}
    )
print("physical class inverse sizes for rho=0,3,5:", 25, 1, 5)

I = range(length)
box = set(product(I, repeat=3))


def exact_spectrum(rho, points):
    return Counter(sum(phase(rho, x) for x in row) % 1 for row in points)


def midpoint_pair_spectrum(rho, points, half):
    return Counter(sum(phase(rho, a+b)-phase(rho, a-b)
                       for a, b in zip(x, half)) % 1 for x in points)


counted = Counter(level(x) for x in box)
for j in range(B+1):
    target = length**2-j*(j+1)//2-(length-1-j)*(length-j)//2
    assert counted[j] == target

for rho in (0, 3):
    atom0 = exact_spectrum(rho, (x for x in box if level(x) == 0))
    atomB = exact_spectrum(rho, (x for x in box if level(x) == B))
    assert sum(atom0.values()) == 666 and sum(atomB.values()) == 900
    if rho == 0:
        assert all(0 <= theta <= F(3, 200) for theta in atom0.keys() | atomB.keys())
    literal = {(left, right): exact_spectrum(
        rho, (x for x in box if admit(level(x), left, right)))
        for left, right in product((False, True), repeat=2)}
    assert literal[True, True] == literal[False, True] + atom0
    assert literal[False, True] == literal[False, False] + atomB
    assert literal[True, False] == literal[False, False] + atom0
    assert literal[True, True] == literal[True, False] + atomB

    for h in ((1, 1, 2), (1, 1, 1), (1, -1, 1), (2, 1, 1)):
        for sign in (-1, 1):
            half = tuple(sign*m*j//2 for j in h)
            s_half = level(half)
            rows = tuple(sorted({x-a for x in I} & {x+a for x in I}) for a in half)
            mids = set(product(*rows))
            for left, right in product((False, True), repeat=2):
                omega = {x for x in box if admit(level(x), left, right)}
                direct = {add(y, half, -1) for y in omega
                          if add(y, half, -2) in omega}
                hard = {j for j in range(-B, 2*B+1)
                        if admit(j+s_half, left, right) and admit(j-s_half, left, right)}
                predicted = {x for x in mids if level(x) in hard}
                assert direct == predicted
                # Exact constant-term Fourier selector on a mesh without wrap.
                mesh = 5*length + 1
                projected = {x for x in mids if any((level(x)-j) % mesh == 0 for j in hard)}
                assert projected == direct
                by_modes = Counter(
                    sum((F(rho*sign*j, n) + F(2*a, 100*T*T))*x
                        for j, a, x in zip(h, half, row)) % 1
                    for row in predicted
                )
                assert by_modes == midpoint_pair_spectrum(rho, direct, half)

powerT, powerB, powerM = F(4, 5), F(57, 80), F(3, 8)
assert 3*powerT/4 + powerB - powerT == F(41, 80)
assert F(13, 8)*powerT + powerB - (F(7, 4)*powerT + powerB/2) == F(41, 160)
assert F(3, 2)*(powerM+powerT) - (F(7, 4)*powerT+powerB/2) == F(1, 160)
print("both endpoint atom masses:", counted[0], counted[B])
print("literal midpoint intersections, no-wrap projection, and signed phases: exact")
print("majorant inflation 41/80; signed obstruction 41/160; repaired norm saving 1/160")
