#!/usr/bin/env python3
"""Exact tests for the two moving norms in the shift-6 reduction."""
from math import isqrt, lcm, prod

T = (4, 3, 5, 4)
I = (1, 0, 0, 1)


def check(test, label):
    if not test:
        raise ValueError(label)


def matrix_product(A, B, m):
    a, b, c, d = A
    e, f, g, h = B
    return tuple(x % m for x in (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h))


def power(j, m):
    A, B = I, T
    while j:
        if j % 2:
            A = matrix_product(A, B, m)
        B = matrix_product(B, B, m)
        j //= 2
    return A


def state(j, m):
    a, b, c, d = power(j, m)
    return (a+b) % m, (c+d) % m


def residual(j, s, m):
    u, _ = state(j, m)
    return (70*u*u+4-s) % m


def gauss_product(a, b):
    x, y = a
    z, w = b
    return x*z-y*w, x*w+y*z


def gaussian_norm(a):
    x, y = a
    return x*x+y*y


def norm_to_gaussian(a, b):
    return tuple(
        x+y-68*z
        for x, y, z in zip(gauss_product(a,a), gauss_product(a,b), gauss_product(b,b))
    )


def norm_to_imaginary(a, b):
    x, y = a
    z, w = b
    return gaussian_norm(a)+x*z+y*w-68*gaussian_norm(b), x*w-y*z


def epsilon(g, p):
    target = tuple(x % p for x in g)
    roots = [
        (x, y) for x in range(p) for y in range(p)
        if tuple(a % p for a in gauss_product((x,y),(x,y))) == target
    ]
    check(len(roots) == 2, ("Gaussian square roots", g, p))
    values = {gaussian_norm(r) * pow(13, -1, p) % p for r in roots}
    check(len(values) == 1 and next(iter(values)) in (1,p-1), ("root sign", p))
    return 1 if values == {1} else -1


def main():
    # The two coordinate pairs give a+b*omega, omega=(1+sqrt(273))/2.
    good = ((-35,-131),(-4,-17))
    adverse = ((-3,-53),(-1,6))
    u, v = state(2, 10**6)
    w = (35*u*u-1)//2
    B, N = (13,v), 26*w
    check(power(2,2) == I and power(1,2) != I, "nonzero full return")
    check((u,v,w,N) == (55,71,52937,1376362), "original residual")
    check(w == 64**2+221**2 and all(w % d for d in range(2,isqrt(w)+1)), "split prime")
    check(norm_to_imaginary(*good) == B, "positive integral norm")
    check(norm_to_imaginary(*adverse) == (-13,-71), "negative integral norm")
    g, g_bad = norm_to_gaussian(*good), norm_to_gaussian(*adverse)
    check(g == (541,1041) and g_bad == (-99,1169), "both integral Gaussian norms")
    check(gaussian_norm(g) == gaussian_norm(g_bad) == N, "equal rational norms")
    check((epsilon(g,3),epsilon(g,7)) == (1,1), "compatible pair")
    check((epsilon(g_bad,3),epsilon(g_bad,7)) == (-1,-1), "independent norms fail jointly")
    ell_bad = 26+2*g_bad[0]
    check(ell_bad == -172 and pow(ell_bad % 7,3,7) == 6, "ramified-place obstruction")
    pi, conjugate = (64,221), (64,-221)
    check(w % 7 == 3 and gauss_product((-5,1),conjugate) == g_bad, "odd split factor")
    switched = gauss_product((-5,1),pi)
    check(switched == (-g[0],-g[1]), "conjugating one prime restores good pair")
    check((epsilon(switched,3),epsilon(switched,7)) == (1,1), "corrected pair")
    check({epsilon(gauss_product((0,1),g),p) for p in (3,7)} == {-1,1}, "unit correction")
    check(epsilon(gauss_product((0,1),g),3) == -1, "unit flips 3 specifically")
    print("M=2 order=2 J=2 W=52937=64^2+221^2")
    print("g=-99+1169i has the same norm 1376362 but fails at 7: 26+2 Re(g)=-172")
    print("conjugating 64-221i restores a compatible Gaussian norm")

    primes = (23,59,67,107,139,479)
    orders = (24,58,33,54,140,239)
    M = prod(primes)
    k = lcm(*orders)
    j = 3770114400360
    check(k == 576381960 and j % k == 0, "six-seed-silent order")
    check(power(k,M) == power(j,M) == I, "complete original return")
    check(all(power(k//q,M) != I for q in (2,3,5,7,11,29,239)), "exact full order")
    check(all(residual(j,6,p) == 68 % p != 0 for p in primes), "six silent primes")
    check(residual(j,2,211**2) == 92*211, "exact depth one at 211")
    check(residual(j,10,256) == 192, "odd depth forced for shift 10")
    print(f"same-return control: M={M}, order={k}, J={j}")
    print("PASS")


if __name__ == "__main__":
    main()

