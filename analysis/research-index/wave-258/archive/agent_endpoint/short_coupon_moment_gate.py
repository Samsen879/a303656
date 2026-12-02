"""Exact coupon/pencil inverse-moment gate; Python standard library only.

The two pinned finite inputs and their geometric meaning are documented in
COUPON_INVERSE_MOMENT_PROOF.md.  No floating-point value enters an assertion.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from hashlib import sha256
from math import prod
import csv, gzip, json, sys

D = Path(__file__).resolve().parent
r = int(sys.argv[1]) if len(sys.argv) > 1 else 10
assert r in (2, 3, 9, 10, 11)
GRID = 10**40
blob = (D / 'sf35803_extension_certificate.json.gz').read_bytes()
assert sha256(blob).hexdigest() == '3700141f7ecac7b7cc20e4e4f0a1e304e841a0b994e347ec8b8975cead04e540'
ledger = json.loads(gzip.decompress(blob))
def up(x): return -(-x.numerator // x.denominator)

def coupon(ps, ell):
    a, den = [1], 1
    assert len(ps) < ell
    for p in ps:
        b = [0] * (len(a) + 1)
        for j, v in enumerate(a):
            assert p >= ell and j < ell
            b[j] += v * (p - ell + j)
            b[j + 1] += v * (ell - j)
        a, den = b, den * p
    assert sum(a) == den
    assert sum(v * (ell - j) for j, v in enumerate(a)) == ell * prod(p - 1 for p in ps)
    U = prod(F(p, p - 1) for p in ps)
    return U**(-r) * F(ell**r, den) * sum(F(v, (ell - j)**r) for j, v in enumerate(a))

def pencil(C):
    ell, h, ps = C['ell'], C['survivors_lower'], C['rows']
    assert 0 < h <= ell**2 and len(ps) == len(set(ps))
    mixed = {a['p']: a['nonzero_max'] for a in C['mixed']}
    a, den = {0: 1}, 1
    for p in ps:
        if p in mixed:
            m = mixed[p]
            assert 0 < m < ell
            z, base = defaultdict(int), p * m
            z[0] = p * m - m - ell**2 + ell
            z[m] += ell**2 - ell
            z[ell] += m
        else:
            z, base = {0: p - ell, ell: ell}, p
        assert min(z.values()) >= 0 and sum(z.values()) == base
        assert F(sum(k * v for k, v in z.items()), base) == F(ell**2, p)
        b = defaultdict(int)
        for k, v in a.items():
            for j, w in z.items(): b[k + j] += v * w
        a, den = dict(b), den * base
    assert sum(a.values()) == den
    t = ell**2 - h
    V = sum(F(v, (ell**2 - k)**r) if k <= t else
            F(v, h**r) * (1 + F(r * (k - t), h)) for k, v in a.items())
    return prod(F(p - 1, p)**r for p in ps) * F(ell**(2*r), den) * V

seed, seen, ticks, blocks = [7, 19, 31, 11, 71], [], GRID, []
for move in reversed(ledger['moves']):
    ps = [p for p in sorted(move['rows']) if p % 4 == 3]
    if not ps: continue
    if set(ps) & set(seed):
        assert len(ps) == 1 and ps == [seed[len(seen)]]
        seen += ps
        continue
    assert seen == seed
    if 'block' in move:
        assert sorted(move['certificate']['rows']) == ps
        factor = pencil(move['certificate'])
        blocks.append(move['certificate']['ell'])
    else:
        factor = coupon(ps, move['ell'])
    assert factor >= 1
    ticks = up(ticks * factor)
assert seen == seed and sorted(blocks) == [13, 17, 19, 23]
m_min = F(1095, 1575) / F(2268000, 3220063)
M = F(ticks, GRID) / m_min**r

tables, hist = [{} for _ in range(216)], defaultdict(int)
for row in csv.DictReader((D / 'winner_bitset.csv').open()):
    s, j, k, w, kap = (int(row[z]) for z in ('slice', 'phase', 'k', 'count', 'kappa'))
    assert 0 <= s < 216 and 0 <= j < 36 and 1095 <= k <= 1575 and w > 0
    assert kap == (1, 2, 2, 0, 1, 2, 0, 0)[(s - pow(3, j // 18, 8) - pow(5, j % 18, 8)) % 8]
    assert kap in (1, 2)
    code = j * 1576 + k
    assert code not in tables[s]
    tables[s][code], hist[k, kap] = w, hist[k, kap] + w
digest = sha256()
for table in tables:
    assert sum(table.values()) == 3220063
    for code, w in sorted(table.items()): digest.update(f'{code}:{w};'.encode())
    digest.update(b'\n')
assert digest.hexdigest() == '265555016f9e1546241563f1307c0c388a9a5d33f17f37914730942151e167f0'
kappa_power = 2 if r in (2, 3) else r
H = F(up(F(sum(w * up(GRID * F(1095, k)**r / kap**kappa_power) for (k, kap), w in hist.items()), 216 * 3220063)), GRID)
if r == 11:
    assert M < 1515 and H < F(127, 5000)
    assert F(1515) * F(127, 5000) < F(77, 2)
    print('PASS: M11 < 1515; H11 < 127/5000; K11 < 77/2')
elif r == 10:
    assert M < 151 and H < F(19, 600)
    assert F(151) * F(19, 600) == F(2869, 600) < F(24, 5)
    print('PASS: M10 < 151; H10 < 19/600; K10 < 2869/600 < 24/5')
elif r == 9:
    assert M < 30 and H < F(1, 25)
    print('PASS: M9 < 30; H9 < 1/25; K9 < 6/5')
elif r == 2:
    assert M < F(113, 100) and H < F(153, 500)
    assert F(113, 100) * F(153, 500) < F(7, 20)
    print('PASS: M2 < 113/100; H22 < 153/500; E[kappa^-2 S_Y^-2] < 7/20')
else:
    assert M < F(51, 40) and H < F(121, 500)
    assert F(51, 40) * F(121, 500) < F(31, 100)
    print('PASS: M3 < 51/40; H32 < 121/500; E[kappa^-2 S_Y^-3] < 31/100')
print('Outward values (display only):', float(M), float(H), float(M * H))
