"""Pinned weighted order-envelope recurrence and exact prefix subtraction."""
from bisect import bisect_right
from fractions import Fraction as F
from itertools import product

from order_input import (
    MODULUS_CUTOFF, ORDER_CUTOFF, PRIME_CUTOFF, SCALE, ceil_scaled, cycle, masses,
)
from pair_input import divisor_weight, valuations

TAIL_ENVELOPES = {
    (0, 0): F("0.001678724883"),
    (0, 2): F("0.000411582467"),
    (4, 0): F("0.001127462501"),
    (4, 2): F("0.000433181481"),
}

def order_upper():
    smooth, sigma, _ = masses()
    cumulative = [[], []]
    for a, mass in zip(smooth, sigma):
        power = a & -a
        odd = mass/(2-F(1, power))
        cumulative[0].append(odd/16)
        cumulative[1].append(odd*F(3, 8)*max(0, F(1, 8)-F(1, power)))
    exact = [row.copy() for row in cumulative]
    smooth_totals, residual_totals = [0, 0], [0, 0]
    powers = [1]
    while powers[-1] < 3**ORDER_CUTOFF:
        powers.append(powers[-1]*(PRIME_CUTOFF+1))
    cube = 1
    for n in range(1, ORDER_CUTOFF+1):
        cube *= 3
        tail, rem = divmod(cube-1, smooth[n])
        assert not rem
        k = bisect_right(powers, tail)-1
        assert 0 <= k < PRIME_CUTOFF
        residual_factor = F(k, n*(PRIME_CUTOFF-k))
        for j in range(2):
            value = exact[j][n]
            assert value >= 0
            smooth_totals[j] += ceil_scaled(value/n)
            residual_totals[j] += ceil_scaled(cumulative[j][n]*residual_factor)
            for multiple in range(2*n, ORDER_CUTOFF+1, n):
                exact[j][multiple] -= value
    for n in range(1, 9):
        limit = 3**n-1
        direct = [F(0), F(0)]
        for m in range(1, limit+1):
            if limit % m == 0 and len(cycle(3, m)) == n:
                d, _, _ = valuations(m)
                w = divisor_weight(m, d)
                direct[d >= 4] += w
        assert [row[n] for row in exact] == direct
    high = F(3773, 122880)
    return tuple(F(smooth_totals[j]+residual_totals[j], SCALE)+high*factor
                 for j, factor in enumerate((F(4096, 131071), F(3, 128))))



def recheck_envelopes():
    prefix = {key: F(0) for key in product((0, 4), (0, 2))}
    for m in range(1, MODULUS_CUTOFF+1):
        b,i,_ = valuations(m)
        a = divisor_weight(m,b)
        if a and i != 1:
            prefix[min(b,4), min(i,2)] += a/len(cycle(3,m//3**i))
    full = dict(zip((0,4),order_upper()))
    for (b,i), mass in prefix.items():
        upper = full[b]/(6 if i else 1)-mass
        assert 0 < upper <= TAIL_ENVELOPES[b,i]
