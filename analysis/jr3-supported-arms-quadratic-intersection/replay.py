from itertools import combinations
from math import gcd, isqrt, lcm, prod


W = (0, 1)
ONE = (1, 0)
TWO = (2, 0)


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def is_prime(p):
    return p > 2 and p % 2 == 1 and all(p % d for d in range(3, isqrt(p) + 1, 2))


def add(x, y, modulus=None):
    result = (x[0] + y[0], x[1] + y[1])
    return result if modulus is None else tuple(t % modulus for t in result)


def sub(x, y, modulus=None):
    return add(x, (-y[0], -y[1]), modulus)


def times(x, y, modulus=None):
    a, b = x
    c, d = y
    result = (a * c - 3084 * b * d, a * d + b * c - 96 * b * d)
    return result if modulus is None else tuple(t % modulus for t in result)


def scale(x, n, modulus=None):
    return times(x, (n, 0), modulus)


def value(x, w, modulus):
    return (x[0] + x[1] * w) % modulus


def trace(x, n, modulus):
    a, b = TWO, x
    for digit in bin(n)[2:]:
        c = sub(times(a, a, modulus), TWO, modulus)
        d = sub(times(a, b, modulus), x, modulus)
        a, b = (c, d) if digit == "0" else (d, sub(times(b, b, modulus), TWO, modulus))
    return a


def phase_trace(a, modulus):
    x, y = W, (96, 63)
    for _ in range(a):
        x, y = y, sub(scale(y, 62, modulus), x, modulus)
    return scale(x, pow(7, -1, modulus), modulus)


def roots(p):
    root = pow(-780, (p + 1) // 4, p)
    require(root != 0 and root * root % p == -780 % p, "two simple trace roots")
    return tuple(sorted(((-48 + root) % p, (-48 - root) % p)))


def strip_support(n, support):
    for r in support:
        while n % r == 0:
            n //= r
    return n


def torsion_intersection(p, m, support, a, exterior=None):
    require(p % 4 == 3 and is_prime(p), "good inert prime")
    sign = pow(15, (p - 1) // 2, p)
    require(sign in (1, p - 1) and pow(-13, (p - 1) // 2, p) == sign,
            "common Frobenius sign")
    n = p - (1 if sign == 1 else -1)
    require(m > 1 and n % m == 0 and strip_support(m, support) == 1,
            "supported label and genuine ambient order")
    require(gcd(a, prod(support)) == 1, "unit phases")
    c = gcd(m, prod(support))
    d = strip_support(n, support) if exterior is None else exterior
    e = d * (m // c)
    x = scale(W, pow(7, -1, p), p)
    marked = sub(trace(x, m, p), TWO, p)
    lower = [sub(trace(x, m // r, p), TWO, p) for r in support if m % r == 0]
    phase = sub(trace(phase_trace(a, p), e, p), TWO, p)
    offsets = [(w, value(marked, w, p), value(phase, w, p)) for w in roots(p)]
    passing = [w for w, f, g in offsets if f == g == 0 and all(value(l, w, p) for l in lower)]
    return e, offsets, passing


def prime_cyclotomic(q):
    require(is_prime(q), "prime label")
    k = (q - 1) // 2
    a, b = TWO, W
    result = (7 ** k, 0)
    for j in range(1, k + 1):
        result = add(result, scale(b, 7 ** (k - j)))
        a, b = b, sub(times(W, b), scale(a, 49))
    return result


def determinant(x, y):
    return x[0] * y[1] - x[1] * y[0]


def joint_index(f, e, a):
    wf = times(W, f)
    norm = abs(determinant(f, wf))
    require(norm > 0 and gcd(norm, 7) == 1, "nonzero primitive norm prime to 7")
    g = sub(trace(phase_trace(a, norm), e, norm), TWO, norm)
    columns = (f, wf, g, times(W, g, norm))
    index = gcd(*(determinant(x, y) for x, y in combinations(columns, 2)))
    return index, determinant(g, columns[-1])


def terminal_depth(p, m, w):
    exponent = 1
    while True:
        exponent *= 2
        modulus = p ** exponent
        derivative = (2 * w + 96) % modulus
        error = (w * w + 96 * w + 3084) % modulus
        w = (w - error * pow(derivative, -1, modulus)) % modulus
        require((w * w + 96 * w + 3084) % modulus == 0, "unique rational Hensel root")
        x = scale(W, pow(7, -1, modulus), modulus)
        difference = (value(trace(x, m, modulus), w, modulus) - 2) % modulus
        if difference:
            depth = 0
            while difference % p == 0:
                depth += 1
                difference //= p
            require(depth > 0 and depth % 2 == 0, "twice the selected terminal depth")
            return depth // 2


def matrix_power(n, modulus=None):
    def multiply(a, b):
        x, y, z, w = a
        i, j, k, l = b
        result = (x * i + y * k, x * j + y * l, z * i + w * k, z * j + w * l)
        return result if modulus is None else tuple(r % modulus for r in result)

    a, b = (1, 0, 0, 1), (4, 3, 5, 4)
    while n:
        if n & 1:
            a = multiply(a, b)
        n //= 2
        if n:
            b = multiply(b, b)
    return a


def scalar_order(p, h, prime_divisors):
    identity = (1, 0, 0, 1)
    require(matrix_power(2 * h, p) == identity
            and all(matrix_power(2 * (h // r), p) != identity for r in prime_divisors),
            "exact scalar order")


def native(exponents, k, j, residues):
    for d in exponents:
        x, off_diagonal, _, _ = matrix_power(d)
        y = off_diagonal // 3
        require(x * x - 15 * y * y == 1 and y > 1 and 3 * y < x - 1 < 4 * y,
                "native least order lemma")
    require(lcm(*(2 * d for d in exponents)) == k and j > 0 and j % k == 0,
            "actual order and literal return index")
    for shift, modulus, expected in residues:
        x, y, _, _ = matrix_power(j, modulus)
        require((70 * (x + y) ** 2 + 4 - shift) % modulus == expected,
                "exact original residual")


def main():
    f = prime_cyclotomic(53)
    require(f == (-2879153905427365557142242496453655135704313989,
                  -60320983019223104884560974770537815708768581), "exact primitive element")
    p = 24379
    for a, index, passing in ((1593, 1, []), (1499, p, [15471]), (2157, 1, [])):
        e, offsets, actual = torsion_intersection(p, 53, (47, 53), a)
        require(e == 460 and actual == passing and joint_index(f, e, a)[0] == index,
                "exact full integer joint index")
        if a == 2157:
            require(offsets == [(8812, 16467, 0), (15471, 0, 623)], "different roots")
            require(determinant(f, times(W, f)) % p == joint_index(f, e, a)[1] % p == 0,
                    "both separate norms vanish")
        print("Label 53, E=460, A", a, "joint index", index, "common roots", actual)
    for a in (4037, 2815):
        e, offsets, passing = torsion_intersection(4451, 89, (47, 89), a)
        require(e == 50 and offsets[0] == (1017, 0, 2523) and not passing, "179 phase fails")
    scalar_order(36830692343, 18415346172, (2, 3, 47, 199, 3491))
    e, offsets, passing = torsion_intersection(36830692343, 47, (47, 53), 1593)
    require(e == 16673016 and offsets[1] == (20070451269, 0, 15351694849) and not passing,
            "excess 47-conductor fails")

    scalar_order(8723387, 2180847, (3, 47, 15467))
    e, _, passing = torsion_intersection(8723387, 47 * 15467, (47, 15467), 427507)
    require(e == 12 and passing == [6420172], "true exterior exponent")
    e, offsets, passing = torsion_intersection(8723387, 47 * 15467, (47, 15467), 427507, 1)
    require(e == 1 and offsets[1] == (6420172, 0, 8723384) and not passing,
            "exterior exponent cannot be dropped")
    e, _, passing = torsion_intersection(59, 29, (29,), 8)
    require(e == 2 and passing == [50], "tied control selects one root")
    for p, m, w in ((24379, 53, 15471), (8723387, 47 * 15467, 6420172), (59, 29, 50)):
        require(terminal_depth(p, m, w) == 1, "exact selected odd depth")

    base = (27, 5, 529, 29, 709, 19, 31, 15467)
    native(base + (89,), 2381085861359521410, 26629339463765432027044231770,
           ((2, 211, 11), (6, 24379 ** 2, 358493195), (10, 283 ** 2, 34526)))
    native(base + (53,), 1417950007326456570, 22701288060264596616399275100,
           ((2, 179, 2), (6, 4451 ** 2, 13784747), (10, 283 ** 2, 34526)))
    native((27, 5, 529, 29, 709, 19, 31, 89), 153946199092230,
           716863347175685303163047689563390,
           ((2, 211 ** 2, 19412), (6, 8723387 ** 2, 72195797618440), (10, 283 ** 2, 34526)))
    native((3,), 6, 1382768566830, ((2, 211 ** 2, 19412), (6, 59 ** 2, 1239), (10, 283 ** 2, 34526)))
    print("Selected terminal depths and all literal full returns verified.")


if __name__ == "__main__":
    main()
