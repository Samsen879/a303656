# Replay: TMPDIR="$PWD/.work" python3 -I -B -S code/siftcross.py
from fractions import Fraction as F
from pathlib import Path
from itertools import combinations
from math import ceil, floor
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from siftcost import A, T, PP, B2, constants, edge, printed

P = [11, 13, 17, 19, 23, 29, 31, 37, 41]
den = 1 << 216


def rows(name):
    return [line.split() for line in Path("code/receipts/"+name+".txt").read_text().splitlines()]


def sweep(name):
    t = rows(name)
    assert t[0] == 'groups 172 labels 1077818 bits 216'.split()
    return t[1:]


def readprices():
    expected = {(35, 1, 1)} | {(35, p, 0) for p in P} | {
        (1, p*q, 1) for p, q in combinations(P, 2)}
    one, both, cut = {}, {}, {}
    d = {}
    for tag, *z in sweep("siftcross"):
        a = list(map(int, z))
        if tag == "sieve":
            m, r, h, up, v = a
            d[m, r, h, up] = v
        else:
            m, v, rounded = a
            assert tag == "combined" and rounded == ceil(F(v*T, den))
            assert {(r, h, u) for j, r, h, u in d if j == 0} == expected
            val = sum((2*u-1)*v for (j, r, h, u), v in d.items() if j == 0 or j == m)
            assert v == val
            one[m] = F(v, den)
    assert len(d) == 66
    d = {}
    for tag, *z in sweep("siftcross_pair"):
        a = list(map(int, z))
        if tag == "sieve":
            r, h, up, *vals = a
            assert len(vals) == 3
            d[r, h, up] = vals
        else:
            m, v, rounded = a
            assert tag == "combined" and rounded == ceil(F(v*T, den))
            assert set(d) == expected
            start = {7: 0, 11: 1, 241: 2}[m]
            assert v == sum((2*u-1)*sum(w[start:]) for (r, h, u), w in d.items())
            both[m] = F(v, den)
    d = {}
    profit = [0, 0, 0]
    for tag, block, *z in sweep("siftcross_dual"):
        j = int(block)
        if tag == "block":
            assert z[0] == "sieve"
            r, h, up, *v = map(int, z[1:])
            assert r == 35 and len(v) == 3 and ((h == 1 and up == 0) or (h in P and up == 1))
            d[j, h] = v
        else:
            assert tag == "rebate"
            for i, v in enumerate(map(int, z)):
                assert v == d[j, 1][i]-sum(d[j, p][i] for p in P)
                profit[i] += max(0, v)
    assert set(d) == {(j, p) for j in [5, 7]+P for p in [1]+P}
    print("refund", *(floor(F(q*T, den)) for q in profit))
    for i, m in enumerate((7, 11, 241)):
        cut[m] = both[m]-F(sum(profit[i:]), den)
    values = {}
    for m in (7, 11):
        extra = F(4, 11)*F('2.068024882948566')/250**2
        values[m] = (cut[m]+2*one[m]+extra, cut[m])
        print('private', m, printed(both[m]), floor((both[m]-cut[m])*T),
              printed(one[m]), printed(extra), *(printed(v) for v in values[m]))
    for row in rows('siftcross_block'):
        if row[0] == 'bits':
            assert row == "bits 214 groups 172 cap 342".split()
        else:
            assert row[0] == 'block'
            b, x, y, left, right = map(int, row[1:])
            a = tuple(F(t, 1 << 214) for t in (x, y))
            assert list(map(printed, a)) == [left, right]
            print('fixed', b, left, right)
            values[b] = a
    return values


def cumulative():
    smooth = {int(y): [F(int(a), T), F(int(b), T)]
              for tag, y, a, b, *z in rows('siftcost') if tag == 'smooth'}
    assert list(smooth) == PP
    return {p: x[0] for p, x in smooth.items()}, {p: x[1] for p, x in smooth.items()}


def angular(smooth, joint, small=False):
    # Algebraic summation by parts of cumulative bounds.
    start = 13 if small else 1
    a0 = F(3, 4) if joint == 2 else F(1)
    c = [F(1), F(7, 12), F(1, 2)][joint]
    prev = smooth[start]
    val = prev if small else prev*(a0+(1-a0)/4)
    for p in PP+[251]:
        if p <= start:
            continue
        cur = smooth[p] if p < 251 else A
        val += (cur-prev)*(F(1, 4) if p == 3 else c/(p+1))
        prev = cur
    return val


def pay(m, steps, inner=False):
    assert steps[0][0] == 0 and steps[0][1] >= 4
    last, level, charge = F(0), -1, F(0)
    for b, k in steps:
        a = F(1, 2**k) if k >= 2 else F(250, 499)
        assert k >= 1 and a > last and b > level
        key = b if b else 7 if k == 4 else 11
        charge += (a-last)*m[key][int(inner)]
        last, level = a, b
    return charge


def rates():
    m = readprices()
    g, tail = cumulative()
    p, p0, _, diag, _ = constants()
    ed = edge()
    print("mean", *(printed(angular(g, j)) for j in range(3)))
    print("tail", *(printed(angular(tail, j, True)) for j in range(3)))
    print("nonzero", *(printed(p0[k]-diag) for k in (256, 1024, 4096)))
    return m, g, tail, p, p0, diag, ed



profiles = {
    'A': [(0, 4)],
    'B': [(0, 4), (214, 1)],
    'C': [(0, 5), (85, 4), (193, 3), (214, 1)],
    'D': [(0, 5), (107, 4), (171, 3), (193, 2), (225, 1)],
    'E': [(0, 6), (85, 4), (171, 3), (214, 2), (225, 1)],
    'F': [(0, 7), (107, 5), (150, 4), (193, 3), (214, 1)],
    'G': [(0, 7), (150, 6), (171, 5), (193, 4), (214, 3), (225, 1)],
    'H': [(0, 9), (85, 7), (150, 6), (171, 5), (193, 4), (214, 3), (225, 1)],
}


def main():
    m, g, h, p, p0, diag, outer = rates()
    for name, steps in profiles.items():
        hi, inside = pay(m, steps), pay(m, steps, True)
        print("tariff", name, printed(hi), printed(inside))
    checks = [
        ('whole', 1024, 'A', 0), ('whole', 1024, 'B', 0),
        ('whole', 4096, 'C', 0), ('whole', 4096, 'D', 1),
        ('whole', 4096, 'D', 2), ('whole', 4096, 'E', 1),
        ('whole', 4096, 'E', 2), ('whole', 4096, 'F', 1),
        ('whole', 4096, 'H', 1), ('outer', 4096, 'F', 2),
        ('Dcost', 4096, 'G', 1), ('Dcost', 4096, 'G', 2),
        ('Dcost', 4096, 'H', 1), ('Dcost', 4096, 'H', 2),
    ]
    for mode, k, name, j in checks:
        ae = outer[36, 160, 235]
        step = profiles[name]
        t = pay(m, step, mode != 'whole')
        if mode == 'Dcost':
            delta = F(96, 97)*(ae[3]+angular(h, j, True)+t)
            cost = p+delta
            leading = printed(delta)
        else:
            cost = p0[k]-diag+t+(angular(g, j) if j else g[1])
            if mode == 'outer':
                cost += ae[1]
            leading = 0
        print("price", mode, k, name, j, leading, printed(cost),
              floor(B2*T)-printed(cost))
        assert printed(cost) < floor(B2*T)


if __name__ == '__main__':
    main()
