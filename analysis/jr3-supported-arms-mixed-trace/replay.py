from math import gcd, isqrt, lcm, prod


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def is_prime(n):
    return n == 2 or (
        n > 2 and n % 2 != 0
        and all(n % d for d in range(3, isqrt(n) + 1, 2))
    )


def times(a, b, modulus=None):
    x, y = a
    u, v = b
    c, d = x * u + 15 * y * v, x * v + y * u
    return (c, d) if modulus is None else (c % modulus, d % modulus)


def pell(n, modulus=None):
    value, base = (1, 0), (4, 1)
    while n:
        if n & 1:
            value = times(value, base, modulus)
        n //= 2
        if n:
            base = times(base, base, modulus)
    return value


def xtrace(n, modulus):
    return 2 * pell(n, modulus)[0] % modulus


def ztrace(n, modulus):
    t = -12 * pow(7, -1, modulus) % modulus
    a, b = 2, t
    for digit in bin(n)[2:]:
        c, d = (a * a - 2) % modulus, (a * b - t) % modulus
        a, b = (c, d) if digit == "0" else (d, (b * b - 2) % modulus)
    return a


def remove_support(n, primes):
    for q in primes:
        while n % q == 0:
            n //= q
    return n


def certificate(p, m, support, a):
    require(m > 1 and remove_support(m, support) == 1, "supported label")
    require(gcd(a * (2 * a + 1), prod(support)) == 1, "phase units")
    sign = pow(15, (p - 1) // 2, p)
    require(sign in (1, p - 1) and pow(-13, (p - 1) // 2, p) == sign,
            "common Frobenius sign")
    n = p - (1 if sign == 1 else -1)
    require(n % m == 0, "ambient torus supports label")
    c = gcd(m, prod(support))
    e = remove_support(n, support) * (m // c)
    ell = (2 * a + 1) * e
    conductor = (xtrace(2 * e * c, p) == 2
                 and all(xtrace(2 * e * (c // r), p) != 2 for r in support if c % r == 0))
    offsets = tuple((ztrace(i, p) - xtrace(j, p)) % p
                    for i, j in ((m, m), (e, ell), (m + e, m + ell)))
    return conductor, offsets, e, ell


def difference(a, b, modulus):
    return tuple((x - y) % modulus for x, y in zip(a, b))


def inverse(a, modulus):
    x, y = a
    reciprocal_norm = pow((x * x - 15 * y * y) % modulus, -1, modulus)
    return x * reciprocal_norm % modulus, -y * reciprocal_norm % modulus


def beta_phase_lift(p, depth, e, ell):
    s = pell(ell, p)
    k = 1
    while k < depth:
        k = min(2 * k, depth)
        modulus = p ** k
        z = ztrace(e, modulus)
        error = difference(times(s, s, modulus), times(s, (z, 0), modulus), modulus)
        error = ((error[0] + 1) % modulus, error[1])
        derivative = ((2 * s[0] - z) % modulus, 2 * s[1] % modulus)
        s = difference(s, times(error, inverse(derivative, modulus), modulus), modulus)
        require(times(s, s, modulus) == difference(times(s, (z, 0), modulus), (1, 0), modulus),
                "Hensel lift of selected phase root")
    return s


def terminal_depth(p, m, support, a):
    conductor, offsets, e, ell = certificate(p, m, support, a)
    require(conductor and offsets == (0, 0, 0), "selected scalar mark")
    depth = 2
    while True:
        modulus = p ** depth
        s = beta_phase_lift(p, depth, e, ell)
        s_inv = inverse(s, modulus)
        first = difference((ztrace(m + e, modulus), 0),
                           times(s_inv, (ztrace(m, modulus), 0), modulus), modulus)
        correction = times(difference(s, s_inv, modulus), pell(m, modulus), modulus)
        value = difference(first, correction, modulus)
        if value != (0, 0):
            answer = 0
            while all(v % p == 0 for v in value):
                answer += 1
                value = tuple(v // p for v in value)
            return answer
        depth *= 2


def crt(rows):
    a, h = 0, 1
    for b, m in rows:
        d = gcd(h, m)
        require((b - a) % d == 0, "compatible native control")
        q = m // d
        if q > 1:
            a += h * (((b - a) // d) * pow(h // d, -1, q) % q)
        h *= q
    return a


def residual(shift, j, modulus):
    x, y = pell(j, modulus)
    return (70 * (x + 3 * y) ** 2 + 4 - shift) % modulus


def native_order(exponents):
    for d in exponents:
        x, y = pell(d)
        require(x * x - 15 * y * y == 1 and y > 1 and 3 * y < x - 1 < 4 * y,
                "full-order lemma inputs")
    return lcm(*(2 * d for d in exponents))


def wrong_clock_native(extra, p2, p6, h, a, expected_k, expected_j, residues):
    exponents = (27, 5, 529, 29, 709, 19, 31, 15467, extra)
    k = native_order(exponents)
    require(k == expected_k and k == 2 * 1468363815 * 9110063 * extra,
            "actual surviving arm order")
    j = crt(((0, k), (a, h), (0, p6), (42, 141), (0, 283)))
    require(j == expected_j and j % k == 0, "literal index")
    actual = (residual(2, j, p2), residual(6, j, p6 * p6), residual(10, j, 283 ** 2))
    require(actual == residues and actual[0] != 0, "native incompatibility")
    require(all(0 < r < p * p and r % p == 0 for r, p in zip(actual[1:], (p6, 283))),
            "exact depths at shifts 6 and 10")
    print("Native arm", extra, "order", k, "residues", actual)


def check_order(p, h, divisors):
    require(xtrace(2 * h, p) == 2, "scalar return")
    require(all(xtrace(2 * (h // q), p) != 2 for q in divisors), "least scalar order")


def main():
    for p in (36830692343, 24379, 4451, 59, 211, 179, 283, 8723387):
        require(is_prime(p) and p % 4 == 3, "inert prime")
    for p, m, support, a, conductor, offsets in (
        (36830692343, 47, (47, 53), 1593, False, (0, 14426071440, 24675248392)),
        (24379, 53, (47, 53), 1593, True, (0, 7506, 21308)),
        (4451, 89, (47, 89), 4037, True, (0, 1928, 2640)),
        (4451, 89, (47, 89), 2815, True, (0, 1928, 1465)),
        (24379, 53, (47, 53), 1499, True, (0, 0, 0)),
        (24379, 53, (47, 53), 2157, True, (0, 0, 8890)),
    ):
        require(certificate(p, m, support, a)[:2] == (conductor, offsets), "mixed-trace controls")
    require(terminal_depth(24379, 53, (47, 53), 1499) == 1, "one oriented terminal depth")
    require(terminal_depth(59, 29, (29,), 8) == 1, "tied oriented terminal depth")
    require(terminal_depth(8723387, 47 * 15467, (47, 15467), 427507) == 1,
            "terminal depth with two clocks present")
    p = 59
    difference_of_traces = (ztrace(29, p ** 3) - xtrace(29, p ** 3)) % (p ** 3)
    require(difference_of_traces % (p * p) == 0 and difference_of_traces != 0,
            "unmarked trace has depth two")

    check_order(24379, 12190, (2, 5, 23, 53))
    check_order(4451, 2225, (5, 89))
    for p6, h, a in ((24379, 12190, 10350), (4451, 2225, 400)):
        mate = (-1 - a) % h
        require(residual(6, a, p6) == 0 and residual(6, mate, p6) == 0 and mate % 5 != 0,
                "both literal roots and excluded mate")
    wrong_clock_native(89, 211, 24379, 12190, 10350, 2381085861359521410,
                       26629339463765432027044231770, (11, 358493195, 34526))
    wrong_clock_native(53, 179, 4451, 2225, 400, 1417950007326456570,
                       22701288060264596616399275100, (2, 13784747, 34526))
    k = native_order((3,))
    j = crt(((0, k), (56, 106), (8, 29), (42, 141), (0, 211), (0, 59), (0, 283)))
    require(k == 6 and j == 1382768566830 and j % k == 0, "tied native order and index")
    residues = [residual(s, j, p * p) for s, p in ((2, 211), (6, 59), (10, 283))]
    require(residues == [92 * 211, 21 * 59, 122 * 283], "tied native exact triple")
    print("Tied terminal control at actual order", k, "residues", residues)
    print("Mixed-trace orientation, conductor, and terminal checks passed.")


if __name__ == "__main__":
    main()
