#!/usr/bin/env python3
"""Exact replay for the A303656 represented-residue Cauchy–Schwarz bound."""

from collections import Counter
from fractions import Fraction as F
from math import floor, isqrt


MOMENT_UPPER = F(184361195934, 10**12)
HOT = frozenset((3, 6, 9, 12))


def exponent_labels(limit):
    c, p = 0, 1
    while p + 1 <= limit:
        d, q = 0, 1
        while p + q <= limit:
            yield (c, d), p + q
            d, q = d + 1, 5*q
        c, p = c + 1, 3*p


def disk_points(bound):
    if bound < 0:
        return
    for b in range(isqrt(bound) + 1):
        for a in range(min(b, isqrt(bound-b*b)) + 1):
            yield a, b


def exact_class_first(window, modulus, residue, labels):
    first = 0
    for _, s in labels:
        for sign, upper in ((1, floor(2*window)), (-1, floor(window))):
            first += sign*sum(
                (a*a+b*b+s) % modulus == residue for a,b in disk_points(upper-s)
            )
    return first


def norm_table(limit):
    counts = [0]*(limit+1)
    for a,b in disk_points(limit):
        counts[a*a+b*b] += 1
    return counts


def cycle(base, modulus):
    seen = {}
    r = 1 % modulus
    while r not in seen:
        seen[r] = len(seen)
        r = base*r % modulus
    return list(seen)[seen[r]:]


def first_proportions(modulus):
    powers = [cycle(base, modulus) for base in (3,5)]
    shifts = [(a+b)%modulus for a in powers[0] for b in powers[1]]
    norms = [0]*modulus
    for a in range(modulus):
        for b in range(modulus):
            norms[(a*a+b*b) % modulus] += 1
    return [F(sum(norms[(r-s) % modulus] for s in shifts), len(shifts)*modulus**2)
            for r in range(modulus)]


def sigma_odd(gap):
    while not gap % 2:
        gap //= 2
    return sum(F(1,d) for d in range(1,gap+1) if gap%d == 0)


def gap_factor(gap):
    odd = gap
    while not odd % 2:
        odd //= 2
    twopart = gap//odd
    return F(abs(2*twopart-3), 8*twopart)*sigma_odd(odd)


def finite_controls(window, modulus):
    lower, upper = floor(window), floor(2*window)
    labels = list(exponent_labels(upper))
    shifts = [s for _,s in labels]
    duplicate = [label for label,s in labels if s == 28]
    assert duplicate == [(1,2),(3,0)]
    norms = norm_table(upper)

    def r(k):
        return norms[k] if k >= 0 else 0

    def witnesses(n, active=shifts):
        return sum(r(n-s) for s in active)

    total_first = [0]*modulus
    total_second = [0]*modulus
    capacity = [0]*modulus
    support = [0]*modulus
    for n in range(lower+1,upper+1):
        count = witnesses(n)
        total_first[n%modulus] += count
        total_second[n%modulus] += count*count
        capacity[n%modulus] += 1
        support[n%modulus] += bool(count)
    assert capacity == [floor((2*window-i)/modulus)-floor((window-i)/modulus) for i in range(modulus)]
    assert total_first == [exact_class_first(window,modulus,i,labels) for i in range(modulus)]
    assert sum(capacity) == upper-lower 

    # Exercise both exact label copies at the zero-norm atom.
    assert r(28-28) == 1 and sum(r(28-s) for s in shifts if s == 28) == 2
    # Exact dyadic map on all signed-radius inputs here, in the canonical wedge.
    for n in range(upper//2+1):
        assert r(2*n) == r(n)
    even_square = sum(witnesses(n)**2 for n in range(lower+1,upper+1) if n%2 == 0)
    scaled_square = sum(sum(r(k-s//2) for s in shifts)**2
                        for k in range(floor(window/2)+1,floor(window)+1))
    assert even_square == scaled_square
    for residue in (1,3):
        active = [s for s in shifts if s%4 == residue-1]
        difference = sum(witnesses(n,active)**2 for n in range(lower+1,upper+1))
        difference -= sum(sum(r(k-s//2) for s in active)**2
                          for k in range(floor(window/2)+1,floor(window)+1))
        assert difference == sum(witnesses(n)**2 for n in range(lower+1,upper+1)
                                 if n%4 == residue)

    budget = sum(total_second)
    lower_seconds = [F(f*f,d) if d else F(0) for f,d in zip(total_first,capacity)]
    for i in range(modulus):
        conditional_upper = budget-sum(l for j,l in enumerate(lower_seconds) if j != i)
        assert total_second[i] <= conditional_upper
        if total_second[i]:
            assert F(total_first[i]**2,total_second[i]) <= support[i]
    print(f"X={window} m={modulus} integer window=({lower},{upper}] "
          f"labels={len(labels)} repeats28={duplicate}")
    print(f"integer capacity={sum(capacity)}, occupied classes={sum(bool(d) for d in capacity)}, "
          f"first={sum(total_first)}, second={budget}, even second={even_square}")


def fixed(n):
    scale = 10**12
    lo, rem = divmod(n.numerator*scale,n.denominator)
    hi = lo + bool(rem)
    return f"[{lo//scale}.{lo%scale:012d}, {hi//scale}.{hi%scale:012d}]"



def analytic_proportions_60():
    result = []
    rho4 = (F(1,4), F(1,2), F(1,4), F(0))
    for n in range(60):
        a3 = F(4,9) if n%3 == 0 else F(5,18)
        a5_even = F(4,25) + F(1,10)*(n%5 in (1,4))
        a5_odd = F(4,25) + F(1,10)*(n%5 in (2,3))
        joint = (rho4[(n-2)%4]*a5_even + rho4[n%4]*a5_odd)/2
        result.append(a3*joint)
    return result


def optimal_bound(proportions, hot, lower_mu_sq, upper_mu_sq):
    modulus = len(proportions)
    capacity = F(len(hot),modulus)
    cold = set(range(modulus)) - set(hot)
    cold_mass = sum(proportions[i] for i in cold)
    energy_floor = modulus*sum(proportions[i]**2 for i in hot)
    max_cold = max(proportions[i] for i in cold)
    min_hot = min(proportions[i] for i in hot)
    assert MOMENT_UPPER > upper_mu_sq*(energy_floor + modulus*max_cold*cold_mass)
    assert MOMENT_UPPER < lower_mu_sq*(energy_floor + modulus*min_hot*cold_mass)

    def value(mu_sq):
        return capacity + mu_sq*cold_mass**2/(MOMENT_UPPER-mu_sq*energy_floor)

    return value(lower_mu_sq), value(upper_mu_sq), capacity, cold_mass, energy_floor


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact replay executes")
    finite_controls(F(107,4),15)
    finite_controls(F(107,4),60)
    finite_controls(F(67),60)
    for h in range(2,257,2):
        assert gap_factor(h)-gap_factor(h//2)/2 == (sigma_odd(h)/8 if h%4 == 0 else 0)

    proportions = first_proportions(15)
    assert proportions == [
        (F(4,9) if i%3 == 0 else F(5,18)) * (F(4,25) if i%5 == 0 else F(21,100))
        for i in range(15)
    ]
    assert set(i for i,p in enumerate(proportions) if p == max(proportions)) == HOT
    assert first_proportions(9) == [
        F(4,27) if i%3 == 0 else F(5,54) for i in range(9)
    ]
    assert all(p == F(1,8) for p in first_proportions(8))

    pi_low = 4*sum(F((-1)**k, (2*k+1)*d**(2*k+1)) for d in (2,3) for k in range(12))
    pi_high = pi_low + 4*sum(F(1,25*d**25) for d in (2,3))
    mu_sq_low, mu_sq_high = (pi_low/8)**2, (pi_high/8)**2
    lo15, hi15, _, cold15, _ = optimal_bound(proportions, HOT, mu_sq_low, mu_sq_high)
    assert cold15 == F(47,75)
    assert F(85033401,10**8) < lo15 < hi15 < F(85033402,10**8)
    assert lo15 > mu_sq_high/MOMENT_UPPER
    mod3 = F(1,3) + mu_sq_low*F(25,81)/(MOMENT_UPPER-mu_sq_low*F(16,27))
    assert lo15 > mod3 > F(84525562,10**8)

    p60 = analytic_proportions_60()
    assert p60 == first_proportions(60)
    assert Counter(p60) == {
        F(1,90): 16, F(7,480): 16, F(4,225): 8,
        F(7,300): 8, F(13,720): 8, F(13,450): 4,
    }
    hot60 = {i for i,f in enumerate(p60) if f >= F(4,225)}
    lo60, hi60, cap60, cold60, floor60 = optimal_bound(p60, hot60, mu_sq_low, mu_sq_high)
    assert (cap60,cold60,floor60) == (F(7,15),F(37,90),F(4157,5400))
    assert F(86370224,10**8) < lo60 < hi60 < F(86370226,10**8)

    print("mod 15 first proportions=" + ",".join(map(str,proportions)))
    print(f"mod 15 constrained classes={sorted(HOT)} capacity=4/15 first-moment mass=28/75")
    print("mod 60 first profile value:multiplicity=" +
          ",".join(f"{f}:{n}" for f,n in sorted(Counter(p60).items())))
    print(f"mod 60 constrained capacity={cap60}, remaining first-moment mass={cold60}, "
          f"mandatory second-moment coefficient={floor60}")
    print("mod 3 support lower certificate " + fixed(mod3))
    print("mod 15 support lower certificate " + fixed(lo15))
    print("mod 60 support lower certificate " + fixed(lo60))
    print("mod 60 support certificate exceeds 86.370224%")
    print("PASS endpoints, repeated labels, exact parity reductions, and conditional capacity inequalities")


if __name__ == "__main__":
    main()
