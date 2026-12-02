from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import ceil, floor, gcd, lcm


def hard(lo, hi, *, left=True, right=True):
    first = ceil(lo) if left else floor(lo) + 1
    last = floor(hi) if right else ceil(hi) - 1
    return range(first, last + 1)


sigma = (1, 1, -1)
m, n = (2, 3, 5), (25, 7, 11)
p = (5, 7, 11)
Q = tuple(a * b for a, b in zip(m, n))
beta, c = (9, 6, -2), (3, -5, 2)
alpha = (F(53, 77), F(-2, 11), F(4, 9))
T = 24
I = (hard(F(-7, 3), 11, right=False),
     hard(-3, F(28, 3), left=False),
     hard(F(-9, 2), 7))
J = hard(-5, 11, left=False)
B = len(J)
D = lcm(*Q, *(a.denominator for a in alpha))
linear = tuple(int(a * D) for a in alpha)
assert all(gcd(ci, Qi) == 1 for ci, Qi in zip(c, Q))


def dot(x):
    return sum(s * z for s, z in zip(sigma, x))


def inv_num(i, x, modulus, multiplier=1):
    u = beta[i] - x
    if gcd(u, modulus) != 1:
        return None
    return (c[i] * multiplier * pow(u, -1, modulus)) % modulus


def periodic(i, x):
    return inv_num(i, x, m[i], pow(n[i], -1, m[i]))


def residual(i, x):
    return inv_num(i, x, n[i], pow(m[i], -1, n[i]))


def numerator(i, x, shift=0):
    a = periodic(i, x + shift)
    b = residual(i, x)
    if a is None or b is None:
        return None
    return a * (D // m[i]) + b * (D // n[i]) + linear[i] * x


def raw(i, x):
    a = inv_num(i, x, Q[i])
    if a is not None:
        return a * (D // Q[i]) + linear[i] * x


def spectrum(points, fn):
    out = Counter()
    for x in points:
        args = [fn(i, z) for i, z in enumerate(x)]
        if None not in args:
            out[sum(args) % D] += 1
    return out


box = set(product(*I))
omega = {x for x in box if dot(x) in J}
original = spectrum(omega, raw)
assert original and len(original) > 1
assert original == spectrum(omega, numerator)
left_atoms = {x for x in box if dot(x) == -5}
right_atoms = {x for x in box if dot(x) == 11}
assert spectrum(left_atoms, raw) and spectrum(right_atoms, raw)
assert spectrum({x for x in box if dot(x) in hard(-5, 11)}, raw) == (
    original + spectrum(left_atoms, raw)
)
assert spectrum({x for x in box if dot(x) in hard(-5, 11, left=False, right=False)}, raw) == (
    original - spectrum(right_atoms, raw)
)

shifts = tuple(delta for delta in product(*(range(0, T // 2 + 1, mi) for mi in m))
               if 2 * abs(dot(delta)) <= B)
for delta in shifts:
    moved = {tuple(z + t for z, t in zip(x, delta)) for x in omega}

    def moved_phase(i, z):
        return numerator(i, z - delta[i], delta[i])

    assert spectrum(moved, moved_phase) == original

# Coefficients of the sparse polynomial after reduction modulo Phi_(p^k).
# Every comparison below is over the integers, including root-of-unity signs.
def canonical(terms, mod, prime):
    stride = mod // prime
    top = (prime - 1) * stride
    out = [0] * top
    for exp, count in terms.items():
        exp %= mod
        if exp < top:
            out[exp] += count
        else:
            for j in range(prime - 1):
                out[exp - top + j * stride] -= count
    return out


def local_difference(i, u, delta):
    mod = n[i]
    if gcd(u, mod) > 1 or gcd(u - delta, mod) > 1:
        return None
    scale = c[i] * pow(m[i], -1, mod)
    return (scale * (pow(u - delta, -1, mod) - pow(u, -1, mod))) % mod


def invert_complete(i, delta):
    mod = n[i]
    f = {u: local_difference(i, u, delta) for u in range(mod)}
    completed = [
        Counter((value - a * u) % mod for u, value in f.items() if value is not None)
        for a in range(mod)
    ]
    for v, value in f.items():
        reconstructed = Counter()
        for a, terms in enumerate(completed):
            for exp, count in terms.items():
                reconstructed[(exp + a * v) % mod] += count
        target = {} if value is None else {value: mod}
        assert canonical(reconstructed, mod, p[i]) == canonical(target, mod, p[i])
    return f


shift_counts = Counter(tuple(a - b for a, b in zip(u, v)) for u in shifts for v in shifts)
assert sum(shift_counts.values()) == len(shifts)**2
assert shift_counts[(0, 0, 0)] == max(shift_counts.values()) == len(shifts)

# Both signs of each of the seven nonempty active patterns are present.
profiles = {(i, sign): invert_complete(i, sign * m[i]) for i in range(3)
            for sign in (-1, 1)}
active_sizes = set()
paired = 0
for flags in product((0, 1), repeat=3):
    active = [i for i, flag in enumerate(flags) if flag]
    active_sizes.add(len(active))
    for sign in (-1, 1):
        delta = tuple(sign * mi * flag for mi, flag in zip(m, flags))
        assert shift_counts[delta] > 0
        rows = [sorted(set(I[i]) & {x - delta[i] for x in I[i]}) for i in range(3)]
        selectors = set(J) & {j - dot(delta) for j in J}
        direct = {x for x in omega if tuple(z + t for z, t in zip(x, delta)) in omega}
        by_intersections = {x for x in product(*rows) if dot(x) in selectors}
        assert direct == by_intersections
        if len(active) == 1:
            i = active[0]
            fibers = {}
            for x in by_intersections:
                key = tuple(z for j, z in enumerate(x) if j != i)
                fibers.setdefault(key, []).append(x[i])
            for values in fibers.values():
                exact = set(range(min(values), max(values) + 1))
                assert set(values) == exact and len(exact) <= B
        if len(active) >= 2:
            # Constant coefficient of e(theta*(dot(x)-j)) on a grid with no wrap.
            mesh = 1 + max(abs(dot(x) - j) for x in product(*rows) for j in selectors)
            via_projection = {x for x in product(*rows)
                              if sum((dot(x) - j) % mesh == 0 for j in selectors) == 1}
            assert via_projection == direct
        for x in direct:
            before = [residual(i, z) for i, z in enumerate(x)]
            after = [residual(i, z + delta[i]) for i, z in enumerate(x)]
            expected = [profiles[i, sign][(beta[i] - z) % n[i]] if flags[i]
                        else (0 if before[i] is not None else None)
                        for i, z in enumerate(x)]
            assert (None in before or None in after) == (None in expected)
            if None not in expected:
                linear_difference = sum(a * t for a, t in zip(linear, delta))
                assert (
                    sum((v - u) * (D // ni) for u, v, ni in zip(before, after, n))
                    + linear_difference
                ) % D == (
                    sum(value * (D // ni) for value, ni in zip(expected, n))
                    + linear_difference
                ) % D
                paired += 1

H0, L0 = 40, 4
displacement = (29, 13, 17)
periods = tuple(d * q for d, q in zip(displacement, (49, 361, 169)))
axes = [tuple(z for z in range(-H0, H0 + 1) if z and (z - h) % r == 0)
        for h, r in zip(displacement, periods)]
isolated = [z for z in product(*axes) if abs(5*z[0] + 11*z[1] - 17*z[2]) <= 5*L0]
density = F(H0**2 * L0, periods[0] * periods[1] * periods[2])
assert isolated == [displacement] and 0 < density < 1

t, m_exp, b = F(4, 5), F(3, 8), F(57, 80)
h0, l0, u = t - m_exp, b - m_exp, t / 4
assert 3*u - (5*h0 + l0)/4 == -F(1, 64)
assert 3*u - h0 - l0/2 == F(1, 160)
assert F(3, 2)*(m_exp + t) - (F(7, 4)*t + b/2) == F(1, 160)
assert 12*u - 5*h0 + m_exp == F(13, 20)
assert 3*(m_exp + t) - F(7, 2)*t == F(29, 40)
print("actual toy points, nonzero terms, shifts, paired open-gate points:",
      len(omega), sum(original.values()), len(shifts), paired)
print("both endpoint atom masses:", sum(spectrum(left_atoms, raw).values()),
      sum(spectrum(right_atoms, raw).values()))
print("all active dimensions:", sorted(active_sizes),
      "isolated lattice point:", isolated[0], "density:", density)
print("ternary edge exponent: -1/64; norm saving: 1/160")

# Toy second-leg squareful variant, with the same m, c and unit displacement.
prime, power = 7, 7**3
d = -m[1]
local_c = c[1] * pow(m[1], -1, power)
precision = prime**2
roots = [v for v in range(precision) if v % prime != 1 and v**3 % precision == 1]
assert roots == [18, 30]
for root in roots:
    center = d * pow(root - 1, -1, precision) % precision
    twist = local_c * (root - 1)**3 * pow(d*d, -1, precision) % precision
    assert gcd(center * (center + d), prime) == 1

    def derivative(x, b):
        return local_c * (pow(x, -2, precision) - pow(x+d, -2, precision)) + b

    def phase(x, b):
        return local_c * (pow(x+d, -1, power) - pow(x, -1, power)) + b*x

    disc = list(range(center % prime, power, prime))
    assert sum(derivative(y, twist) % precision == 0 for y in disc[:prime]) == prime
    assert sum(derivative(y, twist + prime) % precision == 0 for y in disc[:prime]) == 0
    good = Counter(phase(y, twist) % power for y in disc)
    bad = Counter(phase(y, twist + prime) % power for y in disc)
    assert good == {phase(center, twist) % power: prime**2}
    assert not any(canonical(bad, power, prime))
print("two 7^3 discs: exceptional mass 49, perturbed mass zero")
