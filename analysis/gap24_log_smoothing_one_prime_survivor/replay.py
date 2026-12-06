#!/usr/bin/env python3
"""Exact one-prime survivor, progression, and exceptional-weight controls."""
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import gcd, isqrt, prod

P, Q = 13, 17
D = P*Q
V = 169
X = V**96
H = V**64
SCALE = V**32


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

    def disk(self, j, Y):
        return self.A*(self.x+j)**2 <= Y-self.a0


def native_row(j, offset_mod_p):
    target = isqrt(X//(4*(1+j*j)))
    z = (target-11)//216
    residue = offset_mod_p+P*((-offset_mod_p)*pow(P, -1, Q) % Q)
    z -= (z-residue) % D
    return Row(11+216*z, 8+216*z)


def roots(row, p):
    return [j for j in range(p) if row.m(j)*(row.m(j)+24) % p == 0]


def check_progression_roots():
    for offset in (-24, 24):
        for prime in (2, 3, 5, 7, P, Q, 19):
            roots_product = sum(u*(P*u+offset) % prime == 0 for u in range(prime))
            assert roots_product == (1 if 24*P % prime == 0 else 2)
        assert all((P*u+offset) % P for u in range(P))


def check_projection(row, j, phase, offset):
    m = row.m(j)
    divided = m if offset == 24 else m+24
    assert divided % P == 0
    u = divided//P
    if offset == 24:
        assert (m, m+24) == (P*u, P*u+24)
    else:
        assert (m, m+24) == (P*u-24, P*u)
    assert m % 216 == phase and m*(m+24) % Q != 0

    period = 108*P
    lifted = [j+period*k for k in range(Q)
              if row.m(j+period*k)*(row.m(j+period*k)+24) % Q == 0]
    assert len(lifted) == len(roots(row, Q)) and j not in lifted
    assert all(row.m(i) % 216 == phase and row.m(i)*(row.m(i)+24) % D == 0 for i in lifted)
    optional_count = sum(row.m(j+period*k)*(row.m(j+period*k)+24) % (5*Q) == 0
                         for k in range(5*Q))
    assert optional_count == len(lifted)*len(roots(row, 5))
    # Original signs are mu(q)=-1 and rho(D)=+1, rho(5D)=-1.
    signed = -F(len(lifted), 108*D)+F(2, 3)*F(optional_count, 540*D)
    assert signed == -F(len(lifted), 108*D)*(1-F(2*len(roots(row, 5)), 15))

    far = []
    for k in range(j-period//2, j+period//2):
        m_far = row.m(k)
        if abs(k-j) > 1 and m_far % 216 == phase and m_far*(m_far+24) % P == 0:
            far.append(k)
    assert far and all(abs(k-j) <= 54*P for k in far)
    print(f"phase {phase}: n, {P}n{offset:+d}; removed q={Q} fails at the near shift, "
          f"recovers {len(lifted)} lifts; {len(far)} far survivors")


def exception(s, t, g):
    A = s*s+t*t
    n = 6//g
    return A*(g*A-n)*(g*A+n)


def check_exception_average():
    small_primes = (5, 13, 17)
    native = [(s, t, g) for s in range(1, 32, 2) for t in range(-20, 21, 2)
              for g in (1, 3) if gcd(s, t) == 1]
    E = [exception(*row) for row in native]
    assert E and all(E)
    weights = [prod(F(p, p-2) for p in small_primes if value % p == 0) for value in E]
    assert max(weights) > 1
    via_divisors = F(0)
    for size in range(len(small_primes)+1):
        for subset in combinations(small_primes, size):
            d = prod(subset)
            via_divisors += prod(F(2, p-2) for p in subset)*sum(value % d == 0 for value in E)
    assert via_divisors == sum(weights)
    for g in (1, 3):
        local = {}
        for p in small_primes:
            local[p] = sum(exception(s, t, g) % p == 0 for s in range(p) for t in range(p))
            assert local[p] <= 6*p
        d = 5*13
        composed = sum(exception(s, t, g) % d == 0 for s in range(d) for t in range(d))
        assert composed == local[5]*local[13]
    print("far weight: exact positive squarefree expansion and native CRT row counts")


def check_endpoints_and_band(row, j):
    atom = row.m(j)
    assert F(X, 3) <= atom-H <= atom <= X
    assert atom == row.a0+row.A*(row.x+j)**2
    assert int(row.disk(j, atom))-int(row.disk(j, atom-H)) == 1
    assert int(row.disk(j, atom+H))-int(row.disk(j, atom)) == 0
    assert not row.disk(j, atom-F(1, 3))

    # Bracket 5 < log log X < 8 with simple strict bounds on e.
    assert 3**4 < V < F(5, 2)**6 and 96*4 > 3**5 and 96*6 < F(5, 2)**8
    lo, hi = F(5*SCALE, 256), F(8*SCALE, 256)
    clock = -(-9*SCALE//256)
    xi_projected = clock+F(1, 108*P)
    xi_original = clock+F(1, 108*D)
    assert hi < xi_projected < 2*lo and hi < xi_original < 2*lo
    assert int(108*D*xi_projected) % Q == 0
    assert gcd(int(108*D*xi_original), D) == 1
    for start in (atom-H, atom, atom-F(1, 3)):
        assert row.a0 <= start-H
        for endpoint in (start, start+H):
            # 4 lambda > 20 sqrt(A R) / H at B=H/loglog X.
            assert 400*F(row.A, H**2)*(endpoint-row.a0) > (2*hi)**2


def main():
    assert P*P == V and H**3 == X**2 and SCALE**3 == X
    check_progression_roots()
    check_exception_average()
    for phase, j, a, offset in ((73, 46, 3, 24), (181, -8, 2, -24)):
        row = native_row(j, a)
        check_projection(row, j, phase, offset)
        check_endpoints_and_band(row, j)
    print("PASS: both signed progression branches, genuine logarithmic band and literal endpoints")


if __name__ == "__main__":
    main()
