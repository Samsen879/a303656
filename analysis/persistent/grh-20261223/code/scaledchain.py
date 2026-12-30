"""Here: TMPDIR="$PWD/.work" python3 -I -B -S code/scaledchain.py | cmp - code/receipts/scaledchain.txt"""
from fractions import Fraction as F
from math import ceil, isqrt
from pathlib import Path
import sys

CODE = Path(__file__).resolve().parent
sys.path.insert(0, str(CODE))
from mixplancheck import inspect, M
from paidcheck import Z, base, cover, cuts, prefix
from paidfront import high

ROOT = CODE / "receipts"
UNIT = 10**12
CAP = F(1, 5)
HIGH = F("0.008146564760")
OLD = F("0.000192225784")
NEW = F("0.000003191568350") + F("0.000037002502")
COMMON = sum(map(F, (".000369633", ".00005277", ".0000011", ".00000141",
                     ".000652790895"))) + F(1, 2**22) + F(1, 2**90) + F(1, 10**15) + F(1, 10**24)
PARITY = ("00", "01", "10", "11")


def root_above(x):
    """Strict upper endpoint, even when the radicand is a square."""
    grid = 10**24
    r = isqrt(x.numerator * grid**2 // x.denominator)
    assert F(r, grid)**2 <= x < F(r+1, grid)**2
    return F(r+1, grid)


def read_blocks():
    lines = iter((ROOT/"mixplan16_cut.txt").read_text().splitlines())
    price_high = high("cut")
    assert next(lines).split() == ["prefix", "16", "high", str(price_high), "slices"]
    assert price_high == UNIT * HIGH
    for c in range(4):
        for mode in range(4):
            words = next(lines).split()
            assert words[:4] == ["result", str(c), str(mode), "x1e12"]
            fixed, norm, free, n = map(int, words[4:])
            plans = [next(lines).split() for _ in range(n)]
            weights = {}
            for _ in range(4+n+int(mode > 0)):
                label, key, *v = next(lines).split()
                assert label == "weights" and key not in weights and len(v) == 32
                weights[key] = tuple(map(int, v))
                assert min(weights[key]) >= 0
            if mode == 0:
                yield c, fixed, norm, free, plans, weights
    assert not list(lines)


def rebuild(c, fixed, norm, free, plans, weights):
    """Use the original 16_cut grid prices. Split out only the R row."""
    sm, rows = prefix(16)
    bounds = {
        "P": [(sm[c], [0])] + [(rows[c][k]**2, cover(cuts[k], cuts[k+1])) for k in range(2, 35)],
        "A": [(F(a, 10**9)**2, range(l, h))
              for a, l, h in zip((38860, 1585083, 1019090, 722950, 439286, 5290136),
                                 (0, 1, 4, 7, 11, 15), (1, 4, 7, 11, 15, 32), strict=True)],
        "B": [(F(".0002931")**2, range(4, 32))],
        "R": [(HIGH**2, [31])],
    }
    linear = COMMON
    mass = 0
    for i, (label, numer, mask, *heights) in enumerate(plans):
        assert label == "plan" and int(numer) > 0
        mass += int(numer)
        weight = F(int(numer), M)
        heights = list(map(int, heights))
        value, entries = inspect((0, 1, 0, 2)[c], mask, heights)
        assert len(entries) == 242 and entries[0] == (base(256)[heights[0]-20], [0])
        assert all(min(s) >= 1 and max(s) <= 30 for _, s in entries[1:])
        linear += weight * F(value, Z)
        bounds["T"+str(i)] = [(weight**2 * F(v, Z), s) for v, s in entries]
    assert mass == M and bounds.keys() == weights.keys()
    assert not any(weights["R"][:31]) and weights["R"][31] > 0
    sums = [sum(col) for col in zip(*weights.values(), strict=True)]
    cost = {}
    for d, entries in bounds.items():
        cost[d] = F()
        for v, support in entries:
            assert v >= 0 and support
            if v:
                assert all(weights[d][i] > 0 for i in support)
                cost[d] += v * max(F(sums[i], weights[d][i]) for i in support)
    sq = sum(cost.values())
    assert cost["R"] == HIGH**2 * F(sums[31], weights["R"][31])
    assert (linear + OLD)*UNIT <= fixed and sq*UNIT**2 <= norm**2
    old_gap = CAP - linear - OLD - F(free, UNIT)
    assert old_gap > 0 and old_gap**2 > sq
    slack = int((old_gap - root_above(sq))*10**18)
    old = (ROOT/"mixcheck16_cut.txt").read_text().splitlines()
    assert old[1+4*c] == f"col {c} m 0 plans {len(plans)} x1e12 {free} slack x1e18 {slack}"
    print("base", PARITY[c], "plans", len(plans), "old slack x1e18", slack,
          "linear ex OLD up x1e18", ceil(linear*10**18),
          "R weighted sq up x1e18", ceil(cost["R"]*10**18))
    return linear+NEW, sq-cost["R"], cost["R"]


def price(theta, data):
    assert 0 < theta <= 1
    cash, other, row = data
    total = cash/theta
    sq = other + row/theta
    room = CAP - total - root_above(sq)
    units = int(UNIT*room)
    gap = CAP - total - F(units, UNIT)
    assert units > 0 and gap > 0 and gap*gap > sq
    # Check that the next grid point is not strictly feasible in this certificate.
    assert gap <= F(1, UNIT) or (gap-F(1, UNIT))**2 <= sq
    slack = int((room-F(units, UNIT))*10**18)
    assert slack > 0
    return units, slack


def main():
    assert Z == 10**28 and M == 10**8
    data = [rebuild(*row) for row in read_blocks()]
    assert len(data) == 4
    print("theta | 00 01 10 11 x1e12 | slack lower x1e18 | min x1e12")
    for code in (500, 987, 988, 989, 990):
        values, margins = zip(*(price(F(code, 1000), col) for col in data))
        assert min(values) == values[2]
        print(f"{code}/1000", "|", *values, "|", *margins, "|", min(values))
    print("PASS 20 strict comparisons")


if __name__ == "__main__":
    main()
