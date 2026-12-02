#!/usr/bin/env python3
"""Verify frozen inputs, receipts, analytic budget arithmetic and exact rounding."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha1, sha256
import json
from math import gcd, isqrt, prod
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
DEN = 10**18
EXPECTED = [
    [224919250630854, 227614963118998, [23, 131]],
    [224885250841748, 227577731963238, [23, 131]],
    [224885250841757, 227577731963248, [23, 131]],
    [224885250845665, 227577731966424, [23, 131]],
]


def need(value, message):
    if not value:
        raise SystemExit(message)


def read_json(path):
    return json.loads((ROOT / path).read_bytes())


def ceil(x):
    return -(-x.numerator // x.denominator)


def double_anchor_controls():
    window_lo, window_hi, height = 204741197, 204817885, 75000
    shift = (3**11 + 5**9 - 3**3 - 5)//4
    intercept, slope = 3146351, 2827440
    forms = []
    for exponent in (82231, 102427, 122623, 142819):
        raw_a, raw_b = intercept*exponent+shift, slope*exponent
        content = gcd(raw_a, raw_b)
        forms.append((raw_a//content, raw_b//content))
    left = (109589, 118369, 133633, 143509)
    rights = ((117329, 152729, 147229, 143291), (114041, 152729, 147229, 143291))
    answer = []
    a, b = forms[0]
    for right in rights:
        p, q = left[0], right[0]
        primes = left+right
        need(len(set(primes)) == 8 and all(
            r > height and all(r % d for d in range(2, isqrt(r)+1)) for r in primes),
            'anchor primality or distinctness')
        rp, rq = -a*pow(b,-1,p)%p, -a*pow(b,-1,q)%q
        candidates = []
        first = window_lo+1+(rp-window_lo-1)%p
        for z in range(first, window_hi+1, p):
            k = (rq-z)%q
            if 0 < k < height and z+k <= window_hi:
                candidates.append((z,k))
        need(len(candidates) == 1, 'anchor uniqueness in hard window')
        z,k = candidates[0]
        fz, fy = a+b*z, a+b*(z+k)
        g = gcd(fz,fy)
        m, n = fz//(g*p), fy//(g*q)
        need(g == gcd(fz,k) and gcd(m*p,n*q) == 1 and n*q-m*p == b*(k//g)
             and p%n == (-b*(k//g)*pow(m,-1,n))%n
             and p%b == (a*pow(g*m,-1,b))%b and b%4 == 0 and p*q%4 == m*n%4
             and g*m*n > window_hi-window_lo, 'anchor switching congruence')
        hits = sum((a0+b0*x)%r == 0 for x, side in ((z,left),(z+k,right))
                   for (a0,b0),r in zip(forms,side))
        sign = (-1)**sum(r%4 == 3 for r in primes) if hits == 8 else 0
        answer.append([z,k,hits,sign,g,m,n,g*m*n])
    return answer


def seed_reciprocal_check(exact, mass, grid, c, d, e, k_base):
    primes = (43,127,211,631,883)
    previous = prod(1+F(p-(7-j),p*p*(6-j)) for j,p in enumerate(primes))
    k5 = k_base / previous
    scale = 10**24
    alpha, beta = F(e,scale-e), F(c-d,scale-e)
    k = exact['k']
    peaks = []
    for p in primes:
        left = [pow(3,2*u,p) for u in range(315)]
        right = [pow(5,5+18*v,p) for v in range(35)]
        peaks.append(max(Counter((a+b)%p for a in left for b in right).values()))
    d5 = prod(F(p-1,p) for p in primes)
    ell = (1-sum(min(F(1,7),F(x,7*k)) for x in peaks))/d5
    s0 = F(k*mass,1575*2268000)
    lo, hi = (F(exact['V_'+side]) for side in ('lo','hi'))
    scores = []
    for v in (lo,hi):
        z = alpha+beta*k5*(1+v/ell)/s0
        scores.append(grid*z/(1+z))
    lower, upper = scores
    need([lower.numerator//lower.denominator,ceil(upper)] == exact['seed_scores'][1:3],
         'independent exact reciprocal and seed score rounding')
    return {'K5':str(k5),'alpha':str(alpha),'beta':str(beta),
            'native_seed_ell':str(ell),'native_seed_S0':str(s0)}


def main():
    manifest = read_json('manifest.json')
    actual_files = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()}
    need(actual_files == {*manifest['sha256'], 'manifest.json'}, 'unexpected bundle contents')
    for path, target in manifest['sha256'].items():
        need(sha256((ROOT / path).read_bytes()).hexdigest() == target, path)
    index = read_json('source-map.json')
    unique_blobs = {x['file']: x['blob'] for x in [*index['sources'], index['baseline']]}
    need(set(unique_blobs) == {p for p in actual_files if p.startswith('sources/')},
         'wrong frozen source coverage')
    for path, target in unique_blobs.items():
        data = (ROOT / path).read_bytes()
        need(sha1(f'blob {len(data)}\0'.encode() + data).hexdigest() == target, path)

    for name, meta in manifest['receipts'].items():
        receipt = read_json('receipts/' + meta)
        need(receipt['exit_code'] == 0, name)
        for stream in ('stdout', 'stderr'):
            data = (ROOT / f'receipts/{name}.{stream}').read_bytes()
            need(sha256(data).hexdigest() == receipt[stream + '_sha256'], f'{name}.{stream}')

    dyadic = [sum((x*x+y*y)%8 == r for x in range(8) for y in range(8))
              for r in range(8)]
    need(dyadic == [8*x for x in (1,2,2,0,1,2,0,0)], 'exact mod-8 norm kernel')

    table = read_json('receipts/formula-results.json')
    rows = table['sums_by_slice']
    mass = table['seed_mass_per_slice']
    grid = table['scale']
    need((mass, grid, table['selectors'], len(rows)) == (3220063, 10**20, 114, 216),
         'wrong slice table dimensions')
    need(all(len(row) == 4 and 0 < row[1] <= row[2] < row[0] and row[2] <= row[3]
             for row in rows), 'violation in a slice')
    computed = []
    for column, values in enumerate(zip(*rows)):
        lo = column == 1
        avg = F(DEN * sum(values), len(rows) * mass * grid)
        maximum = F(DEN * max(values), mass * grid)
        round_bound = (lambda x: x.numerator // x.denominator) if lo else ceil
        computed.append([round_bound(avg), round_bound(maximum),
                         [i for i, x in enumerate(values) if x == max(values)]])
    need(computed == table['bounds_1e18'] == manifest['bounds_1e18'] == EXPECTED, 'bounds')
    exact = table['exact_seed_control']
    need(exact['k'] == 1341 and F(exact['V_lo']) <= F(exact['V_exact']) <= F(exact['V_hi'])
         and F(exact['V_exact']) == F(8443569536215234231674973, 98767908235762305225436800000),
         'independent seed enclosure')

    original = (ROOT / 'receipts/367-original.stdout').read_text()
    frozen = (ROOT / 'sources/367/root.log').read_text()
    need(original == frozen, 'pinned original stdout')
    for i, (whole, fixed, worst) in enumerate(computed):
        need(f'{i} {whole} {fixed} {worst}' in original.splitlines(), 'original upper vs independent')
    need(f"score tables sha256 {table['score_tables_sha256']}" in original, 'score table digest')

    tail = (ROOT / 'receipts/238-tail.stdout').read_text()
    need(re.search(r'W, complete tail at 10\^18: (\S+) (\d+)', tail).groups()
         == ('15305854750480927/11192360000000000000', '272962975397210'), 'base tail')
    c = 272962975397210 * 10**6 - 483167440949741586 - 707733677133521834
    d, e = map(int, re.search(r'fresh rows, D, E: 38137 (\d+) (\d+)',
                             (ROOT / 'receipts/327.stdout').read_text()).groups())
    need([c, d, e] == manifest['tail_numerators_1e24'] and 0 < d < c < 10**24 and 0 < e < 10**24,
         'derived terminal tail budgets')
    finite = (ROOT / 'receipts/326.stdout').read_text()
    need(f'rows, reduction: 66 {483167440949741586 + 707733677133521834}' in finite, 'finite reductions')
    inverse = (ROOT / 'receipts/238-inverse.stdout').read_text().split()
    need(F(int(inverse[-2]), 10**40) < F(1134736, 10**6)
         and F(inverse[-1]) == F(15007470831624601, 14371504259765625), 'inverse product')
    stage = seed_reciprocal_check(exact,mass,grid,c,d,e,F(inverse[-1]))
    need(stage == manifest['derived_rationals'], 'derived rational constants')


    controls = [list(map(int, row.split())) for row in
                (ROOT / 'receipts/1018.stdout').read_text().splitlines()]
    need(len(controls) == 2 and [row[:5] for row in controls] ==
         [[204742197, 74688, 8, -1, 1], [204742197, 74765, 5, 0, 1]], 'double anchor controls')
    need(controls == double_anchor_controls(), 'independent double anchor replay')
    need(2*3748+5256-2*4282-800 == 3388, 'length exponent')
    print(f'PASS: {len(unique_blobs)} pinned blobs, {len(manifest["receipts"])} replay receipts, '
          '216 slices and exact directional rounding')
    print(f'#367: {computed[2][0]}/{DEN} overall, {computed[2][1]}/{DEN} fixed mod 216')


if __name__ == '__main__':
    main()
