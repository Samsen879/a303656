from dataclasses import dataclass
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
from runpy import run_path

fixture = Path(__file__).resolve().parent.parent / "a303656-gap24-log-scale-transfer-audit" / "verify.py"
assert sha256(fixture.read_bytes()).hexdigest() == (
    "0ac039a31eeba75141e099d5df3ce0fa4ef9fc815bbe1511c3cae55f4f78064d"
)
native = run_path(str(fixture))
X, H = native["X"], native["H"]
PHASES = (73, 181)


@dataclass(frozen=True)
class Address:
    top_bottom: tuple
    norm: int
    anchor: int
    weight: F

    @property
    def phase(self):
        return self.norm % 216

    @property
    def residue(self):
        return self.norm % 5

    @property
    def bulk_start(self):
        pivot, other, _, _ = self.top_bottom
        a = pivot*pivot + other*other
        return a + F(36, a) - 12 + H


def witnesses(phase, residue, anchors, target):
    data = native["choose_with_anchors"](phase, residue, anchors, target)
    return [Address(row, norm, q, wt) for q, (row, norm, wt) in zip(anchors, data)]


def kept(row, bits, aligned, boundary):
    bit = bits[int(row.norm > boundary)]
    return bit if aligned or row.phase == 73 else not bit


def hit(row, start, lo, hi):
    live = lo <= start <= hi and row.bulk_start <= start and start < row.norm <= start+H
    disk = native["disk_count"]
    assert live == (lo <= start <= hi and row.bulk_start <= start
                    and disk(row.top_bottom, 0, start+H)-disk(row.top_bottom, 0, start) == 1)
    return live


def coefficient(row, signed):
    return row.weight * (-3 if signed and row.residue == 3 else 1)


def overlap(a, b, lo, hi):
    return max(F(0), min(hi, a.norm, b.norm)
               - max(lo, a.norm-H, b.norm-H, a.bulk_start, b.bulk_start))


def mixed_by_time(data, signed, lo, hi):
    cuts = sorted({lo, hi, *(cut for row in data
                            for cut in (row.norm-H, row.norm, row.bulk_start)
                            if lo < cut < hi)})
    result = F(0)
    for left, right in zip(cuts, cuts[1:]):
        start = F(left+right, 2)
        masses = [sum(coefficient(row, signed) for row in data
                      if row.phase == phase and hit(row, start, lo, hi))
                  for phase in PHASES]
        result += (right-left)*masses[0]*masses[1]
    return result


def split_integral(data, signed, lo, hi, boundary):
    totals = [F(0), F(0)]
    for a in (row for row in data if row.phase == 73):
        for b in (row for row in data if row.phase == 181):
            different = (a.norm > boundary) != (b.norm > boundary)
            totals[different] += (coefficient(a, signed)*coefficient(b, signed)
                                  * overlap(a, b, lo, hi))
    return totals


def middle_comparison(data, phase, start, lo, hi):
    active = [row for row in data if row.phase == phase and hit(row, start, lo, hi)]
    distinct = {row.norm for row in active}
    # The exercised nonzero separations are in the true band B < d < H-B:
    # X=337^600 implies log X>3000>3^7, hence log log X>7.
    assert 337 > 3**5 and 600*5 > 3**7
    total = F(0)
    for a in active:
        for b in active:
            if (a.residue != b.residue or a.anchor == b.anchor
                    or a.top_bottom[:2] == b.top_bottom[:2]):
                continue
            gap = abs(a.norm-b.norm)
            assert F(H, 6) < gap < F(H, 2)
            total += (-4 if a.residue == 3 else 1)*a.weight*b.weight
    return total, distinct


def main():
    boundary_rows = witnesses(73, 0, (41, 73), X//2)
    boundary = boundary_rows[0].norm
    assert {row.norm for row in boundary_rows} == {boundary}
    data = [
        *boundary_rows,
        *witnesses(73, 0, (41,), boundary-H//3),
        *witnesses(181, 0, (41,), boundary-H//4),
        *witnesses(181, 0, (73,), boundary-H//20),
        *witnesses(73, 0, (41,), boundary+H//10),
        *witnesses(73, 0, (73,), boundary+2*H//5),
        *witnesses(181, 0, (41,), boundary+H//8),
        *witnesses(181, 0, (73,), boundary+3*H//8),
        *witnesses(73, 3, (41,), boundary-H//10),
        *witnesses(181, 3, (73,), boundary+H//5),
    ]
    lo = boundary - F(5*H, 4) + F(1, 7)
    hi = boundary + F(H, 3) + F(1, 9)
    assert X//3 < lo < boundary-H < boundary < hi < X
    assert any(row.norm-H < lo < row.norm for row in data)
    assert any(row.norm-H < hi < row.norm for row in data)

    for signed in (False, True):
        same, different = split_integral(data, signed, lo, hi, boundary)
        experiments = {}
        for aligned in (False, True):
            integral = F(0)
            for bits in product((False, True), repeat=2):
                selected = [row for row in data if kept(row, bits, aligned, boundary)]
                expected = sum(split_integral(selected, signed, lo, hi, boundary))
                actual = mixed_by_time(selected, signed, lo, hi)
                assert actual == expected
                integral += actual/4
            experiments[aligned] = integral
        assert experiments[False] == different/4
        assert experiments[True]-experiments[False] == same/2
        if not signed:
            assert same > 0 and different > 0
        else:
            assert any(coefficient(row, True) < 0 for row in data)
            assert same != 0

    cuts = sorted({lo, hi, boundary-H, boundary, *(cut for row in data
                   for cut in (row.norm-H, row.norm) if lo < cut < hi)})
    probes = cuts + [F(a+b, 2) for a, b in zip(cuts, cuts[1:])]
    for bits in product((False, True), repeat=2):
        selected = [row for row in data if kept(row, bits, False, boundary)]
        for start in probes:
            phases = {row.phase for row in selected if hit(row, start, lo, hi)}
            if len(phases) == 2:
                assert boundary-H < start < boundary

    selected = [row for row in data if kept(row, (True, False), False, boundary)]
    crossing = boundary-F(H, 2)
    for phase in PHASES:
        score, distinct = middle_comparison(selected, phase, crossing, lo, hi)
        assert score > 0 and len(distinct) >= 2
    for start, active_phase in ((boundary-H, 73), (boundary, 181)):
        a, a_norms = middle_comparison(selected, active_phase, start, lo, hi)
        b, b_norms = middle_comparison(selected, 254-active_phase, start, lo, hi)
        assert a > 0 and len(a_norms) >= 2 and b == 0 and not b_norms
    for row in boundary_rows:
        assert [hit(row, z, lo, hi) for z in (
            boundary-H-F(1, 7), boundary-H, boundary-F(1, 7), boundary
        )] == [False, True, True, False]
    print("both phases: exact signed and positive mixed integrals on the original real cut")
    print("native controls: all complementary assignments exclude joint hits outside crossing")
    print("exact boundaries: one phase at either edge, with both labels of the boundary norm")
    print("PASS")


if __name__ == "__main__":
    main()
