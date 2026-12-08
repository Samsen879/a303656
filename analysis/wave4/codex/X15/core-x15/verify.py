from math import lcm


def crt(conditions):
    value, modulus = 0, 1
    for residue, period in conditions:
        step = (residue - value) * pow(modulus, -1, period) % period
        value += modulus * step
        modulus *= period
    return value, modulus


def norm_coordinates(value, modulus):
    squares = {x * x % modulus: x for x in range(modulus)}
    for square, x in squares.items():
        other = (value - square) % modulus
        if other in squares:
            return x, squares[other]
    raise AssertionError("local norm missing")


def check_given_target():
    n = 6547982647882282542348457657
    shift = 3 + 5**5
    a, b = 20954598471577, 78159372123740
    assert shift == 3128
    assert n - shift == a * a + b * b
    assert (n - shift) % 8 == 1


def check_reach():
    for n, exponent, odd_class in [(6, 1, 1), (4321, 0, 5), (10**12, 2, 1)]:
        period = 2 ** (exponent + 1)
        modulus = 2 ** (exponent + 3)
        powers = [1]
        while 3 * powers[-1] <= n // 2:
            powers.append(3 * powers[-1])
        anchor = next(a for a in reversed(powers) if (n - a - 2**exponent * odd_class) % 4 == 1)
        assert n < 18 * anchor
        assert sum(
            (n - anchor - pow(5, d, modulus)) % modulus == 2**exponent * odd_class
            for d in range(period)
        ) == 1


def check_constructed_target():
    p, q = 7, 11
    stride = lcm(p * (p - 1), q * (q - 1))
    conditions = [(2, 8), (0, 3), (2 + p, p * p), (2 + q, q * q)]
    x_data, y_data = [], []
    for target, modulus in conditions:
        if modulus != 8:
            x_local, y_local = norm_coordinates(target - 10, modulus)
        else:
            x_local, y_local = 0, 0
        x_data.append((x_local, modulus))
        y_data.append((y_local, modulus))
    x_base, modulus = crt(x_data)
    y, _ = crt(y_data)
    x = x_base + modulus * 3**80_000
    n = x * x + y * y + 10
    for target, period in conditions:
        assert n % period == target
    step_three = 3**stride
    for e, odd_class in [(3, 1), (3, 5), (4, 1), (4, 5)]:
        modulus = 2 ** (e + 3)
        anchor = step_three
        while 2 * anchor * step_three <= n:
            anchor *= step_three
        assert 2 * anchor <= n < 2 * anchor * step_three
        residues = [
            j for j in range(2**e)
            if (n - anchor - pow(5, stride * j, modulus)) % modulus == 2**e * odd_class
        ]
        assert len(residues) == 1
        for j in (residues[0], residues[0] + 2**e):
            power = 5 ** (stride * j)
            shift = anchor + power
            assert 4 * power <= n
            assert n < 2 * step_three * shift and 4 * shift <= 3 * n
            residual = n - shift
            assert residual % modulus == 2**e * odd_class
            w = residual // 2**e
            assert w % 3 != 0
            assert w % (p * p) != 0 and w % p == 0
            assert w % (q * q) != 0 and w % q == 0


if __name__ == "__main__":
    check_given_target()
    check_reach()
    check_constructed_target()
    print("PASS: direct norm, dyadic residue reach, and eight macroscopic false survivors")
