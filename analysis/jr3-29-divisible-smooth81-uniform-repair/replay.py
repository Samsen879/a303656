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


def main():
    p, h, a = 30006084203, 7501521051, 1759616049
    require(is_prime(30870457) and h == 243 * 30870457 and a == 57 * 30870457,
            "exact scalar and marked 3-conductors")
    s6 = branches(6, p, h, a, (8539524829, 24398659013))
    require(h // gcd(h, a) == 81 and gcd(h, s6[1][2]) == 1, "reciprocal orders")
    require(a % 27 == 21 and valuation(a, 3) == 1, "forced 3-adic phase")
    primitive, remainder = divmod(trace_difference(81), trace_difference(27))
    require(remainder == 0 and valuation(primitive, p) == 1, "primitive factor")

    s211 = branches(2, 211, 106, 56, (92, 178))
    s179 = branches(2, 179, 89, 32, (37, 32))
    t107 = branches(10, 107, 27, 1, (13, 101))
    t1187 = branches(10, 1187, 297, 21, (236, 597))
    t283 = branches(10, 283, 141, 42, (122, 117))
    require(failure_basis(s211, s6, t1187) == [9, 33, 53, 339575027], "fixed triple coverage")
    new_route = failure_basis(s211 + s179, s6, t107 + t1187 + t283)
    require(new_route == [9, 1551, 4717, 15960026269], "new route coverage")
    old_basis = (423, 1551, 4717, 1468363815, 406410473685, 5355960942740295)
    new_basis = intersection(old_basis, new_route)
    require(new_basis == [423, 1551, 4717, 1468363815], "minimized replacement basis")

    exponents = (3, 5, 19, 29, 31, 47, 89, 529, 709, 698471)
    for d in exponents:
        x, y = pell_power(d)
        require(y > 1 and x * x - 15 * y * y == 1 and 3 * y < x - 1 < 4 * y,
                "native exact order lemma inputs")
    k = lcm(*(2 * d for d in exponents))
    require(k == 561529657158778008390 and all(k % d for d in (9, 11, 53)),
            "literal full return order on the prescribed slice")
    j, _ = crt(((0, k), (56, 106), (a, h), (21, 297),
                (0, 211), (0, p), (0, 1187)))
    require(j == 3279130681565408613073639942881179923469685167430 and j % k == 0,
            "literal full return index")
    residues = [residual(s, j, q * q) for s, q in ((2, 211), (6, p), (10, 1187))]
    require(residues == [19412, 256237701072583176287, 280132], "exact three residuals")

    print("Fully smooth mark", p, "has scalar period", h, "and marked order 81")
    print("Exact full order", k, "with depth-one residues", residues)
    print("Exact finite-panel basis", new_basis)


if __name__ == "__main__":
    main()
