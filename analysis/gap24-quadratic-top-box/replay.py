"""Exact finite replay for the quadratic top-box grouping."""
from fractions import Fraction
from itertools import combinations, product
from math import factorial, isqrt, prod


V, R = 2**15, 109
TOP = (16417, 16421, 16433)
TRACKED = (5, R, *TOP)
N = 216 * prod(TRACKED)
X, H = V**128, 2**1280
Z = Fraction(X, 3) + Fraction(7, 10)


def is_prime(p):
    return p >= 2 and all(p % d for d in range(2, isqrt(p) + 1))


def box(p):
    index = 0
    while p * p <= V:
        p *= p
        index += 1
    return index


def elementary(primes, order, marks):
    # The common denominator is prod(primes), including when x_p is specialized.
    numerator = [1] + [0] * order
    for p in primes:
        value = marks.get(p, 2)
        for k in range(order, 0, -1):
            numerator[k] = p * numerator[k] + value * numerator[k - 1]
        numerator[0] *= p
    return numerator


split = [p for p in range(5, V + 1, 4) if is_prime(p)]
boxes = [[p for p in split if box(p) == j] for j in range(max(map(box, split)) + 1)]


def truncations(primes, cutoff, marks):
    counts = elementary(primes, cutoff + 1, marks)
    return sum((-1)**k * counts[k] for k in range(cutoff + 1)), counts[cutoff + 1]


def brun(marks):
    # Common product denominator is the same at every evaluation.
    values = [truncations(primes, 12 + 2*j, marks)
              for j, primes in enumerate(boxes)]
    return prod(u for u, _ in values) - sum(
        spill * prod(u for j, (u, _) in enumerate(values) if j != i)
        for i, (_, spill) in enumerate(values))


def source_derivative(marks):
    return brun(marks) - brun(marks | {R: R + 2})


def norm(matrix):
    a, b, c, d = matrix
    assert (a - d) % 2 == (b + c) % 2 == 0
    return ((a - d)//2)**2 + ((b + c)//2)**2


def incidence(matrix, p):
    a, b, c, d = matrix
    i = next(i for i in range(p) if i*i % p == p-1)
    return sum((c+s*f*b+i*(s*d-f*a)) % p == 0
               for s, f in product((-1, 1), repeat=2))


def put_in_window(matrix):
    a, b, c, d = matrix
    dx, dy = N*c//2, N*d//2
    quadratic = dx*dx + dy*dy
    linear = dx*(a-d) + dy*(b+c)
    target = (Z + Fraction(H, 3)).__ceil__()
    disc = linear**2 + 4*quadratic*(target-norm(matrix))
    t = (isqrt(disc)-linear)//(2*quadratic)
    moved = (a+N*t*c, b+N*t*d, c, d)
    while norm(moved) < target:
        t += 1
        moved = (a+N*t*c, b+N*t*d, c, d)
    return moved


ell = 1 + V.bit_length()
Y = ell * (1 + ell.bit_length())
assert Y <= R <= ell**6//2
assert V//2 < min(TOP) and max(TOP) <= V
assert all(p in split for p in TRACKED) and box(R) > 0
assert all(box(q) == 0 for q in TOP)
assert split[:2] == [5, 13] and 5 <= 2*(ell-1) < 5*13
assert sum(p < 25 for p in split) <= 12 + 2*box(5)
assert len(boxes[box(5)]) <= 12 + 2*box(5)
assert 5*R < ell**7 and 5*R*prod(TOP[-2:]) <= V**29
assert X == V**128 and H**3 == X**2
assert Fraction(X, 3) <= Z <= X
assert N == 521507439231547320

E = lambda k: Fraction(3**k, factorial(k))
assert 150*E(13)/(1-Fraction(9, 14*15)) < Fraction(1, 20)
assert Fraction(420, 19)*(E(12)/20+E(13)) < Fraction(7, 1000)
assert Fraction(420, 19)*(21*E(12)/20+E(11)/20+E(13)) < Fraction(37, 1000)
assert 1-Fraction(1237, 1000)**2*Fraction(5, 9) > Fraction(1, 8)

base = source_derivative({})
assert base > 0
at_one = {q: source_derivative({q: q}) for q in TOP}
linear = {q: 1-Fraction(at_one[q], base) for q in TOP}
quadratic = {}
for q, s in combinations(TOP, 2):
    rest = [p for p in boxes[0] if p not in (q, s)]
    e = elementary(rest, 13, {})
    U, V_overflow = truncations(boxes[0], 12, {q: q, s: s})
    assert U == q*s*(e[12]+e[11])
    assert V_overflow == q*s*(e[13]+2*e[12]+e[11])
    both = source_derivative({q: q, s: s})
    quadratic[q, s] = 1 + Fraction(both-at_one[q]-at_one[s], base)
    mix = (source_derivative({q: q+2, s: s+2})
           - source_derivative({q: q+2}) - source_derivative({s: s+2}) + base)
    assert Fraction(mix, base)*Fraction(q-2, q)*Fraction(s-2, s) == quadratic[q, s]
    assert Fraction(9, 10) < quadratic[q, s] < Fraction(11, 10)
assert all(Fraction(99, 100) < c < Fraction(101, 100) for c in linear.values())
print("Literal double specialization, unrestricted quadratic minimum, and derivative ratios verified.")

# Integer seeds from the two native mod-216 SL2 classes and split-local CRT.
fixtures = [
    (73, (1, 1, 1),
     (1524275162704677588, 806749631086932125837287670073179364,
      1541598528943118588, 815918329537182878863737979138092762)),
    (73, (2, 1, 0),
     (2064843713329443348, 882853456596035637168104257006029204,
      893686827951441788, 382108582881107307224811460657237962)),
    (181, (1, 1, 1),
     (1524275162704677588, 688352596962375113127836909320795464,
      942830728343934628, 425776130341117579879410835270472982)),
    (181, (2, 1, 0),
     (2064843713329443348, 1578659983500776723981934384576249624,
      294919027352257828, 225478017463735391747706400545602502)),
]
for phase, expected, matrix in fixtures:
    moved = put_in_window(matrix)
    a, b, c, d = moved
    m = norm(moved)
    assert a*d-b*c == 24 and m % 216 == phase
    assert ((a+d)//2)**2 + ((b-c)//2)**2 == m+24
    assert Z+H*Fraction(1, 3) <= m <= Z+H*Fraction(2, 3)
    # R'(Y)=1/sqrt(Y(Y+24)) > 1/(3X) throughout the window.
    assert (X+H)*(X+H+24) < 9*X*X and Fraction(H, 9*X) > Fraction(H, 100*X)
    states = tuple(incidence(moved, p) for p in TRACKED)
    assert states == (1, 2, *expected) and m*(m+24) % R**2 == 0
    for q, state in zip(TOP, expected):
        if state == 2:
            assert m*(m+24) % q**2 == 0
        else:
            assert m*(m+24) % q**2 != 0
    u = {q: Fraction(q*((q+1)*state-4), (2*q-1)*(q-1))
         for q, state in zip(TOP, expected)}
    degree_one = 1-sum(linear[q]*u[q] for q in TOP)
    degree_two = degree_one+sum(coef*u[q]*u[s] for (q, s), coef in quadratic.items())
    assert degree_one < 0
    assert degree_two > Fraction(1, 8) if expected == (1, 1, 1) else degree_two < 0
    print(f"phase {phase}, top {expected}, degrees <=1 and <=2: -, "
          + ("+" if degree_two > 0 else "-"))
print("Both literal endpoint distances verified at the fractional start.")

