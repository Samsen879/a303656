from collections import Counter
from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha1, sha256
from itertools import product
from json import dumps, loads
from math import gcd, isqrt
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent


def inert_primes(bound):
    marks = bytearray([1]) * (bound + 1)
    for d in range(2, isqrt(bound) + 1):
        if marks[d]:
            for multiple in range(d*d, bound + 1, d):
                marks[multiple] = 0
    return [p for p in range(3, bound + 1, 4) if marks[p]]


def powers(base, exponent, step, cap):
    value = base**exponent
    while value < cap:
        yield value
        value *= base**step


def odd_inert_marks(primes, limit):
    bad = bytearray(limit + 1)
    for p in primes:
        power = p
        while power <= limit:
            for m in range(power, limit + 1, power):
                if (m // power) % p:
                    bad[m] = 1
            power *= p*p
    return bad


def panel(x, y):
    labels = [a+b for a, b in product(powers(3, 4, 2, 2*x),
                                     powers(5, 5, 18, 2*x)) if a+b < 2*x]
    assert all(s % 216 == 182 for s in labels)
    targets = range(x+1+(10-x) % 216, 2*x+1, 216)
    allowed_max = (2*x)//9
    primes = inert_primes(allowed_max)
    bad = odd_inert_marks(primes, allowed_max)
    small_bad = odd_inert_marks((p for p in primes if p <= y), allowed_max)
    counts = [[0]*7 for _ in range(3)]
    expected = Counter()
    large = [p for p in primes if y < p <= allowed_max//(y+1)]
    for j, q in enumerate(large):
        for r in large[j+1:]:
            if q*r > allowed_max:
                break
            if q*r % 24 != 5:
                continue
            for s in labels:
                n = s+9*q*r
                if x < n <= 2*x:
                    expected[n, s] += 1
    multiplicities = Counter(labels)
    for n in targets:
        a = n % 7
        counts[0][a] += 1
        for s, multiplicity in multiplicities.items():
            if s < n:
                m = (n-s)//9
                assert m % 24 == 5
                difference = bad[m]-small_bad[m]
                assert difference*multiplicity == expected.pop((n, s), 0)
                counts[1][a] += difference*multiplicity
                counts[2][a] += (1-bad[m])*multiplicity
    assert not expected
    return {"X":x, "Y":y, "labels":len(labels), "targets":counts[0],
            "false_labels":counts[1], "true_labels":counts[2]}


def boundary():
    x = 3**64
    primes = inert_primes(107)
    q, r = [p for p in primes if p > 83]
    edge = 9*q*r
    counts = []
    for d in (23, 41):
        s = x+5**d
        assert all(x < s+k <= 2*x and (s+k) % 216 == 11 for k in (45, edge))
        counts.append(sum((s+k) % 216 == 11 for k in range(1, edge)))
    assert 45 == 3**2+6**2
    assert edge//9 == q*r and q != r
    return {"q":[q, r], "edge":edge, "short_counts":counts}


def cubic():
    # Each norm residual has degree at most six in each real variable.
    norm = lambda a, b: a*a+b*b
    for x,y,u,v,z,w in product(range(7),repeat=6):
        delta1 = x*x+y*y-u*u-z*z
        delta2 = x*x+y*y-v*v-w*w
        real, imag = w*delta1-v*v*z, z*delta2-v*v*w
        r = 4*v*v*z*w
        assert norm(real+2*v*v*z, imag)-norm(real, imag) == r*delta1
        assert norm(real, imag+2*v*v*w)-norm(real, imag) == r*delta2
    e, u, w = 20186395111860173428050, 696150, 156026934144900
    k = e-u*(127*103*131*151+1)//2
    assert all(t % 2 == 0 for t in (e,u,w,k,u+w//2))
    x0,u0,v0 = (pow(3,t,729) for t in (e//2,(k+u)//2,k//2))
    y0,z0,w0 = (pow(5,t,729) for t in (e//2,u//2,(u+w)//2))
    d1 = x0*x0+y0*y0-u0*u0-z0*z0
    d2 = x0*x0+y0*y0-v0*v0-w0*w0
    a,b = (w0*d1-v0*v0*z0)%729, (z0*d2-v0*v0*w0)%729
    assert (a % 243, a % 729, b % 81, b % 243) == (0, 486, 0, 81)
    assert k > 12
    return {"coefficient_grid_points":7**6, "norm_valuation":8, "R_valuation": k, "quotient_valuation":8-k,
            "real_imag_residues_mod729":[a,b]}


def constants():
    native = {a for a in range(24) if gcd(a,24) == 1 and a % 4 == 3}
    pairs = sorted((a,b) for a,b in product(native,repeat=2) if a*b % 24 == 5)
    assert pairs == [(7,11),(11,7),(19,23),(23,19)]
    for a,b in pairs:
        lifts_a = [j for j in range(a,168,24) if gcd(j,168) == 1]
        lifts_b = [j for j in range(b,168,24) if gcd(j,168) == 1]
        assert Counter(j*k % 7 for j,k in product(lifts_a,lifts_b)) == dict.fromkeys(range(1,7),6)
    residues = sorted({(pow(3,c,7)+pow(5,5,7))%7 for c in (4,6,8)})
    factors = [Fraction(7,9) if a in residues else Fraction(7,6) for a in range(7)]
    assert residues == [0,4,5] and sum(factors,Fraction()) == 7
    with localcontext() as ctx:
        ctx.prec = 45
        d = Decimal
        cut, split, diagonal = d(1)/4,d(1)/3,d(2).sqrt()/3
        area = (split/cut).ln()/9 + d(2)*(diagonal/split).ln()/9 - (diagonal**2-split**2)/2
        closed = ((d(64)/9).ln()-1)/18
        assert abs(area-closed) < d("1e-44")
        c = d(216)*area/(4*36*d(3).ln()*d(5).ln())
        return {"area":str(area), "overall":str(c), "tag_mod7":residues,
                "mod7_factors":[str(f) for f in factors],
                "mod7_lower":str(c*7/9), "mod7_upper":str(c*7/6)}


def arithmetic():
    return {"constants":constants(), "boundary":boundary(), "cubic":cubic(),
            "finite":[panel(2**18,128), panel(2**20,256)]}


def read_json(name):
    return loads((ROOT/name).read_text())


def integrity():
    for row in read_json("source-map.json")["files"]:
        raw = (ROOT/"sources"/str(row["n"])/Path(row["path"]).name).read_bytes()
        assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest() == row["sha"]
    receipts = read_json("receipt-index.json")["receipts"]
    assert set(receipts) == {"frozen-1287","frozen-1288","frozen-1289","independent"}
    for name, row in receipts.items():
        assert name == row["id"] and row["exit_code"] == 0
        assert row == read_json(f"receipts/{name}.json")
        for stream in ("stdout","stderr"):
            item = row[stream]
            assert sha256((ROOT/item["path"]).read_bytes()).hexdigest() == item["sha256"]
    assert (ROOT/"receipts/independent.stdout").read_bytes() == (ROOT/"arithmetic.json").read_bytes()
    panels = read_json("arithmetic.json")["finite"]
    first = panels[0]
    assert (ROOT/"receipts/frozen-1289.stdout").read_text().strip() == (
        f"{first['labels']} {first['targets']} {first['false_labels']} {first['true_labels']}"
    )
    boundary_row = read_json("arithmetic.json")["boundary"]
    q, r = boundary_row["q"]
    assert (ROOT/"receipts/frozen-1288.stdout").read_text().strip() == (
        f"{q} {r} {boundary_row['edge']-1} {boundary_row['short_counts']}"
    )
    assert (ROOT/"receipts/frozen-1287.stdout").read_text().strip() == "PASS"
    for name, digest in read_json("manifest.json")["files"].items():
        assert sha256((ROOT/name).read_bytes()).hexdigest() == digest
    scope = read_json("scope.json")
    assert scope["best"] == {"denominator":"1000000000000000000",
        "historical_367":{"overall_numerator":224885250841757,"every_mod216_slice_numerator":227577731963248},
        "inherited_1185":{"overall_numerator":224883775765992,"every_mod216_slice_numerator":227576280560369}}


if __name__ == "__main__":
    data = arithmetic()
    if sys.argv[1:] == ["--arithmetic"]:
        print(dumps(data, indent=2))
    else:
        assert not sys.argv[1:]
        assert data == read_json("arithmetic.json")
        integrity()
        print("PASS Wave 69: two finite panels, mod-7 mass, sharp endpoint, native valuations, source blobs, manifest")
