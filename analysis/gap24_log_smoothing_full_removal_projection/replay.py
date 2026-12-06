#!/usr/bin/env python3
"""Exact controls for the full-removal projection and original marked Brun coefficient."""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod

V = 169
P = 13
D_PRIMES = (13, 17)
D = prod(D_PRIMES)
X = V**96
H = V**64
SCALE = V**32
PRIMES = tuple(p for p in range(5, V+1, 4)
               if all(p % q for q in range(2, isqrt(p)+1)))
# The original bin boundaries at v=169 are 13 and sqrt(13).
BINS = (tuple(p for p in PRIMES if p > 13), tuple(p for p in PRIMES if p <= 13))


@dataclass(frozen=True)
class Row:
    s: int
    t: int

    def __post_init__(self):
        assert self.s % 2 == 1 and self.t % 2 == 0 and gcd(self.s, self.t) == 1
        assert 2*(self.s-self.t) == 6

    @property
    def A(self):
        return self.s**2+self.t**2

    @property
    def x(self):
        return F(2*(self.s+self.t), self.A)

    @property
    def a0(self):
        return self.A+F(36, self.A)-12

    def m(self, j):
        return self.A+(2+j*self.s)**2+(2+j*self.t)**2-12

    def disk(self, j, endpoint):
        return self.A*(self.x+j)**2 <= endpoint-self.a0


def native_row(shift):
    target = isqrt(X//(4*(1+shift**2)))
    z = (target-11)//216
    return Row(11+216*z, 8+216*z)


def root_count(row, p):
    actual = sum(row.m(j)*(row.m(j)+24) % p == 0 for j in range(p))
    A = row.A
    formula = 4-2*int(A % p == 0)-int((A-6) % p == 0)-int((A+6) % p == 0)
    assert actual == formula
    return actual


def elementary(values):
    coefficients = [F(1)]
    for value in values:
        coefficients.append(F(0))
        for degree in range(len(coefficients)-1, 0, -1):
            coefficients[degree] += coefficients[degree-1]*value
    return coefficients


def differentiate(bins, weights, marked):
    u, v = [], []
    full_optional = F(1)
    for j, primes in enumerate(bins):
        selected = sum(p in marked for p in primes)
        values = [weights[p] for p in primes if p not in marked]
        count = 13+2*j-selected
        elementary_values = elementary(values)
        truncated = sum((-1)**r*c for r, c in enumerate(elementary_values[:count]))
        next_term = elementary_values[count] if count < len(elementary_values) else 0
        optional_product = prod(1-t for t in values)
        assert sum(values) <= 4 and abs(truncated-optional_product) <= next_term
        u.append((-1)**selected*truncated)
        v.append(next_term)
        full_optional *= optional_product
    exact = prod(u)-sum(value*prod(u[:j]+u[j+1:]) for j, value in enumerate(v))
    return exact, full_optional


def original_subsets(bins, weights, marked):
    """Evaluate rho(Df) by original monomial membership, without differentiation."""
    initial = [sum(p in marked for p in primes) for primes in bins]
    optional = [(j, p) for j, primes in enumerate(bins) for p in primes if p not in marked]
    total = F(0)
    for mask in range(1 << len(optional)):
        degree = initial.copy()
        value = F(1)
        for idx, (j, p) in enumerate(optional):
            if mask >> idx & 1:
                degree[j] += 1
                value *= weights[p]
        overflow = [d-(12+2*j) for j, d in enumerate(degree) if d > 12+2*j]
        if overflow in ([], [1]):
            total += (-1)**sum(degree)*value
    return total


def check_signed_coefficient(row):
    assert BINS == (tuple(p for p in PRIMES if 13 < p <= 169), (5, 13))
    assert len(BINS[0]) == 15 and D_PRIMES == tuple(p for p in PRIMES if P <= p <= 2*P)
    weights = {p: F((p+1)*root_count(row, p), p*(2*p-1)) for p in PRIMES}
    for marked in (D_PRIMES, (17, 29)):
        exact, full_optional = differentiate(BINS, weights, marked)
        assert exact == original_subsets(BINS, weights, marked)
        assert exact != full_optional and exact != 0
    print("signed optional polynomial: exact original subsets match both marked-bin derivatives")
    print("v=169 has a genuine truncation defect relative to the full optional product")


def check_projection(row, phase):
    base = {j for j in range(108) if row.m(j) % 216 == phase}
    native = Counter(j % 108 for j in range(108*D)
                     if (m := row.m(j)) % 216 == phase and m*(m+24) % D == 0)
    fibers = prod(root_count(row, p) for p in D_PRIMES)
    assert base and 0 < fibers < D
    assert native == Counter({j: fibers for j in base})
    return fibers


def check_atoms_and_band(row, shift, phase):
    atom = row.m(shift)
    assert row.m(shift) % 216 == phase and F(X, 3) <= atom-H <= atom <= X
    assert row.A*(row.x+shift)**2 == atom-row.a0
    assert int(row.disk(shift, atom))-int(row.disk(shift, atom-H)) == 1
    assert int(row.disk(shift, atom+H))-int(row.disk(shift, atom)) == 0
    assert not row.disk(shift, atom-F(1, 3)) and row.disk(shift, atom+F(1, 3))

    # Exactly 5 < log log X < 8: e<3, e>5/2, and 4<log(169)<6.
    assert 3**4 < V < F(5, 2)**6 and 96*4 > 3**5 and 96*6 < F(5, 2)**8
    lower_N, upper_N = F(5*SCALE, 256), F(8*SCALE, 256)
    proj_xi = -(-9*SCALE//256)
    reduced_xi = proj_xi+F(1, D)
    assert upper_N < proj_xi < reduced_xi < 2*lower_N
    assert (108*D*reduced_xi).denominator == 1
    assert gcd((108*D*reduced_xi).numerator, D) == 1
    for start in (atom-H, atom, atom-F(1, 3)):
        assert F(X, 3) <= start <= X and row.a0 <= start-H
        for endpoint in (start, start+H):
            # 4 lambda >= 20 sqrt(A R) / H at the literal logarithmic smoothing.
            assert 400*F(row.A, H**2)*(endpoint-row.a0) > (2*upper_N)**2
    fibers = check_projection(row, phase)
    print(f"phase {phase}: exact full-removal lift count {fibers}; both physical endpoints in plateau")


def main():
    assert H**3 == X**2 and SCALE**3 == X
    phase181 = native_row(-8)
    check_signed_coefficient(phase181)
    check_atoms_and_band(phase181, -8, 181)
    check_atoms_and_band(native_row(46), 46, 73)
    print("PASS: literal logarithmic smoothing controls and half-open endpoint atoms")


if __name__ == "__main__":
    main()
