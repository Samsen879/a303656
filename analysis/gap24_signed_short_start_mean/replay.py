#!/usr/bin/env python3
"""Replay boundary-height cuts, true gap-24 rows and exact bulk clipping."""
from fractions import Fraction as F
from math import floor, gcd, isqrt


def check_exponents():
    k = F(27, 256)
    h = 1 - k
    b_cap = F(1, 87)
    eps = F(1, 1024)
    positive = F(3, 4) + k + F(5, 2)*b_cap + eps
    signed = F(3, 4) + k + F(1, 512) + 3*b_cap + eps
    strip = F(3, 4) + F(5, 2)*b_cap + eps
    assert strip < positive < signed < h < F(9, 10)
    print(f"scale: geometric {h}; signed completion <= {signed}; asymmetric strip < signed completion")


def center_and_radius2(pivot, u, determinant, physical_cut):
    a = pivot*pivot + u*u
    return (F(-determinant*u, a), F(pivot*pivot, a)*(
        physical_cut + 12 - a - F(determinant*determinant, a)))


def level(center, radius2, width):
    if radius2 < 0:
        return None
    return floor(center/width), isqrt(floor(radius2/(width*width)))


def exact_disk(z, center, radius2):
    return (z - center)**2 <= radius2


def covered_disk(z, key, width):
    if key is None:
        return False
    center_bucket, radius_bucket = key
    center = center_bucket*width
    radius = radius_bucket*width
    return center - radius <= z <= center + radius


def in_boundary_strip(z, key, width):
    if key is None:
        return False
    center_bucket, radius_bucket = key
    return any(abs(z - (center_bucket + sign*radius_bucket)*width) <= 2*width
               for sign in (-1, 1))


def check_cover(pivot, determinant, u_tangent):
    a_tangent = pivot*pivot + u_tangent*u_tangent
    lower_cut = a_tangent - 12 + F(determinant*determinant, a_tangent)
    upper_cut = lower_cut + F(7, 3)
    width = F(2)
    _, tangent = center_and_radius2(pivot, u_tangent, determinant, lower_cut)
    _, one_inside = center_and_radius2(pivot, u_tangent - 1, determinant, lower_cut)
    assert tangent == 0 and one_inside > (2*width)**2
    checked = disagreements = 0
    for u in range(-pivot, pivot + 1):
        if gcd(u, pivot) != 1 or (u - pivot) % 2 == 0:
            continue
        edges = [center_and_radius2(pivot, u, determinant, cut)
                 for cut in (lower_cut, upper_cut)]
        keys = [level(*edge, width) for edge in edges]
        first = (-determinant*pow(u, -1, pivot)) % pivot
        for z in range(first - 3*pivot, first + 4*pivot, pivot):
            companion = (determinant + u*z)//pivot
            assert pivot*companion - u*z == determinant
            m = pivot*pivot + u*u + z*z + companion*companion - 12
            truth = [exact_disk(z, *edge) for edge in edges]
            assert truth == [m <= lower_cut, m <= upper_cut]
            assert int(truth[1]) - int(truth[0]) == int(lower_cut < m <= upper_cut)
            approx = [covered_disk(z, key, width) for key in keys]
            for a, t, key in zip(approx, truth, keys):
                if a != t:
                    disagreements += 1
                    assert in_boundary_strip(z, key, width)
            checked += 1
    assert checked > 500 and disagreements > 0
    return checked, disagreements


def native_row(phase, ratio):
    t_scale = 2**20
    x_scale, height = t_scale**6, t_scale**4
    phase_shift = {73: 46, 181: 100}[phase]
    target = isqrt(floor(ratio*height/185))
    j = target - (target - phase_shift) % 216
    c, b = 2 + 11*j, 2 + 8*j
    ds, dt = 108*c, 108*b
    top_multiple = isqrt((x_scale//2)//(ds*ds + dt*dt))
    s, t = 11 + top_multiple*ds, 8 + top_multiple*dt
    a = s*s + t*t
    m = a + c*c + b*b - 12
    a0 = a + F(36, a) - 12
    assert (s % 216, t % 216) == (11, 8)
    assert gcd(s, t) == 1 and s*b - t*c == 6
    assert m % 216 == phase
    # Recover the two original ordered signed representations.
    assert (s - b)**2 + (t + c)**2 == m
    assert (s + b)**2 + (t - c)**2 == m + 24
    assert abs((m - a0)/height - ratio) < F(1, 100)
    displacement = F((s*c + t*b)**2, a)
    assert displacement == m - a0
    return x_scale, height, m, a0, displacement


def start_length(u, v, m, a0, height):
    return max(F(0), min(v, m) - max(u, m - height, a0 + height))


def check_starts(phase):
    for ratio, expected_count in ((F(3, 4), 0), (F(3, 2), 1), (F(5, 2), 2)):
        x, height, m, a0, displacement = native_row(phase, ratio)
        half_span = 2**107
        u = m - half_span + F(1, 17)
        v = m + half_span + F(1, 13)
        assert F(x, 3) < u < m - height < m < v < x
        assert v - u > 2**108
        actual = start_length(u, v, m, a0, height)
        points = sorted({u, v, m - height, m, a0 + height})
        direct = F(0)
        for left, right in zip(points, points[1:]):
            z = F(left + right, 2)
            if u < z < v and z < m <= z + height and a0 <= z - height:
                direct += right - left
        assert actual == direct
        assert int(actual > 0) + int(actual == height) == expected_count
        def disk(y):
            return displacement <= y - a0

        assert int(disk(m)) - int(disk(m - height)) == 1
        assert int(disk(m + height)) - int(disk(m)) == 0
        assert (a0 <= m - 2*height) == (expected_count == 2)
        if ratio == F(3, 2):
            assert actual == m - a0 - height and actual != height
            assert start_length(u, m - height, m, a0, height) == 0
            assert start_length(m, v, m, a0, height) == 0
    print(f"phase {phase}: native zero, partial, full bulk lengths and literal atoms")


def main():
    check_exponents()
    for name, args in (("s-pivot", (229, 6, 140)), ("t-pivot", (230, -6, 141))):
        checked, changed = check_cover(*args)
        print(f"{name}: {checked} determinant addresses, {changed} boundary changes paid; tangency control passed")
    check_starts(73)
    check_starts(181)
    print("PASS: shorter-start exponent ledger, level cover and asymmetric clipping")


if __name__ == "__main__":
    main()
