"""Exact periodic discrepancy and geometric tail bounds for offset-grid panels."""

from dataclasses import dataclass
from fractions import Fraction
from math import gcd, lcm, prod


@dataclass(frozen=True)
class Cutoff:
    prime: int
    order: int
    roots: int
    pairs: int

    def __post_init__(self):
        if (self.prime < 3 or self.prime % 2 == 0 or self.order < 1
                or gcd(self.prime, self.order) != 1
                or not 0 <= self.roots <= self.order or self.pairs < 0):
            raise ValueError("invalid clock cutoff")

    @property
    def period(self):
        return self.order*self.prime**(2*self.pairs-1) if self.pairs else 1

    @property
    def tail_period(self):
        return self.order*self.prime**(2*self.pairs)

    @property
    def limiting_odd_tail(self):
        return Fraction(self.roots*self.prime, self.tail_period*(self.prime+1))

    def finite_tail(self, length):
        return Fraction(self.roots*ceil_div(length, self.tail_period), length)


def ceil_div(n, d):
    return (n+d-1)//d


def periodic_discrepancy(period, rows, columns):
    """Exact TV distance of a translated rectangle modulo period from uniform."""
    if min(period, rows, columns) < 1:
        raise ValueError("period and side lengths must be positive")
    a, r = divmod(rows, period)
    b, s = divmod(columns, period)
    j_counts = ((a, period-r), (a+1, r))
    n_counts = ((b, period-s), (b+1, s))
    area, square = rows*columns, period*period
    distance_twice = sum(j_mult*n_mult*abs(j_visits*n_visits*square-area)
                         for j_visits, j_mult in j_counts
                         for n_visits, n_mult in n_counts)
    return Fraction(distance_twice, 2*area*square)


def tiling_discrepancy(period, rows, columns):
    """Upper bound from the fraction outside complete square period blocks."""
    return 1-Fraction((rows-rows % period)*(columns-columns % period), rows*columns)


@dataclass(frozen=True)
class ErrorBudget:
    period: int
    discrepancy: Fraction
    finite_tail: Fraction
    limiting_tail: Fraction

    @property
    def finite_minus_limit(self):
        return (-min(1, self.discrepancy+self.limiting_tail),
                min(1, self.discrepancy+self.finite_tail))

    def transport(self, interval):
        """Turn a cutoff-cell bracket into full limit and finite brackets."""
        lower, upper = interval
        if not 0 <= lower <= upper <= 1:
            raise ValueError("invalid cutoff bracket")
        return ((lower, min(1, upper+self.limiting_tail)),
                (max(0, lower-self.discrepancy),
                 min(1, upper+self.discrepancy+self.finite_tail)))


def error_budget(rigid_period, clocks, rows, columns):
    if rigid_period < 1:
        raise ValueError("the rigid period must be positive")
    clocks = tuple(clocks)
    if len({clock.prime for clock in clocks}) != len(clocks):
        raise ValueError("clock primes must be distinct")
    period = lcm(rigid_period, *(clock.period for clock in clocks))
    discrepancy = periodic_discrepancy(period, rows, columns)
    finite_tail = min(1, sum(clock.finite_tail(columns) for clock in clocks))
    limiting_tail = min(1, sum(clock.limiting_odd_tail for clock in clocks))
    return ErrorBudget(period, discrepancy, finite_tail, limiting_tail)


def ceil_log2(value):
    return (value-1).bit_length()


def schedule_constant(rigid_period, anchors):
    return lcm(rigid_period, *(order for _, order, _ in anchors))*prod(
        p for p, _, _ in anchors
    )


def schedule_height(rigid_period, anchors, rows, columns):
    """Largest integer Y with the prescribed binary log-period budget."""
    if min(rigid_period, rows, columns) < 1:
        raise ValueError("period and side lengths must be positive")
    anchors = tuple(anchors)
    budget = (min(rows, columns).bit_length()-1)//2
    offset = ceil_log2(schedule_constant(rigid_period, anchors))

    def cost(y):
        return offset+(6*y+4*len(anchors))*ceil_log2(y+1)

    lo, hi = 2, budget+2
    if cost(lo) > budget:
        raise ValueError("rectangle is below the declared schedule threshold")
    while hi-lo > 1:
        middle = (lo+hi)//2
        if cost(middle) <= budget:
            lo = middle
        else:
            hi = middle
    return lo


def scheduled_cutoffs(rigid_period, anchors, additional, rows, columns):
    """Select depths for a supplied list of certified admissible extra clocks."""
    anchors, additional = tuple(anchors), tuple(additional)
    height = schedule_height(rigid_period, anchors, rows, columns)
    primes = [p for p, _, _ in (*anchors, *additional)]
    if (len(primes) != len(set(primes)) or any(p > height for p, _, _ in additional)
            or any(order > p+1 or roots > 8 for p, order, roots in (*anchors, *additional))):
        raise ValueError("clock list violates the schedule envelope")
    cutoffs = []
    for p, order, roots in (*anchors, *additional):
        pairs, power = 1, p*p
        while power < height**4:
            pairs += 1
            power *= p*p
        cutoffs.append(Cutoff(p, order, roots, pairs))
    return height, tuple(cutoffs)


def occurrences(residue, modulus, start, length):
    """Number of integers in the half-open interval in one residue class."""
    return (start+length-1-residue)//modulus-(start-1-residue)//modulus
