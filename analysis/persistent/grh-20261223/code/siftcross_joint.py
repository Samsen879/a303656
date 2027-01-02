# Replay: TMPDIR="$PWD/.work" python3 -I -B -S code/siftcross_joint.py
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import ceil, floor, gcd
from pathlib import Path

S = 10**18
T = 10**12


def lines(p):
    # Primitive one-dimensional submodules for three small prime powers.
    Q = p**3
    family = []
    for d in (p, p*p, Q):
        for x, y in ([(1, k) for k in range(d)]+[(p*k, 1) for k in range(d//p)]):
            assert gcd(x, y, d) == 1
            pts = {(x*i % d, y*i % d) for i in range(d)}
            lift = {(x+i*d, y+j*d) for x, y in pts for i in range(Q//d) for j in range(Q//d)}
            assert len(lift)*d == Q*Q
            family.append((d, pts, lift))
    total = 0
    for (d, v, a), (e, w, b) in combinations_with_replacement(family, 2):
        assert e%d == 0
        beta = len(v & {(x%d, y%d) for x, y in w})
        score = F(len(a & b)*d, Q*Q)
        assert 0 <= score == F(beta, e) <= F(beta, d) <= 1
        if v == w:
            assert score == 1
        total += 1
    print("lines", p, len(family), total)


def main():
    lines(3)
    lines(5)
    data = [s.split() for s in Path("code/receipts/sharednorm.txt").read_text().splitlines()]
    q = F(next(int(r[3]) for r in data if r[:2] == ['cost', '10']), S)
    d = F(next(int(r[2]) for r in data if r[:2] == ['test', '10']), S)
    v, z = (F(int(i), S) for i in next(r[4:6] for r in data if r[:3] == ['joint', '10', 'delta']))
    assert 0 < v < z < q < F(4, 1000)
    l = F('0.000095757180879718')
    a = F('0.000915824368320')
    U, V, Z = F(4, 3), F(7, 2), F(3, 20)
    assert V > U > 0 and Z > 0
    slope = (1+1/V)/(2*Z)
    const = d-l-(Z*Z+q+a+a/U+U*(z-v)+V*v)/(2*Z)
    assert slope == F(30, 7)
    print("budget", q, d, v, z, slope, const, floor(const*S))
    for r in Path("code/receipts/siftcross_prices.txt").read_text().splitlines():
        t = r.split()
        if t[:1] == ['tariff']:
            name = t[1]
            high = F(int(t[2]), S)
            if name in "AB":
                for rho, b in enumerate(('0.000328325140524560', '0.000942107622481467')):
                    price = F('0.002582081883016219')+F(b)+high
                    assert (price*S).denominator == 1 and slope*price < const
                    print('joint', 'whole', 4096, name, rho, ceil(price*S), floor((const-slope*price)*T))
        if t[:1] == ['price']:
            name, k, tag, col, _, cost, _ = t[1:]
            amount = const-slope*F(int(cost), S)
            assert amount > 0
            print('joint', name, k, tag, col, cost, floor(amount*T))


if __name__ == '__main__':
    main()
