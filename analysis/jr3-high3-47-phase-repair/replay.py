from itertools import product
from math import gcd, isqrt, lcm


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def is_prime(n):
    return n == 2 or (
        n > 2 and n % 2 != 0
        and all(n % d for d in range(3, isqrt(n) + 1, 2))
    )


def prime_divisors(n):
    d = 2
    while d * d <= n:
        if n % d == 0:
            yield d
            while n % d == 0:
                n //= d
        d += 1
    if n > 1:
        yield n


def valuation(n, p):
    require(n != 0, "finite valuation")
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def pell_power(n, modulus=None):
    def multiply(a, b):
        x, y = a
        u, v = b
        c, d = x * u + 15 * y * v, x * v + y * u
        return (c, d) if modulus is None else (c % modulus, d % modulus)

    acc, base = (1, 0), (4, 1)
    while n:
        if n & 1:
            acc = multiply(acc, base)
        n //= 2
        if n:
            base = multiply(base, base)
    return acc


def residual(s, j, modulus):
    x, y = pell_power(j, modulus)
    return (70 * (x + 3 * y) ** 2 + 4 - s) % modulus


def crt(rows):
    a, h = 0, 1
    for b, m in rows:
        d = gcd(h, m)
        if (b - a) % d:
            return None
        q = m // d
        if q > 1:
            a += h * (((b - a) // d) * pow(h // d, -1, q) % q)
        h *= q
    return a, h


def trace(t, n):
    a, b = 2, t
    for _ in range(n):
        a, b = b, t * b - 49 * a
    return a


def trace_difference(n):
    return trace(56, n) - trace(-12, n)


def branches(s, p, h, a, units):
    require(is_prime(p) and p % 4 == 3, "inert witness prime")
    require(pell_power(2 * h, p) == (1, 0), "scalar return")
    for q in prime_divisors(h):
        require(pell_power(2 * (h // q), p) != (1, 0), "least scalar order")
    require(pell_power(2 * h * p, p * p) == (1, 0), "square holding period")
    b = (-1 - a) % h
    require(a != b, "distinct scalar phases")
    for phase, unit in zip((a, b), units):
        j, _ = crt(((phase, h), (0, p)))
        require(0 < unit < p and residual(s, j, p * p) == p * unit,
                "literal depth-one residual")
    return ((p, h, a), (p, h, b))


def antichain(values):
    minimal = []
    for n in sorted(set(values)):
        if all(n % m for m in minimal):
            minimal.append(n)
    return minimal


def intersection(a, b):
    return antichain(lcm(x, y) for x, y in product(a, b))


def failure_basis(*menu):
    basis = [1]
    for group in product(*menu):
        phases = crt((a, h) for _, h, a in group)
        if phases is None:
            continue
        for p, _, _ in group:
            require(all(h % p for _, h, _ in group), "independent zero digits")
        j, h = phases
        blockers = [q ** (valuation(j, q) + 1) for q in prime_divisors(h)
                    if j % q ** valuation(h, q)]
        basis = intersection(basis, blockers)
    return basis


BASE = (27, 5, 529, 29, 709)


def native_order(extra):
    for d in BASE + extra:
        x, y = pell_power(d)
        require(y > 1 and x * x - 15 * y * y == 1 and 3 * y < x - 1 < 4 * y,
                "least-order lemma inputs")
    return lcm(*(2 * d for d in BASE + extra))


def native_return(extra, group, expected_order, expected_index, residues):
    k = native_order(extra)
    require(k == expected_order, "literal full matrix order")
    rows = [(0, k)] + [(a, h) for _, h, a in group] + [(0, p) for p, _, _ in group]
    j, _ = crt(rows)
    require(j == expected_index and j > 0 and j % k == 0, "literal returning index")
    actual = [residual(s, j, p * p) for s, (p, _, _) in zip((2, 6, 10), group)]
    require(actual == residues, "literal original residuals")
    require(all(0 < r < p * p and r % p == 0 for r, (p, _, _) in zip(actual, group)),
            "exact original depth one")
    print("Native full order", k, "with original residues", actual)


def main():
    s211 = branches(2, 211, 106, 56, (92, 178))
    s179 = branches(2, 179, 89, 32, (37, 32))
    t283 = branches(10, 283, 141, 42, (122, 117))
    aligned = branches(6, 8723387, 2180847, 1881405, (8276120, 6516159))
    mark19 = branches(6, 623239367, 311619684, 32802072, (397590481, 378783074))
    mark31 = branches(6, 58963, 29481, 2853, (49542, 22376))
    mark89 = branches(6, 4451, 2225, 400, (3097, 3781))
    excluded = branches(6, 36830692343, 18415346172, 9403581024,
                        (23408662017, 22931626471))

    for pair, marked_order in ((aligned, 47 * 15467), (mark19, 19), (mark31, 31),
                               (mark89, 89), (excluded, 47)):
        _, h, a = pair[0]
        require(h // gcd(h, a) == marked_order and gcd(h, pair[1][2]) == 1,
                "marked orders and reflected full order")
    _, h, a = aligned[0]
    require(is_prime(15467) and h == 3 * 47 * 15467 and a % 141 == 42,
            "exact 47 alignment and paid scalar 3")
    p, h, _ = excluded[0]
    require(valuation(h, 47) == 2 and [a % 47 for _, _, a in excluded] == [0, 46],
            "extra 47 conductor excludes both orientations")
    primitive, remainder = divmod(trace_difference(47), trace_difference(1))
    require(remainder == 0 and valuation(primitive, p) == 1, "excluded primitive mark")
    require(pow(15, 23, 47) == 46 and pow(-13, 23, 47) == 1,
            "excluded clock prime has opposite Frobenius signs")
    for p in (3, 7, 11):
        require(all((70 * u * u - 2) % p for u in range(p)), "bad prime has no root")

    twos = s211 + s179
    require(failure_basis(twos, aligned, t283) == [47, 4717, 15467],
            "exact coverage of aligned route with either shift-2 prime")
    q = 19 * 31 * 15467
    failures = failure_basis(twos, aligned + mark19 + mark31 + mark89, t283)
    require(failures == [47, 4717, 53 * q, 89 * q], "new routes paired with 283")
    old_basis = [423, 1551, 4717, 1468363815]
    basis = intersection(old_basis, failures)
    require(basis == [423, 1551, 4717, 708975003663228285, 1190542930679760705],
            "minimized replacement basis")
    for ell, divisor in zip((53, 89), basis[-2:]):
        require(native_order((19, 31, 15467, ell)) == 2 * divisor,
                "native realization of surviving panel obstruction")

    native_return((19, 31, 89), (s211[0], aligned[0], t283[0]), 153946199092230,
                  716863347175685303163047689563390, [19412, 72195797618440, 34526])
    native_return((19, 31, 53), (s179[0], aligned[0], t283[0]), 91675826425710,
                  2077849654101735953467893250780260, [6623, 72195797618440, 34526])
    native_return((19, 31, 15467), (s211[0], mark89[0], t283[0]), 26753773723140690,
                  6242862810056509400733376178850, [19412, 13784747, 34526])
    native_return((89,), (s211[0], excluded[0]), 261368759070,
                  106775760469311208666815633609693300, [19412, 862157228909396835831])
    print("Exact augmented finite-panel basis", basis)


if __name__ == "__main__":
    main()
