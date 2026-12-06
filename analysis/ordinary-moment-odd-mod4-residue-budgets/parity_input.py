#!/usr/bin/env python3
"""Exact even/odd moment budgets and mod-60 support allocation for A303656."""

from bisect import bisect_right
from collections import Counter
from fractions import Fraction as F
from math import floor, isqrt
from struct import iter_unpack


MODULUS_CUTOFF = 4096
ORDER_CUTOFF = 16384
SMOOTH_CUTOFF = 177147
ROUNDING = 10**24
TOTAL_CAP = F(184361195934, 10**12)
ODD_CAP = F(92299749332, 10**12)
EVEN_CAP = F(92701431602, 10**12)


def cycle(base, modulus):
    visited = {}
    r = 1 % modulus
    while r not in visited:
        visited[r] = len(visited)
        r = base*r % modulus
    return list(visited)[visited[r]:]


def collision(modulus):
    a, b = cycle(3, modulus), cycle(5, modulus)

    def pack(residues):
        digits = bytearray(2*modulus)
        for r in residues:
            digits[2*r] = 1
        return int.from_bytes(digits, "little")

    assert min(len(a), len(b)) < 2**16
    packed = pack(a)*pack(b)
    unfolded = [c for c, in iter_unpack("<H", packed.to_bytes(4*modulus, "little"))]
    folded = [unfolded[r]+unfolded[r+modulus] for r in range(modulus)]
    assert sum(folded) == len(a)*len(b)
    return F(sum(v*v for v in folded), sum(folded)**2)


def weights(q):
    # The first entry is the positive envelope for the even paired tail.
    if q % 2:
        return F(3,64), F(0), F(1,16)
    if q % 8 == 4:
        return F(0), F(1,2), F(3,8)
    if q % 8 == 0:
        return F(3,8), F(0), F(3,8)
    return F(0), F(0), F(0)


def local_prefix():
    cutoff = MODULUS_CUTOFF
    kappa = [F(0)]*(cutoff+1)
    envelope = [F(0)]*3
    total = F(0)
    for q in range(1,cutoff+1):
        row = weights(q)
        if not any(row):
            continue
        u = q
        while u % 3 == 0:
            u //= 3
        factor = F(1,q*len(cycle(3,u)))
        for i in range(3):
            envelope[i] += row[i]*factor
        kappa[q] = collision(q)
        assert kappa[q] <= q*factor
        total += row[2]*kappa[q]/q

    even = odd = deferred = F(0)
    for d in range(1,cutoff//4+1,2):
        assert kappa[d]/2 <= kappa[4*d] <= kappa[d]
        even += (kappa[d]/16-kappa[4*d]/32)/d
        odd += kappa[4*d]/(8*d)
    even += sum(F(3,8*q)*kappa[q] for q in range(8,cutoff+1,8))
    deferred += sum(kappa[d]/d for d in range(cutoff//4+1,cutoff+1,2))
    assert even+odd+deferred/16 == total
    return even, odd, deferred, total, envelope


def prime_sieve():
    least = list(range(SMOOTH_CUTOFF+1))
    for p in range(2,isqrt(SMOOTH_CUTOFF)+1):
        if least[p] == p:
            for k in range(p*p,SMOOTH_CUTOFF+1,p):
                if least[k] == k:
                    least[k] = p
    return least


def prime_order(p, least):
    order = remaining = p-1
    while remaining > 1:
        prime = least[remaining]
        while remaining % prime == 0:
            remaining //= prime
        while order % prime == 0 and pow(3,order//prime,p) == 1:
            order //= prime
    return order


def smooth_parts():
    least = prime_sieve()
    products = [1]*(ORDER_CUTOFF+1)
    odd_sigma = [F(1)]*(ORDER_CUTOFF+1)
    for n in range(1,ORDER_CUTOFF+1):
        products[n] = 2 if n % 2 else 4*(n & -n)
    for p in range(5,SMOOTH_CUTOFF+1):
        if least[p] != p:
            continue
        order = prime_order(p,least)
        if order > ORDER_CUTOFF:
            continue
        initial = p
        while pow(3,order,initial*p) == 1:
            initial *= p
        for n in range(order,ORDER_CUTOFF+1,order):
            pp, quotient = initial, n//order
            while quotient % p == 0:
                pp *= p
                quotient //= p
            products[n] *= pp
            odd_sigma[n] *= F(p*pp-1,(p-1)*pp)
    return products, odd_sigma


def twopart_mass(e):
    return tuple(sum(weights(2**j)[i]/2**j for j in range(e+1)) for i in range(3))


def upward(r):
    return -((-r.numerator*ROUNDING)//r.denominator)


def order_envelopes():
    smooth, odd_sigma = smooth_parts()
    # A_n contains exactly the prime powers <= the smooth-prime cutoff.
    masses = [[F(0)]*(ORDER_CUTOFF+1) for _ in range(3)]
    two_cache = [twopart_mass(e) for e in range(2+ORDER_CUTOFF.bit_length())]
    for n in range(1,ORDER_CUTOFF+1):
        e = (smooth[n]&-smooth[n]).bit_length()-1
        for i,value in enumerate(two_cache[e]):
            masses[i][n] = odd_sigma[n]*value
    exact = [row.copy() for row in masses]
    smooth_upper, residual_upper = [0]*3, [0]*3
    powers = [1]
    while powers[-1] < 3**ORDER_CUTOFF:
        powers.append(powers[-1]*(SMOOTH_CUTOFF+1))
    power3 = 1
    for n in range(1,ORDER_CUTOFF+1):
        power3 *= 3
        residual, remainder = divmod(power3-1,smooth[n])
        assert not remainder
        k = bisect_right(powers,residual)-1
        assert 0 <= k < SMOOTH_CUTOFF
        factor = F(k,n*(SMOOTH_CUTOFF-k))
        for i in range(3):
            mass = exact[i][n]
            assert mass >= 0
            smooth_upper[i] += upward(mass/n)
            residual_upper[i] += upward(masses[i][n]*factor)
            for multiple in range(2*n,ORDER_CUTOFF+1,n):
                exact[i][multiple] -= mass

    for n in range(1,9):
        small = 3**n-1
        direct = [F(0)]*3
        for d in range(1,small+1):
            if small % d == 0 and len(cycle(3,d)) == n:
                for i,w in enumerate(weights(d)):
                    direct[i] += w/d
        assert [row[n] for row in exact] == direct

    exponent = ORDER_CUTOFF.bit_length()-1
    assert ORDER_CUTOFF == 2**exponent >= 16
    high = F(77,24*ORDER_CUTOFF)*(14+F(21,5)*(2*exponent+6))
    assert high == F(3773,122880)
    # Every B_V in the high-order blocks has v2 at least V >= 16.
    ratios = (F(9,128), F(8192,131071), F(1,8))
    for e in range(16,36):
        assert all(a <= (2-F(1,2**e))*b for a,b in zip(twopart_mass(e),ratios))
    return [
        F(3,2)*(F(smooth_upper[i]+residual_upper[i],ROUNDING)+high*ratios[i])
        for i in range(3)
    ]


def residue_profile():
    m = 60
    rho = [0]*m
    for x in range(m):
        for y in range(m):
            rho[(x*x+y*y)%m] += 1
    shifts = [(a+b)%m for a in cycle(3,m) for b in cycle(5,m)]
    norm_profile = [F(sum(rho[(r-s)%m] for s in shifts),m*m*len(shifts)) for r in range(m)]
    exact = []
    norm4 = (F(1,4),F(1,2),F(1,4),F(0))
    for r in range(m):
        mod3 = F(4,9) if r%3==0 else F(5,18)
        e = F(4,25)+F(1,10)*(r%5 in (1,4))
        o = F(4,25)+F(1,10)*(r%5 in (2,3))
        exact.append(mod3*(norm4[(r-2)%4]*e+norm4[r%4]*o)/2)
    assert norm_profile == exact
    return exact


def pi_bounds():
    lower = 4*sum(F((-1)**k,(2*k+1)*d**(2*k+1)) for d in (2,3) for k in range(12))
    upper = lower + 4*sum(F(1,25*d**25) for d in (2,3))
    return (lower/8)**2, (upper/8)**2


def choose_allocation():
    f = residue_profile()
    lower, upper = pi_bounds()
    effective_caps = (TOTAL_CAP-ODD_CAP,ODD_CAP)
    assert effective_caps[0] < EVEN_CAP
    data = []
    for parity,budget in enumerate(effective_caps):
        subgroup = [f[r] for r in range(parity,60,2)]
        threshold = F(7,300) if parity == 0 else F(4,225)
        large = [v for v in subgroup if v >= threshold]
        small = [v for v in subgroup if v < threshold]
        b, k = sum(small), 60*sum(v*v for v in large)
        slope_lo, slope_hi = (budget/upper-k)/b, (budget/lower-k)/b
        assert 60*max(small) < slope_lo <= slope_hi < 60*min(large)
        data.append((len(large),b,k,budget,slope_lo,slope_hi))
    assert [d[:3] for d in data] == [(8,F(47,150),F(98,375)),(18,F(2,15),F(847,1800))]
    assert data[1][5] < data[0][4]

    def value(mu_sq):
        return sum(F(n,60) + mu_sq*b*b/(budget-mu_sq*k)
                   for n,b,k,budget,_,_ in data)

    bound_low, bound_high = value(lower), value(upper)
    old = F(7,15)+upper*F(37,90)**2/(TOTAL_CAP-upper*F(4157,5400))
    assert F(86476316,10**8) < bound_low < bound_high < F(86476317,10**8)
    assert bound_low > old
    for p,(n,b,k,u,lo,hi) in enumerate(data):
        print(f"parity={p} active classes={n} cold mass={b} mandatory coefficient={k}")
        print_interval(f"parity {p} allocated energy cap",u)
        print_interval(f"parity {p} scaled slope lower",lo)
        print_interval(f"parity {p} scaled slope upper",hi)
    print_interval("resolved support lower certificate",bound_low)


def finite_controls():
    window = F(107,4)
    lower, upper = floor(window), floor(2*window)
    labels = [(c,d,3**c+5**d) for c in range(5) for d in range(4) if 3**c+5**d <= upper]
    assert [(c,d) for c,d,s in labels if s==28] == [(1,2),(3,0)]
    norm = [0]*(upper+1)
    for b in range(isqrt(upper)+1):
        for a in range(b+1):
            if a*a+b*b <= upper:
                norm[a*a+b*b] += 1

    def r(k):
        return norm[k] if k >= 0 else 0

    assert r(0) == 1 and sum(r(28-s) for _,_,s in labels if s==28)==2
    for k in range(upper//2+1):
        assert r(2*k) == r(k)
    total = [0,0]
    for n in range(lower+1,upper+1):
        total[n%2] += sum(r(n-s) for _,_,s in labels)**2
    half = sum(sum(r(k-s//2) for _,_,s in labels)**2
               for k in range(floor(window/2)+1,floor(window)+1))
    assert total == [469,368] and half == total[0]
    assert floor(window)-floor(window/2) == sum(n%2==0 for n in range(lower+1,upper+1))
    for q in range(1,35):
        direct = Counter((a+b)%q for a in cycle(3,q) for b in cycle(5,q))
        assert collision(q) == F(sum(v*v for v in direct.values()),sum(direct.values())**2)
    print(f"X={window} physical window=({lower},{upper}] even squared={half} odd squared={total[1]}")
    print("shift 28 contributes two labelled zero-norm atoms")


def print_interval(name,rational):
    scale=10**12
    lo,rem=divmod(rational.numerator*scale,rational.denominator)
    hi=lo+bool(rem)
    print(f"{name} [{lo//scale}.{lo%scale:012d}, {hi//scale}.{hi%scale:012d}]")


def main():
    if not __debug__:
        raise SystemExit("Run without -O so the exact replay executes")
    finite_controls()
    e, o, deferred, total, finite = local_prefix()
    whole = order_envelopes()
    tails = [a-b for a,b in zip(whole,finite)]
    assert all(z > 0 for z in tails)
    lower_e = e+deferred/32
    upper_e = e+F(3,64)*deferred+tails[0]
    upper_o = o+tails[1]
    assert upper_e < EVEN_CAP and upper_o < ODD_CAP and total+tails[2] < TOTAL_CAP
    print_interval("even lower certificate",lower_e)
    print_interval("even upper certificate",upper_e)
    print_interval("half-shift energy lower certificate",2*lower_e)
    print_interval("half-shift energy upper certificate",2*upper_e)
    print_interval("odd lower certificate",o)
    print_interval("odd upper certificate",upper_o)
    print_interval("total upper certificate",total+tails[2])
    choose_allocation()
    print("support lower certificate exceeds 86.476316%")
    print("PASS residue profiles, physical endpoints, labelled half-shifts, order tails and allocation")


if __name__ == "__main__":
    main()
