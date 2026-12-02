"""Independent finite witnesses for the three Wave 340 proof scopes."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt, prod
from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import json

ROOT = Path(__file__).resolve().parent


def read_json(path):
    return json.loads((ROOT / path).read_bytes())


def d13():
    fixture = read_json("sources/wave-339/fixtures-qp3.json")
    key = ("N", "R1", "g", "H", "A", "sigma", "EL", "EU", "lo", "hi", "q")
    n, r1, g, h, a, sigma, el, eu, lo, hi, q = [int(fixture[k], 0) for k in key]
    data = read_json("receipts/qp3_j15_receipt.json")
    original = ROOT / "sources/2731/D13_fixed_U_qp3_six_rule_band_products.zip"
    with ZipFile(original) as outer:
        nested = outer.read("D13_fixed_U_qp3_cross_phase_compression.zip")
    with ZipFile(BytesIO(nested)) as inner:
        cross = json.loads(inner.read("qp3_cross_phase_receipt.json"))
    original_windows = {(w["s"], w["phase"]): w for w in cross["windows"]}
    totals = Counter()
    empty = []
    step = 32 * 3**31
    e_control, control_step, p3 = data["control"]
    marker = q * p3
    lower_prime = isqrt(isqrt(eu // q)) + 1
    assert marker * lower_prime**3 > eu and marker * 1588372 < el
    assert {tuple(row["key"]) for row in data["verified_windows"]} == set(original_windows)
    for row in data["verified_windows"]:
        s, phase = row["key"]
        start, stride, count = row["native"]
        assert phase in (1, 17) and stride == step and count > 0
        scale = marker * s
        bottom, top = row["physical"]
        end = start + (count - 1) * stride
        assert (bottom, top) == (-(-el // scale), eu // scale)
        assert scale * (start - stride) < el <= scale * start <= scale * end <= eu
        assert eu < scale * (end + stride)
        prior = original_windows[s, phase]
        assert prior["physical"] == row["physical"] and prior["counts"][14] == row["after_17_19"]
        masks = row["exact_masks"]
        assert len({k for k, _ in masks}) == len(masks)
        assert all(0 < k < 64 and v > 0 for k, v in masks)
        assert sum(v for _, v in masks) == row["terminal"]
        assert sum(k.bit_count() * v for k, v in masks) == row["labels"]
        assert row["gcd"] == "1" and row["inventory_intersections"] == []
        totals.update({k: row[k] for k in data["summary"]})
        if not row["after_17_19"]:
            empty.append((s, phase))
    assert len(data["verified_windows"]) == 74 and not data["actual_full_square_hits"]
    assert totals == data["summary"]
    assert empty == [(193,17), (577,1), (577,17), (6529,17), (55777,17)]
    assert not n % e_control and not e_control % q
    k = n // e_control
    t = g*k - 13*h*e_control
    lead = sigma - t*t
    assert el <= e_control <= eu and lo <= k <= hi and t > 0
    assert 0 < lead < lead + 52*a
    assert all(isqrt(x)**2 != x for x in (lead, lead + 52*a))
    u = e_control // q
    modulus = r1 * p3 * 18989666581892763852612577
    # p3 is absent from R1. The true control's three points need no inverse.
    assert gcd(u, r1) == 1 and gcd(u, modulus) == p3
    words = [(1, u-control_step), (3, u), (2, u+control_step)]
    meet = [prod(v for mask, v in words if mask & m == m) % modulus for m in range(4)]
    join = [prod(v for mask, v in words if mask & m) % modulus for m in range(4)]
    assert meet[3] == u % modulus and gcd(meet[3], modulus) == p3
    assert join[3] == meet[0] and join[0] == 1
    print("D13: 74 exact closed windows, five rechecked empty, 69 new; signed nonunit control", p3)


def ordinary():
    expected = {28: (27, 287), 64: (63, 1454), 256: (255, 14529)}
    for x, stats in expected.items():
        pairs = [(a,b) for b in range(isqrt(x)+1) for a in range(b+1) if a*a+b*b <= x]
        shifts = Counter(3**c+5**d for c,d in product(range(x.bit_length()), repeat=2) if 3**c+5**d <= x)
        assert shifts[28] == 2
        witness = Counter(a*a+b*b+s for a,b in pairs for s in shifts if a*a+b*b+s <= x)
        literal = Counter()
        for s,m in shifts.items():
            for a,b in pairs:
                n = s+a*a+b*b
                if n <= x:
                    literal[n] += m
        assert witness.keys() == literal.keys()
        assert (len(literal), sum(v*v for v in literal.values())) == stats
        equal = sum(m*m for m in shifts.values())
        grouped = F()
        for k in range(1, x+1):
            bins = Counter()
            for s,m in shifts.items():
                bins[s%k] += m
            grouped += F(sum(v*v for v in bins.values()) - equal, k)
        def reciprocal_divisors(n):
            return sum(F(1,d) for d in range(1,n+1) if n%d == 0)
        direct = 2*sum(ms*mt*reciprocal_divisors(t-s) for s,ms in shifts.items()
                       for t,mt in shifts.items() if t>s)
        assert direct == grouped
    ks = []
    for m in (3,7,21):
        def orbit(b):
            seen = {}
            s = 1
            while s not in seen:
                seen[s] = len(seen)
                s = s*b%m
            return list(seen)[seen[s]:]
        shifts = Counter((a+b)%m for a,b in product(orbit(3),orbit(5)))
        ks.append(F(sum(v*v for v in shifts.values()), sum(shifts.values())**2))
    assert ks == [F(1,2), F(31,216), F(2,27)] and ks[0]*ks[1] != ks[2]
    assert sum(F(x)*y for x,y in zip((8,60,150,125),(26,6,2,2))) == 1118
    assert F(3,2)*1118*3**6 + 10 < 1300000
    assert 24*1300000 + 160 < 32000000
    assert F(7,240)**2 / 32000000 == F(49,1843200000000)
    print("Ordinary: labeled collisions, exact joint cycles, moment constants, and cumulative support controls")


def fresh():
    p,q = 19,7
    x,gamma = F(457,4),F(61,50)
    assert (2*x)//1 - x//1 == 114
    j = Counter(3**i+5**k for i,k in product(range(4),range(3)))
    h = Counter((pow(3,i,133)+pow(5,k,133))%133 for i,k in product(range(18),repeat=2))
    prior = Counter((pow(9,i,133)+1)%133 for i in range(9))
    assert j[28] == 2 and all((2*x-s)//1 - (x-s)//1 == 114 for s in j)
    # Joint residue counters preserve all multiplicities. Gaussian norm
    # convolution is evaluated by expanding both local kernels.
    def gaussian(counter,y,z):
        total = sum(counter.values())
        both = sum(v for s,v in counter.items() if s%p==y and s%q==z)
        yp = sum(v for s,v in counter.items() if s%p==y)
        zq = sum(v for s,v in counter.items() if s%q==z)
        return F((p+1)*(q+1),p*q) - F(yp*(q+1),q*total) - F(zq*(p+1),p*total) + F(both,total)
    def average(xs):
        xs = list(xs)
        return sum(xs,F()) / len(xs)
    score, variance, predictor, mixed = {}, {}, {}, {}
    for y in range(p):
        outside = [F(sum(v for s,v in prior.items() if s%q!=z),9) for z in range(q)]
        anchor = [F(sum(v for s,v in prior.items() if s%p==y and s%q!=z),9) for z in range(q)]
        abar = average(anchor)
        variance[y] = average((a-abar)**2 for a in anchor)
        predictor[y] = average(max(0, 1-gamma*(s-abar)) for s in outside)
        for z,(s,a) in enumerate(zip(outside,anchor)):
            score[y,z] = max(0, 1-gamma*(s-a))
            mixed[y,z] = gaussian(j,y,z) - gaussian(h,y,z)
    by_y = {y: average(score[y,z] for z in range(q)) for y in range(p)}
    by_z = {z: average(score[y,z] for y in range(p)) for z in range(q)}
    center = average(score.values())
    first = {y: by_y[y]-center for y in range(p)}
    second = {(y,z): score[y,z]-by_y[y] for y,z in score}
    assert all(sum(second[y,z] for z in range(q)) == 0 for y in range(p))
    both_anchor = average(mixed[y,z]*(score[y,z]-by_y[y]-by_z[z]+center) for y,z in score)
    assert both_anchor == -F(2074,322382025)
    assert average(mixed[y,z]*(first[y]+second[y,z]) for y,z in score) == average(
        average(mixed[y,z] for z in range(q))*first[y] for y in range(p)) + average(
        mixed[y,z]*second[y,z] for y,z in score)
    pred_center = average(predictor.values())
    residual = average((first[y]-predictor[y]+pred_center)**2 for y in first)
    proxy = gamma**2 * average(variance.values())
    assert (residual,proxy) == (F(29768,975106125),F(3721,3491250)) and residual < proxy
    k,b = F(11,90*2**26),F(1,50)
    assert (F(300,49)*F(3,2))**3 * F(3,2)*k*k*(b*b/2)**2 < F(54,10**9)**3
    assert F(51,250)*F(54,10**9) < F(1,9500)**2
    print("Fresh gates: actual negative mixed interaction, orthogonal sum, residual and payment")


if __name__ == "__main__":
    d13()
    ordinary()
    fresh()
