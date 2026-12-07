from fractions import Fraction
from math import gcd, isqrt, lcm
from pathlib import Path
from time import perf_counter
import runpy
import sys


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def orbit(base, p):
    residues = set()
    x = 1
    while x not in residues:
        residues.add(x)
        x = base * x % p
    assert x == 1
    return residues


def mobius(n):
    sign = 1
    d = 2
    while d * d <= n:
        if n % d == 0:
            n //= d
            sign = -sign
            if n % d == 0:
                return 0
        d += 1
    return -sign if n > 1 else sign


def phi(n):
    value = n
    for q in prime_divisors(n):
        value -= value // q
    return value


def prime_divisors(n):
    divisors = []
    q = 2
    while q * q <= n:
        if n % q == 0:
            divisors.append(q)
            while n % q == 0:
                n //= q
        q += 1
    if n > 1:
        divisors.append(n)
    return divisors


def sieve_control(a, z):
    ds = [d for d in range(1, z + 1) if gcd(d, a) == 1 and mobius(d)]
    mass = sum(Fraction(1, phi(d)) for d in ds)
    weights = {
        d: d * sum(Fraction(mobius(r // d) * mobius(r), phi(r))
                   for r in ds if r % d == 0) / mass
        for d in ds
    }
    assert weights[1] == 1 and max(map(abs, weights.values())) == 1
    quadratic = sum(weights[d] * weights[e] / lcm(d, e)
                    for d in ds for e in ds)
    assert quadratic == 1 / mass
    for bound in (1, 17, 300):
        majorant = sum(sum(v for d, v in weights.items()
                            if (1 + a * m) % d == 0) ** 2
                       for m in range(1, bound + 1))
        prime_count = sum(1 for m in range(1, bound + 1)
                          if 1 + a * m > z and is_prime(1 + a * m))
        assert prime_count <= majorant <= bound / mass + len(ds) ** 2
    return len(ds)


def two_form_control(a, z):
    ds = [d for d in range(1, z + 1) if gcd(d, a) == 1 and mobius(d)]

    def factors(d):
        density, weight = Fraction(1), Fraction(1)
        for q in prime_divisors(d):
            density *= Fraction(2, q)
            weight *= Fraction(2, q - 2)
        return density, weight

    mass = sum(factors(r)[1] for r in ds)
    weights = {}
    for d in ds:
        total = sum(mobius(r // d) * mobius(r) * factors(r)[1] for r in ds if r % d == 0)
        weights[d] = total / (mass * factors(d)[0])
    assert weights[1] == 1 and max(map(abs, weights.values())) == 1
    quadratic = sum(weights[d] * weights[e] * factors(lcm(d, e))[0] for d in ds for e in ds)
    assert quadratic == 1 / mass
    for cutoff in (7, 53, 200):
        upper = sum(sum(w for d, w in weights.items() if n * (1 + a * n) % d == 0) ** 2
                    for n in range(1, cutoff + 1))
        count = sum(1 for n in range(1, cutoff + 1)
                    if n > z and is_prime(n) and is_prime(1 + a * n))
        error = sum(2 ** len(prime_divisors(d)) for d in ds) ** 2
        assert count <= upper <= cutoff / mass + error
    return len(ds)


def prime_list(limit):
    return [q for q in range(3, limit + 1, 2) if is_prime(q)]


def shell_budget(j, s, scale):
    return scale * (j + 1) ** s * (1 + j.bit_length()) ** 2


def factor_shape(p):
    value = (p - 1) // 2
    exponents = []
    for q in (3, 5):
        count = 0
        while value % q == 0:
            value //= q
            count += 1
        exponents.append(count)
    return value, *exponents


def shape_cutoff(cutoff, scale):
    exponent, power = 0, 1
    while 2 * (power * 5) + 1 <= cutoff:
        power *= 5
        exponent += 1
    return max(scale, exponent)


def shape_weights(d):
    width = 1
    while 3 ** (2 * width) < (2 * d) ** 3:
        width += 1
    j = d.bit_length() - 1
    density = 1 if d == 1 else 2 ** j * j * (j + 1)
    return width, density


def relation_radius(j, scale):
    allowance = 2 ** j // (32 * scale * (1 + j.bit_length()) ** 2)
    lo, hi = 0, 1
    while hi ** 3 <= allowance:
        hi *= 2
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if mid ** 3 <= allowance:
            lo = mid
        else:
            hi = mid
    return lo


def has_short_relation(p, radius):
    if any(pow(25, v, p) == 1 for v in range(1, radius + 1)):
        return True
    axis = {pow(25, v, p) for v in range(-radius, radius + 1)}
    return any(pow(9, u, p) in axis for u in range(1, radius + 1))


def packing_control(p, h3, h5):
    d, a, b = factor_shape(p)
    assert d == 1
    r = a + b
    order = max(h3, h5)
    signs = [1 if pow(q, order, p) == 1 else -1 for q in (2, 3, 5)]
    assert all(pow(s * q, order, p) == 1 for s, q in zip(signs, (2, 3, 5)))
    residues = set()
    count = 0
    for i in range(6 * r // 4 + 1):
        for j in range((6 * r - 4 * i) // 6 + 1):
            for k in range((6 * r - 4 * i - 6 * j) // 9 + 1):
                value = ((signs[0] * 2) ** i * (signs[1] * 3) ** j
                         * (signs[2] * 5) ** k)
                assert abs(value) <= 3 ** r
                residues.add(value % p)
                count += 1
    assert len(residues) == count <= order and r ** 3 <= 6 * count
    return count


def euler_product(primes):
    value = Fraction(1)
    for q in primes:
        value *= Fraction(q, q - 1)
    return value


def height_exponent(ell):
    euler = euler_product(prime_list(ell))
    chi = 0
    while 2 ** chi < euler:
        chi += 1
    return 2 * (ell - 1).bit_length() * (chi + 1)


def classify(p, h3, h5, ell, k_cap, j_start, scale, cutoff=2):
    """Inputs are one prime and its certified periods and top."""
    big, small = max(h3, h5), min(h3, h5)
    joint = lcm(h3, h5)
    index = (p - 1) // (2 * big)
    if 0 < 2 * k_cap < ell:
        degree = height_exponent(ell)
        if index ** degree <= k_cap ** degree * big:
            return "index-sector"
    elif index <= k_cap:
        return "index-sector"
    if small < 2 ** j_start:
        return "finite-small-order"
    s = len(prime_list(ell))
    j, i = big.bit_length() - 1, small.bit_length() - 1
    budget = shell_budget(j, s, scale)
    ell_factor = ell // gcd(ell, big)
    assert index % ell_factor == 0
    v = index // ell_factor
    if v * budget <= big * (1 + (v.bit_length() - 1) // 2):
        return "progression"
    if v > 1:
        largest = max(prime_divisors(v))
        a = v // largest
        u = a.bit_length() - 1
        eta = 2 if a == 1 else 2 ** u * u * (u + 1)
        euler = euler_product(prime_list(ell))
        sieve_price = 1024 * (euler * Fraction(a, phi(a))) ** 2 + 160
        g = 1 + (largest.bit_length() - 1) // 2
        if eta * sieve_price * largest * budget <= big * g ** 2:
            return "two-prime-sieve"
    if big * (p.bit_length() - 1) >= small * shell_budget(i, s, scale):
        return "prime-product"
    smooth_limit = max(ell, isqrt(j + 1))
    rough = (p - 1) // (2 * joint)
    smooth_choices = 1
    for q in prime_list(smooth_limit):
        while rough % q == 0:
            rough //= q
        smooth_choices *= 1 + (budget - 1) // (q.bit_length() - 1)
    if rough * scale * (j + 1) ** 2 * smooth_choices <= 2 ** j:
        return "smooth-part"
    if has_short_relation(p, relation_radius(j, scale)):
        return "short-relation"
    if ell == 3:
        d, a, b = factor_shape(p)
        width, density = shape_weights(d)
        if a + b > shape_cutoff(cutoff, scale) * width * density:
            return "smooth-shape"
    return "residual"


def smooth_prefix(primes, cutoff):
    values = [1] if cutoff >= 1 else []
    for q in primes:
        expanded = []
        for n in values:
            while n <= cutoff:
                expanded.append(n)
                n *= q
        values = expanded
    return sum((Fraction(1, n) for n in values), Fraction(0))


def bounded_index(ell, k_cap, cutoff):
    primes = prime_list(ell)
    euler = euler_product(primes)
    bound = Fraction(0)
    for m in range(1, k_cap + 1, 2):
        factor = ell // gcd(ell, m)
        limit = (cutoff - 1) // (2 * m * factor)
        bound += (euler - smooth_prefix(primes, limit)) / factor
    return euler, bound


def index_price(ell, k_cap, cutoff):
    expanded = 0 < 2 * k_cap < ell
    k = 2 * k_cap if expanded else k_cap
    euler, price = bounded_index(ell, k, cutoff)
    if k < ell:
        t = (ell - 1).bit_length()
        factor = 1 + (2 * t * t).bit_length()
        price = min(price, Fraction(k * (52 * factor + 8), ell))
    if expanded:
        price += Fraction(20 * k_cap, ell)
    return euler, price


def signed_translation(p, h3, h5, numerators):
    shifts = numerators
    denominator = 7
    d, a, b = factor_shape(p)
    width, _ = shape_weights(d)
    r = a + b
    order = max(h3, h5)
    generators = [q if pow(q, order, p) == 1 else -q for q in (2 * d, 3, 5)]
    assert all(pow(q, order, p) == 1 for q in generators)
    seen = set()
    for i in range(-r - 1, r + 2):
        for j in range(-r - 1, r + 2):
            for k in range(-r - 1, r + 2):
                weighted = [w * (denominator * x - shift)
                            for w, x, shift in zip((4 * width, 6, 9), (i, j, k), shifts)]
                if max(sum(max(0, y) for y in weighted),
                       sum(max(0, -y) for y in weighted)) > denominator * 3 * r:
                    continue
                value = (pow(generators[0], i, p) * pow(generators[1], j, p)
                         * pow(generators[2], k, p)) % p
                assert value not in seen
                seen.add(value)
    assert len(seen) <= order and 5 * r ** 3 <= 12 * width * order
    return len(seen)


def power_shape_prefix():
    hits = []
    lower = Fraction(0)
    for r in range(15, 31):
        h = 3 ** r
        p = 2 * h + 1
        witnesses = []
        for base in (9, 25):
            u = pow(base, h // 3, p)
            if pow(u, 3, p) == 1 and gcd(u - 1, p) == 1:
                witnesses.append(base)
        if not witnesses:
            assert pow(2, p - 1, p) != 1
            continue
        exponents = []
        for base in (9, 25):
            e = r
            while e and pow(base, 3 ** (e - 1), p) == 1:
                e -= 1
            exponents.append(e)
        hits.append((r, witnesses, exponents))
        lower += Fraction(1, h)
    assert hits == [(16, [9, 25], [16, 16]), (17, [25], [15, 17]),
                    (30, [9, 25], [30, 30])]
    assert lower == Fraction(6377293, 205891132094649)
    starts = [u for u in range(31, 43) if u % 4 != 3 and u % 6 != 1]
    periodic_tail = sum(Fraction(1, 3 ** u) for u in starts) / (1 - Fraction(1, 3 ** 12))
    upper_unit = lower + periodic_tail
    assert periodic_tail == Fraction(21529, 27354695810095066140)
    assert upper_unit == Fraction(282429056503, 9118231936698355380)
    print("prefix", hits)
    print("unit-index interval", lower, upper_unit)


def growing_index_prefix():
    tested = 0
    hits = []
    failed = {(False, False): 0, (True, False): 0, (False, True): 0}
    largest = 0
    for k in range(1, 31):
        order = 3 ** k
        m = 1
        while m ** 8 <= order:
            p = 1 + 2 * m * order
            m += 2
            if p <= 10 ** 7:
                continue
            largest = max(largest, p)
            tested += 1
            tests = tuple(pow(t, order, p) == 1 for t in (9, 25))
            if tests != (True, True):
                failed[tests] += 1
                continue
            preceding = [pow(t, order // 3, p) for t in (9, 25)]
            if preceding == [1, 1]:
                continue
            assert (order + 1) ** 2 > p
            assert any(gcd(value - 1, p) == 1 for value in preceding)
            hits.append((k, (p - 1) // (2 * order)))
    assert tested == 217 and largest == 25118718115547179
    assert failed == {(False, False): 211, (True, False): 2, (False, True): 1}
    assert hits == [(16, 1), (17, 1), (30, 1)]
    assert 3 ** 31 < 71 ** 8 and 3 * 6 ** 8 < 7 ** 8
    tail = (Fraction(3, 2) + 71 / (1 - Fraction(7, 18))) / (2 * 3 ** 31)
    lower = sum(Fraction(1, 3 ** k) for k, m in hits)
    assert tail == Fraction(863, 9059209812164556) < Fraction(1, 10 ** 13)
    print("growing index", tested, largest.bit_length(), "bits", hits, lower, lower + tail)
    return lower + tail


def pure_or_growing(growing_upper):
    candidates = [r for r in range(31, 289) if r % 4 != 3 and r % 6 != 1]
    assert len(candidates) == 172
    for r in candidates:
        p = 2 * 3 ** r + 1
        k = (8 * r + 8) // 9 - 1
        assert 9 * k < 8 * r <= 9 * (k + 1)
        for t in (9, 25):
            residue = t
            for _ in range(k):
                residue = residue ** 3 % p
            assert residue == pow(t, 3 ** k, p) and residue != 1
    starts = [r for r in range(289, 301) if r % 4 != 3 and r % 6 != 1]
    upper = growing_upper + sum(Fraction(1, 10 * (r - 6) ** 2) for r in starts)
    assert upper < Fraction(1, 100000)
    assert (10 ** 7 - 1) ** 3 > 30 ** 3 * 2 ** 55
    assert Fraction(36, 275) + Fraction(1, 100000) < Fraction(131, 1000)
    assert max((2 * 3 ** r + 1).bit_length() for r in candidates) == 458
    print("pure or growing", len(candidates), starts, upper)


def check_character_bound(p):
    first, second = orbit(9, p), orbit(25, p)
    a, b = len(first), len(second)
    d, e = (p - 1) // a, (p - 1) // b
    units = d + e + gcd(d, e) - 3
    radicals = d * e - 1 - units
    plain = p - 2 + units
    for c1, c2 in ((0, 0), (0, 1), (1, 0), (1, 1)):
        counts = [0] * p
        for x in first:
            for y in second:
                counts[(3 ** c1 * x + 5 ** c2 * y) % p] += 1
        opposite = pow(3 ** c1 * 5 ** c2, (p - 1) // 2, p) == p - 1
        assert counts[0] == (gcd(a, b) if opposite else 0)
        excess = max(0, max(counts[1:]) * d * e - plain)
        assert excess ** 2 <= radicals ** 2 * p
        if p == 59:
            assert counts[0] == 0 and counts.count(14) == counts.count(15) == 29
    return a, b


def check_relations(p):
    for radius in (0, 1, 2, 5):
        direct = any((u != 0 or v != 0) and pow(9, u, p) * pow(25, v, p) % p == 1
                     for u in range(-radius, radius + 1)
                     for v in range(-radius, radius + 1))
        assert has_short_relation(p, radius) == direct
    for j in (1, 3, 8, 16, 25, 47):
        for scale in (1, 15):
            u = relation_radius(j, scale)
            coefficient = 32 * scale * (1 + j.bit_length()) ** 2
            assert coefficient * u ** 3 <= 2 ** j < coefficient * (u + 1) ** 3


def primitive_pair(a, b):
    def common(x, y):
        return gcd(9 ** x - 1, 25 ** y - 1)

    value = common(a, b)
    parents = 1
    for q in prime_divisors(a):
        parents *= common(a // q, b)
    for q in prime_divisors(b):
        parents *= common(a, b // q)
    while (old := gcd(value, parents)) > 1:
        value //= old
    return value


def test_split(named):
    cases = [(0, 1, 1), (0, 1, 256), (1, 1, 1), (5, 1, 1), (0, 5, 4)]
    checks = 0
    for k_cap, j_start, scale in cases:
        for cutoff in (2, 10 ** 7):
            for ell in (3, 5):
                euler, index_bound = index_price(ell, k_cap, cutoff)
                error = ((16 * euler + 12) / j_start.bit_length()
                         + Fraction(1, j_start)) / scale
                if ell == 3:
                    error += Fraction(3, shape_cutoff(cutoff, scale))
                accounted = Fraction(0)
                for p, a, b in named:
                    if p <= cutoff or (5 if p == 271 else 3) != ell:
                        continue
                    branch = classify(p, a, b, ell, k_cap, j_start, scale, cutoff)
                    if branch not in ("finite-small-order", "residual"):
                        accounted += Fraction(1, max(a, b))
                assert 0 <= accounted <= index_bound + error
                checks += 1
    assert classify(86_093_443, 3 ** 16, 3 ** 16, 3, 0, 1, 1) == "progression"
    assert classify(271, 15, 27, 5, 5, 1, 1) == "index-sector"
    assert bounded_index(3, 1, 10 ** 7)[1] == Fraction(1, 2 * 3 ** 14)
    print("finite-split", checks, "exact inequalities")


def run(reference_path=None):
    p = 86_093_443
    order = 3 ** 16
    assert isqrt(p) == 9278 and is_prime(p)
    assert p == 2 * order + 1 and p % 4 == 3
    for b in (9, 25):
        assert pow(b, order, p) == 1
        assert pow(b, order // 3, p) == 56_412_582
    print("outside", p, order, order, Fraction(1, order))

    controls = [(7, 3, 3), (19, 9, 9), (163, 81, 27), (487, 243, 27),
                (1459, 729, 243), (39367, 19683, 243)]
    for q, a, b in controls:
        assert q % 4 == 3 and is_prime(q)
        orbit3, orbit5 = orbit(9, q), orbit(25, q)
        zero = len({-3 * x % q for x in orbit3} & orbit5)
        assert (len(orbit3), len(orbit5), zero) == (a, b, min(a, b))
        print("zero", q, a, b, zero)

    assert is_prime(271) and 271 % 4 == 3
    a, b = len(orbit(9, 271)), len(orbit(25, 271))
    assert (a, b, lcm(a, b), 270 // (2 * max(a, b))) == (15, 27, 135, 5)
    print("top-not-dividing-H", 271, a, b, 5)

    last = gcd(9 - 1, 25 - 1)
    for k, expected in enumerate((7, 19, 109, 163), 1):
        h = 3 ** k
        now = gcd(9 ** h - 1, 25 ** h - 1)
        assert now % last == 0 and now // last == expected
        assert gcd(now // last, last) == 1 and is_prime(expected)
        print("primitive", k, expected, expected % 4)
        last = now

    ordered_cases = {(1, 1): 8, (3, 3): 7, (9, 9): 19, (3, 9): 1,
                     (9, 3): 1, (15, 27): 271, (27, 15): 1,
                     (81, 27): 163, (27, 27): 109}
    assert all(primitive_pair(a, b) == value for (a, b), value in ordered_cases.items())
    print("primitive ordered pairs", len(ordered_cases))

    for a, z in ((6, 35), (10, 35), (30, 49)):
        print("sieve", a, z, sieve_control(a, z))
        print("two-form sieve", a, z, two_form_control(a, z))

    named = controls + [(271, 15, 27), (p, order, order)]
    test_split(named)
    power_shape_prefix()
    pure_or_growing(growing_index_prefix())
    for small_prime in (7, 19, 59, 163, 271):
        assert is_prime(small_prime)
        check_relations(small_prime)
        print("character bounds", small_prime, check_character_bound(small_prime))
    for q, a, b in ((163, 81, 27), (p, order, order)):
        for shift in ((0, 0, 0), (1, 2, 3)):
            print("translated packing", q, shift, signed_translation(q, a, b, shift))
    packing_counts = [packing_control(q, a, b) for q, a, b in named if q != 271]
    print("signed packing", packing_counts)

    if reference_path:
        ref = runpy.run_path(str(Path(reference_path)))
        for q, a, b in named:
            assert ref["is_inert"](q) and ref["periods"](q) == (a, b)
            assert ref["top_prime"](q) == (5 if q == 271 else 3)
        print("fibrekit matched", len(named))


if __name__ == "__main__":
    start = perf_counter()
    run(sys.argv[1] if len(sys.argv) > 1 else None)
    print("PASS, elapsed_seconds", round(perf_counter() - start, 6))
