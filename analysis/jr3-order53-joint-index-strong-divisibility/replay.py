from math import gcd, isqrt, lcm


def require(condition, description):
    if not condition:
        raise ArithmeticError(description)


def primitive_53():
    # 7^26 times the real cyclotomic polynomial evaluated at W/7.
    a, b = 7 ** 26, 0
    u, v = 2, 0
    x, y = 0, 1
    for j in range(1, 27):
        power = 7 ** (26 - j)
        a, b = a + power * x, b + power * y
        u, v, x, y = x, y, -3084 * y - 49 * u, x - 96 * y - 49 * v
    return a, b


def translated_trace(w, a, modulus):
    x, y = w, (63 * w + 96) % modulus
    for _ in range(a):
        x, y = y, (62 * y - x) % modulus
    return x * pow(7, -1, modulus) % modulus


def trace_power(t, e, modulus):
    x, y = 2, t
    for bit in bin(e)[2:]:
        z, w = (x * x - 2) % modulus, (x * y - t) % modulus
        x, y = (z, w) if bit == "0" else (w, (y * y - 2) % modulus)
    return x


def matrix_power(n, modulus=None):
    def multiply(a, b):
        x, y, z, w = a
        i, j, k, l = b
        out = (x * i + y * k, x * j + y * l, z * i + w * k, z * j + w * l)
        return out if modulus is None else tuple(r % modulus for r in out)

    a, b = (1, 0, 0, 1), (4, 3, 5, 4)
    while n:
        if n & 1:
            a = multiply(a, b)
        n //= 2
        if n:
            b = multiply(b, b)
    return a


def main():
    a, b = primitive_53()
    norm = a * a - 96 * a * b + 3084 * b * b
    require(norm == 2838388543170567442409071750428662270605492371092420475333024925691706314045172432083031781,
            "exact primitive norm")
    require(gcd(b, norm) == gcd(7, norm) == 1, "cyclic quotient and invertible trace denominator")
    w = -a * pow(b, -1, norm) % norm
    require((w * w + 96 * w + 3084) % norm == 0 and (a + b * w) % norm == 0,
            "evaluation at the same quotient root")
    j_trace = translated_trace(w, 1593, norm)
    def index(exponent):
        return gcd(norm, trace_power(j_trace, exponent, norm) - 2)

    bound_bits = (norm + 1).bit_length()
    require(bound_bits == 301, "bound for saturation exponents")
    require(index(460) == index((2 * 5 * 23) ** bound_bits) == 1, "base and saturated exclusions")

    p = 24379
    require(all(p % d for d in range(2, isqrt(p) + 1)) and p % 4 == 3,
            "actual inert prime")
    require(pow(15, (p - 1) // 2, p) == pow(-13, (p - 1) // 2, p) == p - 1,
            "true ambient sign")
    require(p + 1 == 53 * 460 and gcd(460, 47 * 53) == 1 and w % p == 15471,
            "actual reduced exponent and primitive root")
    require(index(p + 1) == p, "false phase from the unstripped exponent")
    order = 12190
    require(order == 2 * 5 * 23 * 53, "translated mark order factors")
    require(trace_power(j_trace, order, p) == 2
            and all(trace_power(j_trace, order // r, p) != 2 for r in (2, 5, 23, 53)),
            "exact translated mark order")

    exponents = (27, 5, 529, 29, 709, 19, 31, 15467, 89)
    for d in exponents:
        x, upper, _, _ = matrix_power(d)
        y = upper // 3
        require(x * x - 15 * y * y == 1 and y > 1 and 3 * y < x - 1 < 4 * y,
                "native exact-order lemma")
    k = lcm(*(2 * d for d in exponents))
    j = 26629339463765432027044231770
    require(k == 2381085861359521410 and j % k == 0, "literal full return")
    for s, modulus, expected in ((2, 211, 11), (6, p * p, 358493195), (10, 283 ** 2, 34526)):
        x, y, _, _ = matrix_power(j, modulus)
        require((70 * (x + y) ** 2 + 4 - s) % modulus == expected, "exact original residual")
    require(358493195 == 14705 * p and 34526 == 122 * 283, "literal depth-one units")
    print("I(460) = I(230^301) = 1; I(24380) = 24379.")
    print("Ambient reduced exponent 460 and native full order", k, "verified.")


if __name__ == "__main__":
    main()
