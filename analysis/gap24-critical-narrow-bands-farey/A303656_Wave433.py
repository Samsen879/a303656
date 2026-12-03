#!/usr/bin/env python3
"""Independent finite controls for #3155. Standard library only."""
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
import sys

PINS = {
    "3145": "083712148c1d25c378e3f1a51af275ddfbf863131ea4f90a26cf0eb33f48f3cd",
    "3150": "2099df57f9ae0d28bfc7360f883b822f445df0b4f124d54baedf0b29d27c03f0",
    "3155": "128aca6bad4b120ec9c5b0ce8bc6647e528014fdd44c8a7be15b2b091101a31a",
}
E0, V = 1080, 337


def integer_root(n, degree):
    left, right = 0, 1 << ((n.bit_length() + degree - 1) // degree)
    while left + 1 < right:
        middle = (left + right) // 2
        if middle**degree <= n:
            left = middle
        else:
            right = middle
    return left


def roots(p, pivot, small):
    inv = pow(pivot, -1, p)
    actual = set()
    for bottom in range(p):
        other = (6 + small * bottom) * inv % p
        m = pivot*pivot + small*small + bottom*bottom + other*other - 12
        if m*(m+24) % p == 0:
            actual.add(bottom)
    return actual


def branch_controls(p, pivot, expected_size):
    imaginary = next(x for x in range(1, p) if x*x % p == p-1)
    count = 0
    duplicates = 0
    for small in range(p):
        branches = []
        for i in (imaginary, -imaginary):
            denominator = (small + i*pivot) % p
            if not denominator:
                continue
            for delta in (-1, 1):
                branches.append((delta*i*pivot - 6*pow(denominator, -1, p)) % p)
        actual = roots(p, pivot, small)
        assert set(branches) == actual
        count += len(actual)
        duplicates += len(branches) - len(actual)
    # At zero linear twist mod p and h divisible by p, every summand is 1.
    assert count == 4*(p-1)-duplicates == expected_size
    assert duplicates == 2 and count*count > 16*p
    return count


def line_root_count(p, pivot, small, bottom, other):
    return sum(
        (m := pivot*pivot + small*small + (bottom+pivot*j)**2
         + (other+small*j)**2 - 12)*(m+24) % p == 0
        for j in range(p)
    )


def polynomial(prime_arguments, anchor, value):
    bins = defaultdict(list)
    for p, arg in prime_arguments.items():
        j = 0
        while p ** (2 ** (j+1)) <= V:
            j += 1
        bins[j].append(value if p == anchor else arg)
    factors = []
    for j, arguments in bins.items():
        cap = 13 + 2*j
        elementary = [Fraction(1)] + [Fraction(0)]*cap
        for arg in arguments:
            for d in range(cap, 0, -1):
                elementary[d] += arg*elementary[d-1]
        factors.append((sum((-1)**d*elementary[d] for d in range(cap)),
                        elementary[cap]))
    return prod(upper for upper, _ in factors) - sum(
        correction*prod(upper for l, (upper, _) in enumerate(factors) if l != j)
        for j, (_, correction) in enumerate(factors)
    )


def floor_count(lo, hi, residue, period):
    return (hi-residue)//period - (lo-residue)//period


def native(pivot, small_index, j, p, phase, shared, root_x):
    small = pivot - 3 - E0*small_index
    assert 0 < small < pivot and gcd(small, pivot) == 1
    assert (pivot % E0, small % E0) == (659, 656)
    bottom = (-6*pow(small, -1, pivot)) % pivot + pivot*j
    other, rem = divmod(6+small*bottom, pivot)
    assert rem == 0 and pivot*other-small*bottom == 6
    a = pivot*pivot+small*small
    m = a+bottom*bottom+other*other-12
    assert m == (pivot-other)**2 + (small+bottom)**2
    assert m+24 == (pivot+other)**2 + (small-bottom)**2
    x, h_window = root_x**6, root_x**4
    assert (m % 216, m % 5, m*(m+24) % p) == (phase, 3, 0)
    assert a*1000 <= x <= a*10**6
    center = Fraction(a-12)+Fraction(36,a)
    # Compute the actual square on the curved z line before using its cuts.
    squared_offset = (Fraction(bottom)+Fraction(6*small,a))**2*a/pivot**2
    assert center + squared_offset == m
    for start, wanted in ((m-h_window, 1), (m, 0)):
        assert x <= 3*start and start <= x and center <= start-h_window
        assert (int(squared_offset <= start+h_window-center)
                - int(squared_offset <= start-center)) == wanted

    digit = bottom % E0
    address = (bottom-digit)//E0
    q_basis = (bottom % p - digit)*pow(E0, -1, p) % p
    inv_basis = (-6*pow(small,-1,pivot)-digit)*pow(E0,-1,pivot) % pivot
    assert (address % p, address % pivot) == (q_basis, inv_basis)
    false_digit = next(
        c for c in range(1,p)
        if (bottom+E0*pivot*c) % p not in roots(p,pivot,small)
    )
    false_address = address + pivot*false_digit
    k = pivot//root_x
    h = p*k
    assert Fraction(1,2*root_x) < Fraction(h,p*pivot) <= Fraction(1,root_x)
    assert h % (pivot//shared) and (h+1) % p
    assert h*(false_address-address) % (p*pivot) == 0
    assert (h+1)*(false_address-address) % (p*pivot)
    # The false private digit therefore cannot be inferred from this mode.

    arguments = {}
    for sp in range(5, V+1, 4):
        if any(sp % d == 0 for d in range(2,isqrt(sp)+1)):
            continue
        observed = line_root_count(sp,pivot,small,bottom,other)
        expected = 4-2*(a % sp == 0)-(a % sp == 6 % sp)-(a % sp == -6 % sp)
        assert observed == expected
        arguments[sp] = Fraction(sp+1, 2*sp-1)*Fraction(observed,sp)
    # This difference keeps all optional variables and the actual correction.
    derivative = polynomial(arguments,p,Fraction(1)) - polynomial(arguments,p,Fraction(0))
    hit_weight = -derivative*Fraction(p+1,2*p-1)*(1-arguments[p]*Fraction(2*p-1,p+1))
    assert hit_weight > 0
    return phase, p


def rational_control():
    # A singleton slope keeps repeated pivots even when the entire width is 0.
    # Projection removes that slope exactly when its reduced denominator divides d.
    q, numerator, denominator = 41, 2, 19
    lower, upper = 2048, 4096
    eligible = []
    for pivot in range(lower,upper+1):
        if pivot % q == 0 or pivot % denominator:
            continue
        h = q*numerator*(pivot//denominator)
        assert h % q == 0 and Fraction(h,q*pivot) == Fraction(2,19)
        assert h % pivot
        assert h % (pivot//denominator) == 0
        eligible.append(pivot)
    assert len(eligible) == 105
    return len(eligible)


def literal_projection_control():
    # Verify the aperture on an exact signed interval with one integer endpoint.
    lo, hi = Fraction(-79,3), Fraction(11)
    q, pivot, d, residue = 41, 38, 19, 11
    modulus = q*pivot
    integer_points = range(lo.__floor__()+1,hi.__floor__()+1)
    summed = sum(sum(n % modulus == r for n in integer_points)
                 for r in range(residue,modulus,q*d))
    assert summed == floor_count(lo,hi,residue,q*d) == 1
    assert Fraction(d,pivot)*summed == Fraction(1,2)
    excluded = range(lo.__floor__()+1,hi.__ceil__())
    assert not any(n % (q*d) == residue for n in excluded)


def main():
    for arg in sys.argv[1:]:
        label, filename = arg.split("=",1)
        assert sha256(Path(filename).read_bytes()).hexdigest() == PINS[label]
    step = 13*E0
    offset = 659 + E0*((-659*pow(E0,-1,13))%13)
    pivot = offset + (41**94//step+11)*step
    partner = pivot + 41**35*step
    shared = gcd(pivot,partner)
    assert shared == 13 and gcd(41*53,pivot*partner) == 1
    root_x = integer_root(48000*pivot*pivot,6)
    x = root_x**6
    assert 337**87 < x and 36**2 > 337 and 36 < 41 < 53 < 72 < 337
    assert (partner-pivot)**48 > x**7 and shared**6 < x
    counts = (branch_controls(41,pivot,158),branch_controls(53,partner,206))
    controls = [native(t, i, j, p, phase, shared, root_x)
                for t,p,phase,i,j in ((pivot,41,73,15,120),(pivot,41,181,29,124),
                                     (partner,53,73,124,93),(partner,53,181,20,144))]
    assert Fraction(7,12)+Fraction(1,16)+Fraction(1,174) < Fraction(2,3)
    assert Fraction(7,12)+Fraction(2,87) < Fraction(2,3)
    literal_projection_control()
    print("Native phase/anchor controls", controls)
    print("Zero-twist private-prime complete counts", counts)
    print("Zero-width rational surviving pivots", rational_control())
    print("PASS: genuine roots, false private digit, projection, and both endpoint atoms")


if __name__ == "__main__":
    main()
