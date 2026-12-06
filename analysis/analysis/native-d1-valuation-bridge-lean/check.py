"""Independent exact replay for the seven incidence rows in A303656 #2208."""
from functools import cache
from hashlib import sha256
from itertools import product
from math import gcd, isqrt, prod


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def matmul(a, b):
    return [[sum(u * v for u, v in zip(row, col)) for col in zip(*b)] for row in a]


def check_matrix(matrix):
    square = [[2 + 2 * (i == j) for j in range(7)] for i in range(7)]
    require(matmul(matrix, matrix) == square, "M^2")
    scaled_inverse = [[2 * x - 1 for x in row] for row in matrix]
    four_identity = [[4 * (i == j) for j in range(7)] for i in range(7)]
    require(matmul(matrix, scaled_inverse) == four_identity, "right inverse")
    require(matmul(scaled_inverse, matrix) == four_identity, "left inverse")


def divisors(n):
    return sorted({v for d in range(1, isqrt(n) + 1) if n % d == 0
                   for v in (d, n // d)})


def quotient(n, d):
    q, r = divmod(n, d)
    require(r == 0, "exact quotient")
    return q


@cache
def phi3(n):
    return quotient(3**n - 1, prod(phi3(d) for d in divisors(n)[:-1]))


def aur(n, sign):
    return gcd(phi3(n), 3**(n // 6) + 1 + sign * 3**((n // 6 + 1) // 2))


def native_u():
    left_orders = (3, 12, 18, 19, 24, 27, 38, 51, 72, 76, 108, 136, 152, 153,
                   171, 342, 408, 513, 612, 646, 684, 969, 1368, 1836, 2052,
                   2907, 3672, 7752, 8721, 23256)
    right_orders = (272, 304, 816, 2448, 2736, 8208, 139536)
    signed = ((918, 1), (1026, -1), (5814, -1), (17442, 1))
    a = 2 * 3**21088 * 956353 * 18445783 * prod(map(phi3, left_orders))
    a *= prod(aur(n, s) for n, s in signed)
    d = quotient(23676985187207678801 * prod(map(phi3, right_orders)),
                 1155979998277555969873265235621575441)
    B, C = 3**92378, 3**22610
    b, e = quotient(B - C, 2 * a), quotient(B + C, 2 * d)
    U = quotient(a*a + b*b + d*d + e*e, 2)
    require(25 + B*B < 25 + U*U <= 2 * (25 + B*B), "height")
    require(U*U > 3**184756, "all seven remainders positive")
    return U


def valuation_row(U, p, exponents):
    require(p > 1 and all(p % d for d in range(2, isqrt(p) + 1)), "prime")
    q = p*p
    residues = [(pow(U, 2, q) - pow(3, e, q)) % q for e in exponents]
    require(all(residues), "some valuation exceeds one")
    return [int(r % p == 0) for r in residues]


def main():
    vectors = sorted(product(range(2), repeat=3), key=lambda v: v[0]+2*v[1]+4*v[2])[1:]
    matrix = [[sum(a*b for a, b in zip(v, w)) % 2 for w in vectors] for v in vectors]
    check_matrix(matrix)
    bad = [row[:] for row in matrix]
    bad[0] = bad[1][:]
    try:
        check_matrix(bad)
    except ValueError as e:
        require(str(e) == "M^2", "wrong mutation diagnosis")
    else:
        raise ValueError("accepted a duplicate row")
    U = native_u()
    p = (73, 1181, 29, 5501, 53, 956353, 5301533)
    E = (20748, 45220, 13260, 184756, 15708, 20020, 12540)
    require([valuation_row(U, q, E) for q in p] == matrix, "native valuations")
    q = p[0]
    delta = (((pow(3, E[0], q*q) - pow(U, 2, q*q)) % (q*q)) // q
             * pow(2*U, -1, q)) % q
    changed = U + q*delta
    require(changed % q == U % q and delta != 0, "valuation mutation")
    try:
        valuation_row(changed, q, E)
    except ValueError as error:
        require(str(error) == "some valuation exceeds one", "wrong lift diagnosis")
    else:
        raise ValueError("accepted valuation at least two")
    wrong = valuation_row(U, 5302369, E)
    require(wrong != matrix[-1], "accepted 5302369 as the final row")
    print("PASS: M^2, two-sided inverse, seven exact rows, duplicate-row and valuation mutations")
    residues = tuple(U % (q*q) for q in p)
    require(residues == (2408, 186599, 666, 18868431, 52, 93605918933,
                         5729812041871), "Lean fixture residues")
    require(U % 5302369**2 == 21013795739350, "negative fixture residue")
    print("U mod p^2:", residues)
    print("SHA256(hex(U)):", sha256(format(U, 'x').encode()).hexdigest())
    print("wrong final row:", "".join(map(str, wrong)))


if __name__ == "__main__":
    main()
