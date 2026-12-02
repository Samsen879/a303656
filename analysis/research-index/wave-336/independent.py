"""Independent exact arithmetic controls for the audited transfer and Lean statements."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import floor, gcd, isqrt


def phase_fibers():
    for q, expected in (
        (8, (2, 2, 1, 2, 2)),
        (13, (3, 4, 2, 7, 5)),
        (533, (24, 20, 5, 51, 58)),
    ):
        u, v = (next(j for j in range(1, q) if pow(b, j, q) == 1) for b in (3, 5))
        addresses = [[(pow(3, i, q) + pow(5, j, q)) % q for j in range(v)] for i in range(u)]
        hits = Counter(a for row in addresses for a in row)
        costs = [[hits[a] for a in row] for row in addresses]
        f, r, s = max(hits.values()), max(map(sum, costs)), max(map(sum, zip(*costs)))
        assert (u, v, f, r, s) == expected
        if q != 8:
            assert r * (F(1, v) + F(1, 64)) ** 2 < F(f, v)
            assert s * (F(1, u) + F(1, 64)) ** 2 < F(f, u)
        print("phase fibers", q, expected)


def exact_window():
    X, q = F(443, 4), 8
    labels = [3**u + 5**v for v, u in product(range(3), range(4))]
    weights = (1, 1j, -1, 1j, -1j, 1, -1, 1j)
    low, high = floor(X), floor(2 * X)
    norm_support = range(-isqrt(high), isqrt(high) + 1)
    r2 = Counter(u*u + v*v for u, v in product(norm_support, repeat=2))
    modular_r2 = Counter((u*u + v*v) % q for u, v in product(range(q), repeat=2))
    assert labels.count(28) == 2
    physical = sum(r2[n - label] * weights[n % q]
                   for label in labels for n in range(low + 1, high + 1))
    modular = sum(modular_r2[r] * weights[(r + label) % q]
                  for label in labels for r in range(q))
    for lo in (110, 111, 112):
        for a in range(64):
            x = lo + F(a, 64)
            count = floor(2*x) - floor(x)
            assert abs(count - x) <= F(1, 2)
            for label in labels:
                assert floor(2*x - label) - floor(x - label) == count
            for modulus in (8, 128, 257):
                for residue in range(min(8, modulus)):
                    number = floor((2*x-residue)/modulus) - floor((x-residue)/modulus)
                    assert abs(number - x/modulus) < 1
    assert (high - low, high - low - X, physical, modular) == (111, F(1, 4), -8+988j, -16+176j)
    print("literal endpoint and multiplicity", high - low, high - low - X, physical, modular)


def wrapped_alias():
    # Reduce the exact quadratic phases in the even CRT part, then
    # complete over the odd phases. Orthogonality kills unequal mod-25 norms.
    vectors = [(2, 0, 1), (10, 2, 2), (0, 2, 3), (0, 4, 4)]
    energies = []
    for indices_are_wrapped in (False, True):
        groups = {}
        for x, y, w in vectors:
            n = x*x + y*y
            key = n % 25 if indices_are_wrapped else n
            bins = groups.setdefault(key, [0]*8)
            for r, s in product(range(8), repeat=2):
                bins[(r*r+s*s+x*r+y*s) % 8] += w
        energy = [0]*8
        for bins in groups.values():
            for i, j in product(range(8), repeat=2):
                energy[(i-j) % 8] += 25 * bins[i] * bins[j]
        energies.append(tuple(energy[i]-energy[i+4] for i in range(4)))
    assert energies == [(230400, 0, 0, 0), (230400, 51200, 0, -51200)]
    print("exact-norm and wrapped energies", *energies)


def guards():
    n = 2**20 - 1
    odd = bytearray(b"\x01") * ((n+1)//2)
    odd[0] = 0
    for p in range(3, isqrt(n) + 1, 2):
        if odd[p//2]:
            first = p*p//2
            odd[first::p] = bytes((len(odd)-1-first)//p+1)
    prime_count = 1 + sum(odd)
    full, signed = 384928028, 292119629
    M, D, T, ell = 25820, 115000000, 22000000, 293000000
    assert prime_count == 82025
    assert F(full, 20) + 29*prime_count < T
    # Strict upper power of two on the onset physical tail L2 norm.
    R = -((ell + D - full - T - 3)//2)
    raw = (26+M+D+T-ell//2, 71+R, 24+M+2*(D+T)-ell, 42+R)
    signs = (-368, 28-ell//2, 490-(ell-signed)//2, 24+signed-ell)
    assert raw == (-9474154, -535913, -18974156, -535942)
    assert signs == (-368, -146499972, -439695, -880347)
    assert signed + 7 + 800 < ell
    assert ell//1600 - 3*M - 400 == 105265
    assert F(99*693147*ell, 10**8) > 2**27
    assert F(99*693147*ell*621, 10**11) - 16 > 2**25
    assert F(99*693147*ell*621, 10**11) > 2**26
    assert (1+F(20*37**2, 9*2**27))*(32+F(240, 2**27))*F(50, 27)/F(157, 50)**2 < 7
    assert sum(F(1, 3**(j+1))*w for j, w in enumerate((1, 3, 6, 6))) == F(26, 27)
    print("new strict raw and signed exponents", raw, signs)


def h91(a, b):
    d = a*a - 250*b*b
    H = 100*b*b + 18*d
    V = 100*b**4 + 36*d*b*b + 5*d*d
    assert 100*V == H*H + 176*d*d
    def value(w):
        u = a*b + w*d
        return 11*u*u + 2*H*u - 16*d*d
    return d, H, V, value


def offset_from_squares(a, b, x, y):
    d, H, V, p = h91(a, b)
    assert x*x + y*y == V
    real = F(H, 10)
    if real + x == 0:
        x = -x
    X, Y = (real*x + V)/(real+x), F(2*d,5)*y/(real+x)
    assert X*X - 11*Y*Y == V
    w = ((10*X-H)/11-a*b)/d
    assert p(w) == (10*Y)**2
    return w, 10*Y


def norm_controls():
    x, y = 1765775, 1828454
    a, b = 7969, 504
    d, H, V, p = h91(a, b)
    w, u = 1995589395946, 6360495053733130
    assert gcd(a,b) == 1 and (a-8*b) % 31 == 0 and d == 31**2
    assert V == x*x+y*y and p(w) == u*u and p(w) != (u+1)**2
    assert [r for r in range(28, d, 31) if (r*r-p(0)) % d == 0] == [369]
    norm_real, norm_imag = 2109537557414420, u//10
    assert norm_real**2-11*norm_imag**2 == V
    assert divmod(10*norm_real-H-11*a*b, 11*d) == (w, 0)
    _, _, Vmirror, mirror = h91(a, -b)
    assert Vmirror == V and (a+8*b) % 31 != 0
    assert {mirror(r) % 31 for r in range(31)} == {12}
    assert 12 not in {r*r % 31 for r in range(31)}
    wm, ym = offset_from_squares(a, -b, x, y)
    assert wm.denominator > 1 and mirror(wm) == ym*ym
    offset_from_squares(1, 1, 55, 546)
    for modulus, exponent, expected in ((31,16,(30,0)), (961,32,(1,217))):
        r, t = 1, 0
        for _ in range(exponent):
            r, t = (10*r+33*t)%modulus, (3*r+10*t)%modulus
        assert (r,t) == expected
    print("orientation mirror", d, V, wm, ym, mirror(0)%31)


if __name__ == "__main__":
    phase_fibers()
    exact_window()
    wrapped_alias()
    guards()
    norm_controls()
