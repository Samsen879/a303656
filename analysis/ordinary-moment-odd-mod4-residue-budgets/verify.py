#!/usr/bin/env python3
"""Exact subdivision of the odd A303656 moment budget into mod-4 classes."""

from collections import Counter
from fractions import Fraction as F
from math import floor, isqrt
from struct import iter_unpack

from parity_input import (
    EVEN_CAP,
    MODULUS_CUTOFF,
    ODD_CAP,
    TOTAL_CAP,
    cycle,
    local_prefix,
    order_envelopes,
    residue_profile,
)


def odd_class_collisions(modulus):
    assert modulus % 8 == 4
    left, right = cycle(3, modulus), cycle(5, modulus)

    def pack(residues):
        polynomial = bytearray(2*modulus)
        for r in residues:
            polynomial[2*r] = 1
        return int.from_bytes(polynomial, "little")

    assert min(len(left),len(right)) < 2**16
    product = pack(left)*pack(right)
    unfold = [a for a, in iter_unpack("<H",product.to_bytes(4*modulus,"little"))]
    counts = [unfold[r]+unfold[r+modulus] for r in range(modulus)]
    normalizer = len(left)*len(right)
    assert 2*sum(counts[0::4]) == 2*sum(counts[2::4]) == normalizer
    assert all(v == 0 for v in counts[1::2])
    # Raw masses, normalized by all labels rather than the selected half.
    return tuple(F(sum(v*v for v in counts[r::4]),normalizer**2) for r in (0,2))


def odd_prefix():
    odd1 = odd3 = F(0)
    for q in range(4,MODULUS_CUTOFF+1,8):
        k1,k3 = odd_class_collisions(q)
        if q <= 100:
            actual = Counter((x+y)%q for x in cycle(3,q) for y in cycle(5,q))
            check = tuple(F(sum(n*n for r,n in actual.items() if r%4==j),sum(actual.values())**2)
                          for j in (0,2))
            assert (k1,k3) == check
        odd1 += k1/(2*q)
        odd3 += k3/(2*q)
    k1,k3 = odd_class_collisions(164)
    assert (k1-k3)/(2*164) == F(3,2099200)
    return odd1,odd3


def parity_caps():
    lower1,lower3 = odd_prefix()
    even,odd,deferred,total,prefix_envelope = local_prefix()
    whole = order_envelopes()
    tails = [g-s for g,s in zip(whole,prefix_envelope)]
    assert all(t > 0 for t in tails)
    assert lower1+lower3 == odd
    assert total+tails[2] < TOTAL_CAP
    assert even+F(3,64)*deferred+tails[0] < EVEN_CAP
    assert odd+tails[1] < ODD_CAP

    delta = lower1-lower3
    cap1,cap3 = (ODD_CAP+delta)/2,(ODD_CAP-delta)/2
    assert F(3196478094,10**15) < delta < F(3196478095,10**15)
    assert lower1+tails[1]/2 < cap1 and lower3+tails[1]/2 < cap3
    assert cap1+cap3 == ODD_CAP
    cap_even = TOTAL_CAP-ODD_CAP
    assert even+deferred/32 < cap_even < EVEN_CAP

    print_enclosure("odd global tail upper",tails[1])
    print_enclosure("class 1 lower certificate",lower1)
    print_enclosure("class 3 lower certificate",lower3)
    print_enclosure("odd prefix difference",delta)
    print_enclosure("allocated even budget",cap_even)
    print_enclosure("class 1 upper budget",cap1)
    print_enclosure("class 3 upper budget",cap3)
    return cap_even,cap1,cap3,delta


def mu_squared_bounds():
    lo = 4*sum(F((-1)**k,(2*k+1)*d**(2*k+1)) for d in (2,3) for k in range(24))
    hi = lo + 4*sum(F(1,49*d**49) for d in (2,3))
    return (lo/8)**2,(hi/8)**2


def allocate(caps):
    f = residue_profile()
    mu_lo,mu_hi = mu_squared_bounds()
    groups = (
        [f[i] for i in range(0,60,2)],
        [f[i] for i in range(1,60,4)],
        [f[i] for i in range(3,60,4)],
    )
    assert sorted(groups[1]) == sorted(groups[2])
    thresholds = F(7,300),F(4,225),F(4,225)
    data, slopes = [], []
    for group,threshold,cap in zip(groups,thresholds,caps[:3]):
        large = [w for w in group if w >= threshold]
        small = [w for w in group if w < threshold]
        b = sum(small)
        k = 60*sum(w*w for w in large)
        lo,hi = (cap/mu_hi-k)/b,(cap/mu_lo-k)/b
        assert 60*max(small) < lo <= hi < 60*min(large)
        data.append((len(large),b,k,cap))
        slopes.append((lo,hi))
    assert [row[:3] for row in data] == [
        (8,F(47,150),F(98,375)),
        (9,F(1,15),F(847,3600)),
        (9,F(1,15),F(847,3600)),
    ]
    assert max(slopes[1][1],slopes[2][1]) < slopes[0][0]
    assert slopes[2][1] < slopes[1][0]

    def new(mu_sq):
        return sum(F(n,60)+mu_sq*b*b/(cap-mu_sq*k) for n,b,k,cap in data)

    def old(mu_sq):
        n,b,k,cap = data[0]
        return F(26,60)+mu_sq*b*b/(cap-mu_sq*k)+mu_sq*F(2,15)**2/(ODD_CAP-mu_sq*F(847,1800))

    delta = caps[3]

    def gain(mu_sq):
        residual = ODD_CAP-mu_sq*F(847,1800)
        assert residual > delta
        return mu_sq*F(2,15)**2*delta**2/(residual*(residual**2-delta**2))

    assert all(new(mu_sq)-old(mu_sq) == gain(mu_sq) for mu_sq in (mu_lo,mu_hi))
    assert new(mu_lo) > old(mu_hi)
    assert gain(mu_lo) > F(3644,10**12)
    assert F(86476316661,10**11) < new(mu_lo) <= new(mu_hi) < F(86476316662,10**11)
    for i,(n,b,k,_) in enumerate(data):
        print(f"group={('even','1 mod 4','3 mod 4')[i]} active={n} cold mass={b} mandatory coefficient={k}")
        print_enclosure("scaled slope lower",slopes[i][0])
        print_enclosure("scaled slope upper",slopes[i][1])
    print_enclosure("previous certificate using the same total and odd caps",old(mu_lo))
    print_enclosure("certified gain from the odd subdivision alone",gain(mu_lo))
    print_enclosure("subdivided support lower certificate",new(mu_lo))


def finite_controls():
    x = F(107,4)
    lo,hi = floor(x),floor(2*x)
    labels = [(c,d,3**c+5**d) for c in range(5) for d in range(4) if 3**c+5**d <= hi]
    r = Counter(a*a+b*b for b in range(isqrt(hi)+1) for a in range(b+1) if a*a+b*b <= hi)
    shifts = [s for _,_,s in labels]
    assert [(c,d) for c,d,s in labels if s==28] == [(1,2),(3,0)]
    assert sum(r[29-s] for _,_,s in labels if s==28) == 2
    assert sum(r[14-s//2] for _,_,s in labels if s==28) == 2
    assert all(r[2*k] == r[k] for k in range(hi//2+1))
    odds = []
    for j in (1,3):
        active = [s for c,_,s in labels if c%2 == (j==1)]
        assert active == [s for s in shifts if s%4 == j-1]
        full = sum(sum(r[n-s] for s in active)**2 for n in range(lo+1,hi+1))
        half = sum(sum(r[k-s//2] for s in active)**2
                   for k in range(floor(x/2)+1,floor(x)+1))
        observed = sum(sum(r[n-s] for s in shifts)**2
                       for n in range(lo+1,hi+1) if n%4==j)
        assert full-half == observed
        odds.append(observed)
        print(f"X={x} physical interval=({lo},{hi}] n mod 4={j} full={full} half={half} odd={observed}")
    assert odds == [167,201] and sum(odds) == 368
    print("both shift-28 labels retained at odd n=29 and even n=28")


def print_enclosure(name,value):
    scale = 10**16
    n,remainder = divmod(value.numerator*scale,value.denominator)
    def decimal(k):
        return f"{k//scale}.{k%scale:016d}"
    print(f"{name} [{decimal(n)}, {decimal(n+bool(remainder))}]")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact replay executes")
    finite_controls()
    allocate(parity_caps())
    print("support lower certificate exceeds 86.476316661%")
    print("PASS exact odd projections, directed tails, and sharp constrained allocation")


if __name__ == "__main__":
    main()
