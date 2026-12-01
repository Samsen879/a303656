"""Independent directed Riemann certificate for the complete s66 tail.

Different shell endpoints, subdivision, integer cube-root algorithm, logarithm
series and interval weights from the producer.  No floats enter inequalities.
The mathematical quantile theorem and the endpoint integrals are in the report.
"""
from fractions import Fraction as F
from math import isqrt
from time import monotonic

GRID = 10**32
SUMGRID = 10**64


def up(n, d=1):
    return -(-n//d)


def fup(x, scale=GRID):
    return up(x.numerator*scale, x.denominator)


def root3(n):
    lo, hi = 0, 1 << ((n.bit_length()+2)//3)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    return hi if hi**3 == n else lo


def sqrtlo(x):
    return F(isqrt(x.numerator*GRID**2//x.denominator), GRID)


def cubelo(x):
    return F(root3(x.numerator*GRID**3//x.denominator), GRID)


def logarithm_unit_upper(x):
    # log x = sum t^j/j, t=1-1/x in [0,1/2].
    t = fup(1-1/x)
    term, value = t, 0
    for j in range(1, 65):
        value += up(term, j)
        term = up(term*t, GRID)
    value += up(term*GRID, 65*(GRID-t))
    return value


def exact_log2_box():
    lo = sum((F(1, j*2**j) for j in range(1, 121)), F())
    return lo, lo+F(1, 121*2**120)


L2, U2 = exact_log2_box()
LOG2UP = fup(U2)


def logup(x):
    assert x >= 1
    e = x.numerator.bit_length()-x.denominator.bit_length()
    if x < F(2)**e:
        e -= 1
    return F(logarithm_unit_upper(x/F(2)**e)+e*LOG2UP, GRID)


Z = 37*2**59
H3, H5 = 59000**2, 1000**2
E = F(9999, 10000)*Z
A3, A5, B3, B5 = F(167, 500), F(49, 100), F(3339, 10000), F(4891, 10000)
rank, coefficient = F(391, 100), F(12, 5)
r0, a0, b0, alpha = F(15, 37), F(297, 250), F(86, 125), F(7, 9)
# log Z=64 log2+log(37/32); a positive series gives a lower bound.
t = F(5, 37)
LZ = 64*L2+sum((t**j/j for j in range(1, 65)), F())
assert LZ > 44 and Z > 2**64
assert min(H3, H5) >= 10**6 and max(H3, H5) >= 10**9
K = F(Z, Z-1)*F(10001, 10000)/LZ


def phi_up(x):
    assert 0 < x <= F(1, 35801)
    return x*(a0*logup(1/x)+b0)


def local_up(q):
    u = max(F(H3), sqrtlo((q+B3*H3**2)/A3))
    v = max(F(H5), sqrtlo((q+B5*H5**2)/A5))
    m = max(u, v)
    h = max(m, cubelo((q/rank)**2))
    return coefficient/cubelo((m*h)**2)


def run():
    started = monotonic()
    left, right, subdivisions = 24, 112, 512
    tiny = phi_up(coefficient/cubelo(F(max(H3, H5))**4))*F(2**left)/E
    accumulator = 0
    for exponent in range(left, right):
        width = F(2**exponent, subdivisions)
        for j in range(subdivisions):
            q = F(2**exponent)+j*width
            # Integrate the kernel exactly, then majorize -log(1-z).
            z = width/(E+q+width)
            assert 0 < z < F(1, subdivisions)
            weight = z+z*z/(2*(1-z))
            accumulator += fup(phi_up(local_up(q))*weight, SUMGRID)
    q = F(2**right)
    # Drop both retained subtractions only in this convergent far tail.
    m = sqrtlo(q/A3)
    h = cubelo((q/rank)**2)
    endpoint = coefficient/cubelo((m*h)**2)
    far = endpoint/alpha*(a0*logup(1/endpoint)+b0+a0)
    main = K*r0*(tiny+F(accumulator, SUMGRID)+far)
    d = sqrtlo(A5/(H3**2*E))+F(1, GRID)
    assert d < F(1, H3*H5)
    diagonal = K*r0*d*((a0*logup(1/d)+b0)*F(22, 7)+2*a0)
    powers = F(53, 10)*r0*(a0*logup(F(H3))+b0)/(H3*isqrt(Z)*LZ)
    baseline = F(9, Z)
    total = main+diagonal+powers+baseline
    print('component upper ticks at 1e24:',
          [fup(x, 10**24) for x in (main, diagonal, powers, baseline)])
    print('total ceiling at 1e24:', fup(total, 10**24))
    assert total < F(2880, 10**18)
    print('PASS: independent full mixed tail <2880/10^18')
    print('elapsed_seconds:', monotonic()-started)


if __name__ == '__main__':
    run()
