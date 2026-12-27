"""W4-R03-S2 D-ARITH. Run with python3 -IS W4-R03-S2_verify.py.
Optional argument: the path of the frozen fibrekit.py, for three named inputs only.
All numerical certificates use Python integers or Fraction. Run without -O.
"""
from fractions import Fraction
from math import factorial, gcd
from pathlib import Path
import hashlib
import runpy
import sys
import time


def check_native():
    """Certify just the three named integers by prime-divisor order witnesses."""
    controls = (
        (86_093_443, 16, 16, 16),
        (258_280_327, 17, 15, 17),
        (411_782_264_189_299, 30, 30, 30),
    )
    window = 10**7
    scale = 3**40
    for p, k, k3, k5 in controls:
        H, h3, h5 = 3**k, 3**k3, 3**k5
        assert p == 2*H+1 and p > window and p % 4 == 3
        assert max(h3, h5) == H
        witnesses = []
        for base, h in ((9, h3), (25, h5)):
            top = pow(base, h, p)
            below = pow(base, h//3, p)
            assert top == 1 and below != 1
            if h == H and gcd(below-1, p) == 1:
                witnesses.append(base)
        # Every prime divisor of p has a witness of order exactly H.
        # It is therefore >= H+1, and a composite p would be >= (H+1)**2.
        assert witnesses and (H+1)**2 > p
        assert pow(9, (h3+1)//2, p) == p-3
        assert (p-1)//(2*H) == 1
        zero_mass = Fraction(min(h3, h5), h3*h5)
        assert zero_mass == Fraction(1, H)

        # Exact frozen (*) branch with ell=3, K=0, J=1, m=I=v=1.
        j = H.bit_length()-1
        small = min(h3, h5)
        i = small.bit_length()-1
        def shell_term(depth):
            return (depth+1)*(1+depth.bit_length())**2
        assert shell_term(j) <= H  # at lambda=1 the first strict test fails
        assert scale*shell_term(j) > H
        assert H*(p.bit_length()-1) < small*scale*shell_term(i)
        # P_j >= 1, so the following stronger inequality certifies W_j<1.
        assert scale*(j+1)**2 > 2**j
        assert 32*scale*(1+j.bit_length())**2 > 2**j  # U_j=0
        assert k <= scale  # d=1, w_d=f(d)=1, n_X >= lambda
        assert small >= 2
        print("native", p, "primality_bases", witnesses, "orders", (h3, h5),
              "zero_shift", (h3+1)//2, "zero_mass", zero_mass,
              "K0_J1_residual", {1: False, scale: True})


def check_prime_cofactor():
    """Use archived cutoffs/lists; do not test any newly parametrized p or q."""
    window = 10**7
    first_end, second_end = 103_859_419, 2_094_938_071
    assert 3**8 < 16_384 <= 3**9 < 32_768 <= 3**10
    assert 4*3**13 + 2*3**9 + 1 <= window
    assert first_end < 4*3**16 and second_end < 4*3**19
    assert all(n <= window for n in (7, 19, 109, 163))  # frozen Q_1,...,Q_4
    # The six exponents come from the frozen top-three prime list below 10**7.
    # Add a=0 separately: q=3 need not be a top-three inert prime.
    q_exponents = (0, 1, 2, 4, 5, 6, 9)
    assert tuple(2*3**a+1 for a in q_exponents) == (3, 7, 19, 163, 487, 1459, 39_367)
    assert 2*3**10 + 1 < window  # largest eligible a is <=10 in these four+one rows
    pairs = [(k, a) for k in range(5, 10) for a in q_exponents
             if 14 <= k+a <= (15 if k <= 8 else 18)]
    assert pairs == [(5, 9), (6, 9), (8, 6), (9, 5), (9, 6), (9, 9)]
    low = sum((Fraction(1, 3**k) for k, a in pairs), Fraction(0))
    assert low == Fraction(38, 6561)

    # These checks apply to entire exponent residue classes, without testing q.
    assert pow(3, 4, 5) == 1 and (2*pow(3, 3, 5)+1) % 5 == 0
    assert pow(3, 6, 7) == 1 and (2*3+1) % 7 == 0
    residues = tuple(t for t in range(12) if t % 4 != 3 and t % 6 != 1)
    assert residues == (0, 2, 4, 5, 6, 8, 9, 10)
    for last in range(12):
        # Allow the exceptional a=1 in addition to the eight periodic classes.
        assert 3*(1+sum(t <= last for t in residues)) <= 2*last+9
    assert Fraction(6, 5)**3 * Fraction(18, 5) * Fraction(11, 10) < 8
    assert Fraction(11, 90) < Fraction(1, 8)
    tail_cubed = Fraction(8, 3)**3 * Fraction(10, 3**20)
    assert tail_cubed == Fraction(5120, 3**23)
    assert low < Fraction(1, 100)
    assert tail_cubed < (Fraction(1, 100)-low)**3
    assert 2761**3 > 15_360_000_000
    print("shifted_prime_cofactor", "admitted_exponent_pairs", pairs,
          "head_envelope", low, "tail_envelope_cubed", tail_cubed, "cap", "<1/100")


def check_power_budget():
    window = 10**7
    known_q = (7, 19, 163, 487, 1459, 39367)
    catalogue = {5: 103_859_419, 6: 103_859_419, 7: 103_859_419,
                 8: 103_859_419, 9: 2_094_938_071}
    rows = {}
    for k, largest in catalogue.items():
        step = 2 * 3**k
        assert (largest - 1)//step < window
        rows[k] = []
        for q in known_q:
            v, power = 1, q
            while step*power <= largest - 1:
                if step*power > window - 1:
                    rows[k].append((q, v))
                v += 1
                power *= q
    assert [len(row) for row in rows.values()] == [4, 4, 3, 3, 9]
    head = sum((Fraction(len(row), 3**k) for k, row in rows.items()), Fraction(0))
    assert head == Fraction(53, 2187)

    assert 2*3**14+1 <= window < 2*3**15+1
    prefix = {16, 17, 30}
    allowed_q_exponents = [1, 2, 4, 5, 6, 9] + sorted(prefix)
    for r in range(15, 31):
        h = 3**r
        candidate = 2*h + 1
        if r in prefix:
            assert any(pow(base, h, candidate) == 1
                       and gcd(pow(base, h//3, candidate)-1, candidate) == 1
                       for base in (9, 25))
            assert (h+1)**2 > candidate
        else:
            assert pow(2, candidate-1, candidate) != 1

    residue_starts = [u for u in range(31, 43) if u % 4 != 3 and u % 6 != 1]
    assert residue_starts == [32, 33, 34, 36, 38, 40, 41, 42]
    prefix_weight = sum((Fraction(5, 5*a+3) for a in allowed_q_exponents), Fraction(0))
    assert prefix_weight < Fraction(11, 6)
    assert 2**5 > 3**3
    assert Fraction(11, 30) < Fraction(20, 33)**2
    assert 10*6**2 < 19**2
    nonpure = head + Fraction(19, 6*486) * (Fraction(26, 15) + Fraction(7, 5)*Fraction(20, 13))
    assert nonpure == Fraction(4697, 94770)
    lower = sum(Fraction(1, 3**k) for k in prefix)
    assert lower == Fraction(6377293, 205891132094649)
    checked = []
    for r in range(31, 61):
        if r % 4 == 3 or r % 6 == 1:
            continue
        candidate = 2*3**r + 1
        low_k = (8*r+8)//9 - 1
        assert all(pow(base, 3**low_k, candidate) != 1 for base in (9,25))
        assert low_k+1 >= 27
        checked.append(r)
    pure = lower + Fraction(30, 3**27) + Fraction(1, 3000)
    assert Fraction(6, 5*60**2) == Fraction(1, 3000)
    assert nonpure + pure < Fraction(1, 20)
    print("powers finite head", rows, "upper", head, "nonpure upper", nonpure)
    print("frozen pure prefix", list(range(15,31)), "rechecked exponents", checked,
          "all-power upper", nonpure + pure, "lower", lower, "cap", "<1/20")


def check_mixed():
    cutoff = 10**7
    bounds = ((10287, 106850), (3428, 35616), (1142, 11871),
              (380, 3956), (126, 26607))
    raw_counts = []
    mixed_counts = []
    pure5 = []
    for k in range(5, 10):
        H = 3**k
        end = 103_859_419 if k <= 8 else 2_094_938_071
        lower = (cutoff - (2*H+1)) // (4*H)
        upper = (end - (2*H+1)) // (4*H)
        assert (lower, upper) == bounds[k-5]
        # Only locate exponent pairs for a smooth integer in the archived
        # window. Never construct or test the p or q belonging to the pair.
        assert 3**11 > upper and 5**8 > upper
        raw = [(a, b) for a in range(1, 11) for b in range(1, 8)
               if lower < 3**a * 5**b <= upper]
        allowed = {d for d in range(6) if d != 1 and
                   (1+2*pow(3, k % 6, 7)*(1+2*pow(3, d, 7))) % 7}
        kept = [(a, b) for a, b in raw if k % 4 != 3 and (a-b) % 6 in allowed]
        raw_counts.append(len(raw))
        mixed_counts.append(len(kept))
        pure5.extend((k, b) for b in range(8) if lower < 5**b <= upper
                     and (b == 0 or b % 6 in (1, 3)))
    assert raw_counts == [12, 11, 10, 8, 18]
    assert mixed_counts == [8, 8, 0, 6, 13]
    assert pure5 == [(5, 7)]
    mixed_head = sum(Fraction(number, 3**k) for k, number in enumerate(mixed_counts, 5))
    assert mixed_head == Fraction(895, 19683)
    joint_head = mixed_head + Fraction(38, 6561) + Fraction(1, 243)
    assert joint_head == Fraction(1090, 19683)

    assert (3*5) % 7 == 1 and (2*3+1) % 7 == 0
    assert (1+2*3**3) % 5 == 0 and pow(3, 4, 5) == 1
    assert 5 % 3 == 2 and (2*pow(5, 5, 7)+1) % 7 == 0
    for last in range(6):
        assert 3*(1+sum(b <= last for b in (1, 3))) <= last+6
    assert 3**10 < 5**7 and 3**7 < 5**5
    pure5_tail_cubed = Fraction(14, 15)**3 * Fraction(10, 3**20)
    assert pure5_tail_cubed < (Fraction(1, 180)-Fraction(1, 243))**3

    assert Fraction(377, 252)**3 < 5*Fraction(7, 8)**3
    assert Fraction(15, 11*3**8) < Fraction(1, 16)**3
    axis_tail_cubed = Fraction(16, 15)**3 * Fraction(4, 3)**3 * Fraction(11, 3**22)
    assert axis_tail_cubed < Fraction(1, 950)**3
    r = Fraction(347, 500)
    assert 3*r**3 > 1
    geometric = r/27 + (1+r+r*r)/(81*(1-r**4))
    upper = joint_head + Fraction(7, 8)*geometric + Fraction(1, 2*3**9) + Fraction(1, 950)
    assert upper < Fraction(11, 100)
    print("shifted_3_5", "raw_mixed_counts", raw_counts, "permitted_mixed_counts", mixed_counts,
          "pure5_head", pure5, "joint_head", joint_head, "whole_rational_upper", upper)


def check_distinct_cofactors():
    """Two distinct factors named in the frozen cofactor catalogue."""
    exponents = (0, 1, 2, 4, 5, 6, 9)
    raw_counts = []
    retained = []
    for k in range(5, 10):
        H = 3**k
        end = 103_859_419 if k <= 8 else 2_094_938_071
        lower, upper = (10**7-1)//(2*H), (end-1)//(2*H)
        assert upper < 10**7
        pairs = [(a, b) for a in exponents for b in exponents if a < b
                 and lower < (1+2*3**a)*(1+2*3**b) <= upper]
        raw_counts.append(len(pairs))
        # Test two periodic classes of exponents at moduli 5 and 7 only.
        def allowed(a, b, modulus):
            period = 4 if modulus == 5 else 6
            qa = 1+2*pow(3, a % period, modulus)
            qb = 1+2*pow(3, b % period, modulus)
            return (1+2*pow(3, k % period, modulus)*qa*qb) % modulus != 0
        retained.append(sum(allowed(a, b, 5) and allowed(a, b, 7) for a, b in pairs))
    assert raw_counts == [3, 3, 5, 5, 9] and retained == [3, 1, 5, 2, 7]
    head = sum(Fraction(n, 3**k) for k, n in enumerate(retained, 5))
    assert head == Fraction(328, 19683)
    r = Fraction(347, 500)
    assert 4*Fraction(63, 100)**3 > 1 and 3*r**3 > 1
    upper = head+Fraction(63, 100)*r/(27*(1-r))
    assert upper < Fraction(7, 100)
    print("distinct_shifted_cofactors", "raw_counts", raw_counts, "retained", retained,
          "head", head, "whole_rational_upper", upper)


def _log_bounds(value, terms=20):
    """Enclose log(value), for the small positive integers used below."""
    ratio = Fraction(value - 1, value + 1)
    partial = sum(2 * ratio ** (2 * i + 1) / (2 * i + 1)
                  for i in range(terms))
    error = 2 * ratio ** (2 * terms + 1) / (
        (2 * terms + 1) * (1 - ratio * ratio)
    )
    return partial, partial + error


def _exp_one_bounds(terms=19):
    summand = Fraction(1)
    partial = summand
    for index in range(1, terms + 1):
        summand /= index
        partial += summand
    following = summand / (terms + 1)
    return partial, partial + following / (1 - Fraction(1, terms + 2))


def _check_theta(log_two, log_three, log_five):
    residues = {1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 14, 17, 19, 23, 29}
    for n in range(30):
        weight = n - n // 2 - n // 3 - n // 5 + n // 30
        assert weight == int(n in residues)
    assert 30 - 30 // 2 - 30 // 3 - 30 // 5 + 30 // 30 == 0

    a_lower, a_upper = [
        (14 * log_two[i] + 9 * log_three[i] + 5 * log_five[i]) / 30
        for i in (0, 1)
    ]
    assert Fraction("0.92129") < a_lower < a_upper < Fraction("0.92130")
    assert 3 * log_two[1] < Fraction("2.1")
    checks = [(20, "0.91", "1.11"), (24, "0.92", "1.106"),
              (32, "0.92", "1.106"), (40, "0.9212", "1.1056")]
    for power, lower, upper in checks:
        x = 2 ** power
        log_x = power * log_two[1]
        # Upper bounds for (psi - theta)/x, using x = 2^power.
        powers_error = Fraction("2.1") * (
            Fraction(1, 2 ** (power // 2))
            + Fraction(power - 2, 2 ** ((2 * power) // 3))
        )
        lower_endpoint = a_lower - 5 * (1 + log_x) / x - powers_error
        upper_endpoint = Fraction(6, 5) * a_upper + 5 * (1 + log_x) ** 2 / x
        assert Fraction(lower) < lower_endpoint
        assert upper_endpoint < Fraction(upper)
    return len(checks)


def _check_rankin(log_two, log_three, exp_one):
    log_two_lower, log_two_upper = log_two
    log_three_lower, log_three_upper = log_three
    e_upper = exp_one[1]
    # All t >= 1024 use theta(t) <= (7/5)t from the single-binomial proof.
    assert 2 * log_two_upper + 12 * log_two_upper / 1024 < Fraction(7, 5)
    assert 10 * log_two_lower > Fraction(20, 3)
    assert Fraction(7, 5) * (1 + Fraction(13, 7)) == 4
    assert 3 ** 2 * 2 ** 5 > 3 ** 5             # 3^(2/5) > 3/2
    assert 27 ** 2 * 2 ** 5 > 7 ** 5            # 27^(2/5) > 7/2
    assert Fraction(5, 8) < log_two_lower         # exp(5/8) < 2
    assert 13 * log_three_upper + Fraction(7, 5) * 2 * 32 < 105
    assert Fraction(16, 15) * e_upper * 4 < 12
    # The rough Euler factors for q > Y cost at most 8 + 3 log k.
    assert Fraction(4, 3) * (Fraction(1, 2) + 2 * (1 + log_three_upper)) < 8

    cases = [(8, 26, 32, Fraction(7, 5), Fraction(17, 2), 36000, 38006),
             (6, 38, 48, Fraction("1.106"), Fraction(13, 2), 4500000, 5000000)]
    for scale, start_power, split_power, theta_cap, high_cap, low_cap, total_cap in cases:
        start = 2 ** start_power
        split = 2 ** split_power
        assert start ** 2 >= scale ** 2 * split
        assert start ** 2 >= scale ** 2 * 2 ** 16
        assert 16 * log_two_lower > 10           # sigma >= 2/5
        two_over_log = 2 / (split_power * log_two_lower)
        derivative_ratio = (1 + two_over_log) / (1 - two_over_log)
        abel = theta_cap * (1 + derivative_ratio)
        assert split ** 2 >= 1001 ** 5          # q^(-2/5) <= 1/1001
        denominator = Fraction(1001, 1000)

        if scale == 8:
            low = (105 + Fraction(16, 15) * e_upper * 4
                   * 2 ** (split_power // 2) / (split_power * log_two_lower))
        else:
            assert split_power == 48 and split_power >= 24
            assert 1 + derivative_ratio <= Fraction(32, 15)
            low = (36000 + Fraction(17, 2) * 2 ** (split_power // 2)
                   / (split_power * log_two_lower))

        assert low < low_cap
        assert e_upper * denominator * abel < high_cap
        log_start = start_power * log_two_upper
        # 1800 bounds the optional extra term 1800*k^(-1/8) at k >= 1.
        assert low_cap + 1800 + 8 < total_cap
        # (total_cap + 3 log k) log(k)/k decreases when log(k) >= 2.
        assert start_power * log_two_lower > 2
        fixed_price = (total_cap + 3 * log_start) * log_start / start
        saving = (log_three_lower - high_cap / scale) / 2
        assert saving - fixed_price > Fraction(1, 256)
    return len(cases)


def check_constants():
    """Check rational Taylor tails, floor residues, and six onset certificates."""
    log_two, log_three, log_five = (_log_bounds(n) for n in (2, 3, 5))
    exp_one = _exp_one_bounds()
    assert Fraction("0.6931") < log_two[0] <= log_two[1] < Fraction("0.6932")
    assert Fraction("1.0986") < log_three[0] <= log_three[1] < Fraction("1.0987")
    assert Fraction("1.6094") < log_five[0] <= log_five[1] < Fraction("1.6095")
    assert Fraction("2.7182") < exp_one[0] <= exp_one[1] < Fraction("2.7183")
    theta_checks = _check_theta(log_two, log_three, log_five)
    rankin_checks = _check_rankin(log_two, log_three, exp_one)
    return {"floor_residues": 30, "elementary_intervals": 4,
            "theta_endpoints": theta_checks, "rankin_endpoints": rankin_checks}


def check_semigroup():
    generators = (3, 7, 19, 163, 487, 1459, 39367)
    head_counts = []
    for k in (7, 8, 9):
        H = 3**k
        largest = 103_859_419 if k < 9 else 2_094_938_071
        low = (10**7-1)//(2*H)
        high = (largest-1)//(2*H)
        assert high < 10**7
        products = [1]
        for q in generators:
            expanded = []
            for old in products:
                new = old
                while new <= high:
                    expanded.append(new)
                    new *= q
            products = expanded
        assert len(products) == len(set(products))
        head_counts.append(sum(low < new <= high for new in products))
    assert head_counts == [44, 32, 89]
    head = Fraction(5, 3)*Fraction(11, 10)/16
    head += sum(Fraction(count, 3**k) for k, count in zip((7, 8, 9), head_counts))
    assert head < Fraction(29, 200)
    assert _log_bounds(10, 50)[0]*7 > 16

    prefix = {0, 1, 2, 4, 5, 6, 9, 16, 17, 30}
    assert all(3*sum(j <= end for j in prefix) <= 2*end+6 for end in range(8))
    assert 8 not in prefix and 8 % 4 != 3 and 8 % 6 != 1
    thresholds = {k:k*(3*k-10)//2 for k in range(10, 61)}
    cap = max(thresholds.values())-1
    assert cap == 5099
    counts = [0]*(cap+1)
    counts[0] = 1
    for a in range(cap//5+1):
        if a <= 30:
            admissible = a in prefix
        else:
            admissible = a % 4 != 3 and a % 6 != 1
        if admissible:
            weight = 5 if a == 0 else 5*a+3
            for index in range(weight, cap+1):
                counts[index] += counts[index-weight]
    middle = Fraction(0)
    for k, cutoff in thresholds.items():
        slack = sum((cutoff-i)*counts[i] for i in range(cutoff))
        alpha = Fraction(1) if k == 10 else Fraction(2, 3)
        middle += (5*alpha+Fraction(slack, 3**k))/(5*k+cutoff)
    assert middle < Fraction(47, 200)
    assert sum(Fraction(1, n*n) for n in range(1, 6))+Fraction(1, 5) < Fraction(5, 3)
    x = Fraction(17, 18)
    exp17 = sum(x**i/factorial(i) for i in range(14))
    exp17 += x**14/factorial(14)/(1-x/15)
    r = Fraction(43, 50)
    assert exp17 < 3*r
    assert Fraction(25, 192) < Fraction(1, 7)
    geometric = r**61/7*(61/(1-r)+r/(1-r)**2)
    assert geometric < Fraction(7, 1000)
    whole = Fraction(29, 200)+Fraction(47, 200)+Fraction(5, 61**2)+Fraction(10, 183)+Fraction(7, 1000)
    assert whole < Fraction(4, 9)
    print("semigroup head", head_counts, "weights 0..", cap,
          "51 middle bins < 47/200", "all-k upper", whole, "cap <4/9")
    return counts


def check_countermodel_constants():
    """Verify the stopping-product construction for Y = (k/4)^2."""
    fraction = Fraction
    lower_theta = fraction(91, 100)
    upper_theta = 3
    band_exponent = fraction(99, 100)
    first_binary_level = 1024

    # Natural logarithm margins: e > 8/3, log(3) < 11/10,
    # 4 log(2) < 3, and log_2(3) > 3/2.
    exp_lower = sum(fraction(1, factorial(i)) for i in range(5))
    assert exp_lower > fraction(8, 3)
    log_three_upper = fraction(11, 10)
    exp_log_three = sum(log_three_upper**i / factorial(i) for i in range(6))
    assert exp_log_three > 3
    assert sum(fraction(3, 4)**i / factorial(i) for i in range(4)) > 2
    assert 3**2 > 2**3

    # log_2(Y) >= 2044. The small-end correction in partial summation
    # is at most (3 + 0.91) / 1024 in units of sqrt(Y)/log(Y).
    log_y_floor = 2 * first_binary_level - 4
    assert log_y_floor * (1 - band_exponent) / 2 >= 10
    initial_weight = fraction(181, 100)
    assert 2 * lower_theta - (upper_theta + lower_theta) / 2**10 > initial_weight

    # After t draws without replacement the weights of all used primes
    # sum to at most 4 log(3)/(0.99 sqrt(Y^0.99)) in the same units.
    assert log_y_floor * band_exponent / 2 >= 1000
    available_weight = fraction(9, 5)
    depletion = 4 * log_three_upper / (band_exponent * 2**1000)
    assert initial_weight - depletion > available_weight
    growth = fraction(17, 16)
    branching_lower = fraction(8, 3) * available_weight * band_exponent
    branching_lower /= 4 * log_three_upper
    assert branching_lower == fraction(27, 25) > growth
    assert growth**16 > 2
    # e < 3 follows by n! >= 2^(n-1) for n >= 2, strictly for n >= 3.
    assert factorial(3) > 2**2

    # Primes q in (sqrt(H)/8, sqrt(H)] contribute > sqrt(H)/(2k)
    # choices since log(sqrt(H)) < k. This uses no prime enumeration.
    assert lower_theta - fraction(upper_theta, 8) > fraction(1, 2)
    assert log_three_upper / 2 < 1

    # The optional switch c in {1, 7} keeps the product <= H^(3/2)
    # when small-prime draws stop above H/(7Y). The two choices have
    # distinct nonzero residues mod 5, so at most one can yield 5 | P.
    assert 1 % 5 != 7 % 5 and 7 % 5 != 0 and 7 % 3 != 0
    assert 7 < 3**2
    assert 2**log_y_floor > 7

    # For d=floor(log_2(k)) >= 1024, t > 3*2^d/(4*(d+1))-2.
    # Compare with 16*(3d+6). The polynomial on the right after
    # clearing denominators grows by a factor < 2 at every step.
    d = first_binary_level
    stopping_margin = 16 * (3 * d + 6)
    assert 3 * 2**d > 4 * (d + 1) * (stopping_margin + 2)
    ratio = fraction(d + 2, d + 1) * fraction(48 * d + 146, 48 * d + 98)
    assert ratio < 2
    # 2^(3d+6) > (9/2)k^3 for k < 2^(d+1), enough even after switching.
    assert 2**6 > fraction(9, 2) * 2**3

    # H^(1/6) > 56Y for this range, so q*s*c > H^(4/3).
    # Here log_2(56Y) < 2d+8 and log_2(H)/6 > k/4.
    assert 2**d > 4 * (2 * d + 8)
    assert (2 * d + 10) < 2 * (2 * d + 8)
    # In the even-k cyclic model H=s^2, s>=3; (s-1)^3 > H/32.
    assert fraction(8, 27) * 3 > fraction(1, 32)


def check_endpoint_constants():
    f = Fraction
    c = f(1, 10**6)
    start = 200
    # Bounds on derivatives of the fractional-part integral, for 0<s<=1/20.
    assert 1 + f(21, 20) < 3
    assert 2 + 2 * f(21, 20) < 5
    assert 1 + 3 * f(1, 20) < 2
    assert 2 * 3 + 5 * f(1, 20) < 7
    assert 2 * 35 + 4 * (5 + 2) < 128
    # First adverse endpoint in the return-interval integral and its prefix.
    # Prove 2U^2 -(11/3)(U+100)^2+1 < -128 for every nonnegative U.
    assert f(11, 3) > 2 and f(11, 3) * 100**2 > 129
    assert 4 * 120 * (100**3 + 100**2) < 100**5
    assert f(201, 200)**2 * 2 < 3
    assert 8 * start**2 < c * 2**(start // 2)
    # Bounds for F, and for two disjoint bands in the finite positive measure.
    assert f(222, 100) + f(3 * 2**12, 2**100) < f(23, 10)
    assert 2 - 4 * c / start**2 - f(6, 2**50) > f(19, 10)
    assert f(91, 100) - f(111, 200) > f(1, 10)
    assert 8 * (f(91, 800) - f(111, 1600))**2 > f(1, 10)**2
    assert f(1, 10) / 8**2 == f(1, 640)
    assert f(1, 1280) - 4 * 3 * 3 * c > f(1, 2000)
    assert f(3**6, 2) < 365
    # Endpoint comparisons for the continuous parameter tuning the mean.
    # e^(1/4)<4/3 follows from e<3. e^(3/2)>4 from e>8/3.
    assert 3 < f(4, 3)**4
    assert f(8, 3)**3 > 4**2
    assert f(4, 3) * f(23, 10) < 4
    assert f(9, 10) * f(19, 10) * 4 > 6
    assert 2 * f(8, 3) - f(1, 10) > 4
    assert f(6, 64) < f(1, 2)
    assert 8 * 15 * 20 < 2**50 and 2 * 20 < 2**100
    assert f(91, 100) - f(3, 8) > f(1, 2)
    assert f(11, 10) / 2 < 1
    # The two final errors are separately <= exp(u/2)/(8000 u^3).
    assert 380 * 8000 * start**3 * (start + 1) < 2**(start // 2)
    assert 64000**2 * start**7 < 2**(start // 2)
    assert f(1, 2) > f(3, start) + f(1, start + 1)
    assert f(1, 4) > f(7, 2 * start)
    # Growing wheel: 7 <= W and mass of excluded primes <= c/u^2.
    assert 8 * 16000 * start**3 < 2**(start // 2)
    assert 6 * start**2 < c * 2**(start // 4)
    assert f(3, 2 * 16000) < f(1, 8000)
    # A squarefree integer loses at most exp(3 y_j) below y_j<=3 sqrt(k).
    assert 2**50 > 27


def check_residual_thresholds():
    for k, k3, k5, minimum in ((16,16,16,45991), (17,15,17,132861),
                                (30,30,30,87538746639)):
        h, b = 3**k, min(3**k3, 3**k5)
        p = 2*h + 1
        j, i = h.bit_length()-1, b.bit_length()-1
        lj, li = 1+j.bit_length(), 1+i.bit_length()
        cost = (j+1)*lj**2
        assert minimum == h//cost+1
        assert (minimum-1)*cost <= h < minimum*cost
        assert h*(p.bit_length()-1) < b*minimum*(i+1)*li**2
        assert minimum*(j+1)**2*(minimum*cost) > 2**j
        assert 2**j < 2*32*minimum*lj**2
        assert all(0 < n < p for n in (8, 24, 16, 224))
        assert k <= minimum
        print("residual K=0,J=1", p, "j", j, "T/lambda", cost, "lambda_min", minimum)


def check_refinements():
    e_high = _exp_one_bounds()[1]
    ln_two = _log_bounds(2)[1]
    ln_three = _log_bounds(3)[0]
    assert Fraction(109, 20) > Fraction("2.7183")*Fraction("2.004")/(
        (1-Fraction(2,100000))*(1-Fraction(1,100000)))
    assert (ln_three-(Fraction(109,20)+Fraction(1,2000))/5)/2-Fraction(1,4096) > Fraction(1,256)
    for M, a, n, cost in ((8, Fraction(17,2),26,38006),
                          (6,Fraction(13,2),38,5000000)):
        price = (cost+3*n*ln_two)*n*ln_two/2**n
        assert (ln_three-(a+Fraction(1,2000))/M)/2-price > Fraction(1,256)
    assert Fraction(16800*3*8, 2**30) < Fraction(1,2000)
    assert Fraction(4,3)*2+34+Fraction(68,3) < 60
    d=Fraction(1,1000)
    h=d/8
    L=100000
    gamma=h/(192*L)
    C=10000/(d*gamma)
    assert gamma==Fraction(1,153600000000)
    assert C>=max(24*L,5120/h,320)
    assert 2200/C < d*gamma/2
    assert 2*L*d>24 and e_high<3
    assert 5**12>3**17
    exponent=Fraction(17,18)+Fraction(63,20000)
    exp_upper=sum(exponent**i/factorial(i) for i in range(15))
    exp_upper+=exponent**15/factorial(15)/(1-exponent/16)
    assert exp_upper<3*Fraction(43,50)
    print("PASS extended smooth-predecessor constants, explicit theta contraction, large powers")


def check_full_indices():
    rows=[]
    for k in range(5,10):
        H=3**k
        low=(10**7-1)//(2*H)
        high=((103_859_419 if k<9 else 2_094_938_071)-1)//(2*H)
        assert 1 <= low and 15**k>high and 13**k>high
        pairs=[]
        for q in (3,5,7,11):
            v, power=k, q**k
            while power<=high:
                if power>low:
                    pairs.append((q,v))
                power*=q
                v+=1
        rows.append(pairs)
    assert [len(row) for row in rows]==[5,3,2,1,1]
    head=sum(Fraction(len(row),3**k) for k,row in zip(range(5,10),rows))
    main=Fraction(2,3)*sum(Fraction(1,j) for j in (10,11,12))+Fraction(1,3)*(Fraction(1,10)-Fraction(1,13))
    error=Fraction(15,52)*Fraction(4,5)**10
    l3=_log_bounds(3)[0]
    assert l3/3-1/(8*l3)>Fraction(1,4)
    assert head+main+error==Fraction(1359523532866,5497400390625)<Fraction(1,4)
    print("full indices rows",rows,"upper",head+main+error)


def check_larger_family():
    a0 = (Fraction(29,200)+Fraction(47,200)+Fraction(5,61**2)
          +Fraction(10,183)+Fraction(7,1000))
    # log(61)>4, log(1+log(61))>log(5)>3/2.
    assert _exp_one_bounds()[1]**4<61
    assert _log_bounds(5)[0]>Fraction(3,2)
    f61_low=2000*5*Fraction(5,2)**2
    extra=6*Fraction(11,10)*(1/(61*f61_low)+Fraction(2,3)/(2000*Fraction(5,2)))
    assert extra < Fraction(9,10000)
    assert a0+Fraction(9,10000)<Fraction(4,9)
    assert 5**7>3**10 and Fraction(3,10)*(Fraction(1,125)+Fraction(1,400))==Fraction(63,20000)
    print("all generators and high outsider multiplicities", "cap <4/9", "additional cap <9/10000")


def check_partition_recurrence(first_method):
    """Independent logarithmic-derivative recurrence, with exact division."""
    last = 5099
    weights = [5*a+3 if a else 5 for a in range(last//5+1)
               if (a in (0,1,2,4,5,6,9,16,17,30) if a<=30
                   else a%4!=3 and a%6!=1)]
    divisors = [0]*(last+1)
    for weight in weights:
        for i in range(weight,last+1,weight):
            divisors[i]+=weight
    coefficients = [1]
    for n in range(1,last+1):
        numerator=sum(divisors[j]*coefficients[n-j] for j in range(1,n+1))
        quotient,remainder=divmod(numerator,n)
        assert remainder==0
        coefficients.append(quotient)
    assert coefficients == first_method
    assert coefficients[-1]==9165099093088248042663
    thresholds={k:k*(3*k-10)//2 for k in range(10,61)}
    middle=Fraction(0)
    for k,b in thresholds.items():
        alpha=Fraction(1) if k==10 else Fraction(2,3)
        positive=sum((b-j)*coefficients[j] for j in range(b))
        middle+=(5*alpha+Fraction(positive,3**k))/(5*k+b)
    assert Fraction(23402469,10**8)<middle<Fraction(23402470,10**8)
    print("PASS independent 5100-coefficient recurrence",coefficients[-1],
          "middle inside (0.23402469,0.23402470)")


def check_remaining_margins():
    ln_2 = _log_bounds(2)
    ln_3 = _log_bounds(3)
    ln_5 = _log_bounds(5)
    # Constants used for the endpoint translations and the finite bridge.
    assert ln_2[0] > Fraction(2,3)
    assert ln_2[1] < Fraction(7,10)
    assert 3*ln_2[0] > 2
    assert _log_bounds(10,50)[1] < Fraction(7,3)
    assert (10**7-1)**2>4*3**25
    assert Fraction(19,3)*ln_3[1]/16+Fraction(2,3)*(26*ln_2[1]-Fraction(5,2))+Fraction(1,100)<11
    assert Fraction(19,3)*ln_3[1]/16+Fraction(2,3)*(38*ln_2[1]- Fraction(5,2))+ Fraction(1,10)<17
    assert 14**2 > _exp_one_bounds()[1]**5    # log(14)>5/2
    assert 2**26/(256*26*ln_2[1])>14400
    assert 17000 < 10**5
    # Quadratic residue lift used for the all-k abstract group, not a primality test.
    u, modulus = 1, 3
    for _ in range(12):
        lifts=[u+t*modulus for t in (0,1,2) if ((u+t*modulus)**2+2)%(3*modulus)==0]
        assert len(lifts)==1
        u,modulus=lifts[0],3*modulus
    assert (u*u+2)%modulus==0
    print("PASS finite bridge, dyadic onset margins and twelve algebraic lifts")


def check_named_labels():
    results = []
    for p,k,g,target in ((86093443,16,9,25),(258280327,17,25,9),
                         (411782264189299,30,9,25)):
        H=3**k
        cube_root=pow(g,H//3,p)
        digit_values=[1,cube_root,cube_root*cube_root%p]
        d=0
        for i in range(k):
            residual=target*pow(g,-d,p)%p
            probe=pow(residual,3**(k-i-1),p)
            digit=digit_values.index(probe)
            d+=digit*3**i
        assert 0<=d<H and pow(g,d,p)==target
        # Unimodular basis operations on A+dB = 0 (mod H).
        u,v=(H,0),(-d,1)
        def norm2(v):
            return v[0]*v[0]+v[1]*v[1]
        while True:
            if norm2(u)>norm2(v):
                u,v=v,u
            inner=u[0]*v[0]+u[1]*v[1]
            denominator=norm2(u)
            if 2*abs(inner)<=denominator:
                break
            rounded=(2*abs(inner)+denominator)//(2*denominator)
            if inner<0:
                rounded=-rounded
            old_norm=norm2(v)
            v=(v[0]-rounded*u[0], v[1]-rounded*u[1])
            assert norm2(v)<old_norm
        assert abs(u[0]*v[1]-u[1]*v[0])==H
        assert all((a+d*b)%H==0 for a,b in (u,v))
        s=max(abs(u[0]),abs(u[1]))
        amax=s*(abs(v[0])+abs(v[1]))//H
        bmax=s*(abs(u[0])+abs(u[1]))//H
        options=[]
        for a in range(-amax,amax+1):
            for b in range(-bmax,bmax+1):
                if (a,b)==(0,0):
                    continue
                x,y=a*u[0]+b*v[0],a*u[1]+b*v[1]
                if g==25:
                    x,y=y,x
                if x<0 or (x==0 and y<0):
                    x,y=-x,-y
                options.append((max(abs(x),abs(y)),x,y))
        rho,x,y=min(options)
        assert rho<=s and pow(9,x,p)*pow(25,y,p)%p==1
        results.append((p,g,target,d,rho,x,y,amax,bmax))
    exact=((24212572,4450,2737,-4450,1),
           (104564853,7596,3773,7596,1),
           (84686327651192,13959020,387559,-13959020,29))
    for row,(d0,rho0,x0,y0,rough_start) in zip(results,exact):
        p,g,target,d,rho,x,y,amax,bmax=row
        H=(p-1)//2
        assert (d,rho,x,y)==(d0,rho0,x0,y0)
        assert gcd(x,y)==1 and rho*(abs(x)+abs(y))<H
        j=H.bit_length()-1
        L=1+j.bit_length()
        cost=(j+1)*L**2
        assert 25<=j+1<49 and cost%2==0
        assert (rough_start-1)**3*(j+1)**2*cost**2<=2**(j+1)
        assert 2**(j+1)<rough_start**3*(j+1)**2*cost**2
        assert 2**j<32*L**2*rho**3
        assert 2*5**9+1<=10**7<2*5**10+1
    for row in results:
        print("named label and exact shortest relation", *row)
    return results


def check_residual_staircases():
    """Replay exactly the frozen 217 points inside m**8 <= H."""
    total=0
    retained=[]
    for k in range(1,31):
        H=3**k
        m=1
        while m**8<=H:
            p=1+2*H*m
            if p>10**7:
                total+=1
                if all(pow(b,H,p)==1 for b in (9,25)) and any(pow(b,H//3,p)!=1 for b in (9,25)):
                    retained.append((k,m,p))
            m+=2
    assert total==217 and retained==[(16,1,86093443),(17,1,258280327),(30,1,411782264189299)]
    assert Fraction(26,24)*Fraction(7,6)**2<2 and 3**7>2**8
    def cost(k):
        j=(3**k).bit_length()-1
        return (j+1)*(1+j.bit_length())**2
    assert cost(32)==2499 and 3**32//cost(32)==741_504_677_411
    assert cost(31)==2450 and (2*3**31+1)%5==0
    end=12_005_313_824
    assert 3**31<84**8 and 3**31//(21*cost(31))==end
    assert all(m<=21*(1+((m.bit_length()-1)//2)) for m in range(1,64,2))
    tail=sum(Fraction(1,3**a) for a in (32,33,34,36,38,40,41,42))/(1-Fraction(1,3**12))
    assert tail==Fraction(21529,27354695810095066140)<Fraction(8,10**16)
    print("PASS frozen 217 growing-index inputs",retained,"unit and growing-index exact lambda caps",741504677411,end)


def check_frozen_reference(path):
    data = Path(path).read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    assert digest == "ba5c91c8971d28ef3ff61d6d151133a4f4c2791ae86955a75363bb2b38c7e674"
    reference = runpy.run_path(str(path))
    for p, h3, h5 in ((86093443,3**16,3**16),(258280327,3**15,3**17),
                       (411782264189299,3**30,3**30)):
        assert reference["is_inert"](p)
        assert reference["periods"](p) == (h3,h5)
        assert reference["top_prime"](p) == 3
    print("PASS frozen fibrekit on three named inputs",digest)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this verifier without -O")
    if len(sys.argv) > 2:
        raise SystemExit("Expected only an optional path to the frozen fibrekit.py")
    wall, cpu = time.perf_counter(), time.process_time()
    check_native()
    check_residual_thresholds()
    check_named_labels()
    check_residual_staircases()
    check_prime_cofactor()
    check_power_budget()
    check_mixed()
    check_distinct_cofactors()
    semigroup_coefficients = check_semigroup()
    check_larger_family()
    check_partition_recurrence(semigroup_coefficients)
    check_remaining_margins()
    check_full_indices()
    print("PASS elementary estimates", check_constants())
    check_refinements()
    check_countermodel_constants()
    check_endpoint_constants()
    if len(sys.argv) == 2:
        check_frozen_reference(sys.argv[1])
    print("PASS W4-R03-S2", "wall_seconds", round(time.perf_counter()-wall, 6),
          "cpu_seconds", round(time.process_time()-cpu, 6))
