"""Existing exact order-envelope arithmetic shared by the parity bounds."""

from bisect import bisect_right
from fractions import Fraction as F
from math import isqrt

MODULUS_CUTOFF = 4096

ORDER_CUTOFF = 16384

SMOOTH_CUTOFF = 177147

ROUNDING = 10**24

def cycle(base, modulus):
    visited = {}
    r = 1 % modulus
    while r not in visited:
        visited[r] = len(visited)
        r = base*r % modulus
    return list(visited)[visited[r]:]

def weights(q):
    # The first entry is the positive envelope for the even paired tail.
    if q % 2:
        return F(3,64), F(0), F(1,16)
    if q % 8 == 4:
        return F(0), F(1,2), F(3,8)
    if q % 8 == 0:
        return F(3,8), F(0), F(3,8)
    return F(0), F(0), F(0)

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
