"""Light offline controls, with opt-in join of an existing verbose #1058 ledger."""
from argparse import ArgumentParser
from ast import literal_eval
from collections import Counter
from bisect import bisect_left, bisect_right
from hashlib import sha1, sha256
from fractions import Fraction
from math import gcd, isqrt
from pathlib import Path
import json
import re
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
LEDGERS = ROOT / 'inputs/ledgers'
CERT = ROOT / 'sources/1061'
P = 11
KEY = (0, 7, 2, 2, 5)
ALPHA = (1, 47, 9, 0)
OLD979 = ((143,84,13,2,5),(0,0),(70,44,7,0,0),
          (36,4,0,0,0,0),(9,0,0,0),(38,0,7,0,0,0,0))
QUARTIC = {
    20: ('8fca97685eb78fe551e372712b575503970e553cce5ceaa23dc112bf18f8d858',
         ((14,5),(15,10),(28,3)), (22,11,0,22,0,0,0,22,22,22,0)),
    40: ('025cc306e358b6482b79e5b92bf4810cf211d3deacc70113b80432aab38849c4',
         ((14,4),(15,6),(28,8)), (11,)*11),
}

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(rows):
    return sha256((json.dumps(rows, separators=(',', ':'))+'\n').encode()).hexdigest()

def records(path, prefix):
    return [line.removeprefix(prefix) for line in path.read_text().splitlines()
            if line.startswith(prefix)]

def rows(path):
    result = []
    for line in records(path, 'C14 '):
        row = literal_eval(line.split(' Counter(', 1)[0])
        result.append((OLD979, *row) if len(row) == 6 else row)
    return result

def selector(ancestor):
    return (ancestor[-4][0], ancestor[-1][0])

def partition():
    inputs = LEDGERS / '972.out'
    classes = Counter()
    for fixture in records(inputs, f'CLASS {KEY} '):
        spec, count = fixture.rsplit(' ', 1)
        v = literal_eval(spec)
        require(v[0] == (0,1,0) and v[-1] == 11**23, 'old witness normalization')
        classes[v[-2]] += int(count)
    require(classes == {():1010, ((8,121),):176, ((9,11),):33, ((8,1331),):2},
            'source coverage')

    old = rows(LEDGERS / '979.out')
    middle = rows(LEDGERS / '1049.out')
    final = [rows(CERT / f'quartic{chart}.out')[0] for chart in QUARTIC]
    visible = old + middle + final
    require(len({(x[0], x[1]) for x in visible}) == 46, 'visible address uniqueness')
    tree = (LEDGERS / 'k50_m8.py').read_text()
    groups = literal_eval(re.search(r'^groups = (.*?)\nassert', tree, re.M | re.S)[1])
    m8 = {ancestor for group in groups for ancestor in group}
    require(len(m8) == 15 and len({selector(r[0]) for r in visible}) == 6
            and not m8.intersection(selector(r[0]) for r in visible), 'ancestor separation')
    require(sorted(Counter(r[0] for r in visible).values()) == [1,1,11,11,11,11],
            'visible family cardinalities')
    for member, count, volume, blocks in ((old,11,1,121),(middle,33,3,11),(final,2,2,1331)):
        require(len(member) == count and sum(x[-2] for x in member) == volume*11**13,
                'visible per-class mass')
        for row in member:
            require(row[3][-1] == blocks and sum(n for _,n in row[4]) == blocks
                    and sum(k*n for k,n in row[4]) == row[-2], 'histogram mass')

    nm8, wm8, *hashes = records(LEDGERS / 'm8-summary.txt', 'M8 ')[0].split()
    require(int(nm8) == 15*11 == 165 and int(wm8) == 25*11**36
            and 154*11**35+11*11**36 == int(wm8) and len(hashes)==2, 'M8 pinned summary')
    total = int(wm8) + sum(x[-2] for x in visible)*11**23
    n, count, joined = records(CERT / 'join-output.txt', 'K50 ')[0].split()
    require(sum(classes.values())==1221 and len(visible)+int(nm8)==int(n)==211
            and total==int(count)==31*11**36, 'combined count')
    print('K50 coverage', json.dumps(dict(old_candidates=1221, old_empty=classes[()],
          nonempty=int(n), visible_rows=len(visible), pinned_compact_rows=int(nm8),
          p14_weighted_count=total, pinned_canonical_sha256=joined)))
    return final, m8, hashes

def quartics(final):
    raw_api = runpy.run_path(str(ROOT/'inputs/raw-stack/cross.py'))
    raw, original_modular, closure, env = raw_api['chart'](14)
    anchor = raw_api['head'](ALPHA, closure, env, 14)
    for chart, row in zip(QUARTIC, final):
        path = CERT / f'quartic{chart}.out'
        block_sha, bad_digits, bank_survivors = QUARTIC[chart]
        number, bank, count, canonical, old_canonical = records(path, 'QUARTIC ')[0].split()
        require((int(number), int(bank), int(count)) == (chart, -1, 11**36), 'quartic receipt')
        require(row[3] == (0,1,0,12,4,1331) and row[4] == ((0,1210),(11**11,121))
                and row[-1] == block_sha, 'quartic projected-block pin')
        require(digest([row]) == canonical
                and digest([(*row[:4],11**11,11**23)]) == old_canonical, 'canonical gate SHAs')
        banks = [line.split() for line in records(path, 'BANK ')]
        require(len(banks) == 11 and sum(bank_survivors)==121
                and all(int(j)==i and int(n)==bank_survivors[i]*11**11
                        and re.fullmatch(r'[0-9a-f]{64}', h)
                        for i, (j,n,h) in enumerate(banks)), 'quartic bank readback')
        points = []
        for line in records(path, 'RAW90 '):
            kind = line.split()[0]
            q, t, v, h, tail, x = re.findall(r'\([^()]*\)|[0-9a-f]{64}',line)
            expected = () if kind == 'True' else bad_digits
            x_read, report = raw_api['probe'](
                raw, original_modular, ALPHA, literal_eval(v), 14, (0,1), expected, h)
            require(x_read == literal_eval(x) and len(literal_eval(q)) == len(literal_eval(t)) == 12,
                    'point readback')
            require(raw_api['key_from_physical'](x_read, anchor, closure['fc']) == KEY,
                    'physical K5(0)')
            require(x_read[0] == 1 and not any(raw_api['original'](x_read, 11**13, (0,1))),
                    'original 32 plus gauge at parent')
            # The published six-entry tail is the reduced gate, distinct from the raw original rows.
            require(len(literal_eval(tail)) == 6, 'reduced tail format')
            points.append(dict(kind=kind, **report))
        require([p['kind'] for p in points]==['False','True'], 'positive and negative pair')
        print('QUARTIC', json.dumps(dict(chart=chart, canonical_sha256=canonical,
            old_canonical_sha256=old_canonical, pinned_block_sha256=block_sha,
            bank_survivors=bank_survivors, raw=points)))
 
def factor(n, primes):
    odd = set()
    for p in primes:
        if p*p > n:
            break
        while n % p == 0:
            if p in odd:
                odd.remove(p)
            else:
                odd.add(p)
            n //= p
    return odd | ({n} if n > 1 else set())

def hclt():
    # Same target with two ways of computing the parity mask, all labelled pairs retained.
    X = 2048
    primes = [k for k in range(2, 2*X+1)
              if all(k%d for d in range(2,isqrt(k)+1))]
    H = Counter(3**c+5**d for c in range(8) for d in range(6) if 3**c+5**d <= X//2)
    require(H[28]==2 and 3**8>X//2 and 5**6>X//2, 'complete label box and repetition')
    odd = [set()] + [factor(n, primes) for n in range(1,2*X+1)]
    sample = {}
    require(2053-28==3**4*5**2 and 2050-28==2*3*337
            and not odd[2053-28] and 3 in odd[2050-28], 'even versus odd inert exponent')
    previous = None
    for a,b in ((1,4),(1,8)):
        cut = [p for p in primes if p%4==3 and p**b<=X**(b-a)]
        bitmap = [0]*(2*X+1)
        for p in cut:
            power = p
            while power <= 2*X:
                for k in range(power, 2*X+1, power):
                    bitmap[k] ^= 1 << p
                power *= p
        inert = set(cut)
        direct = [sum(m for h,m in H.items() if not (odd[n-h]&inert)) for n in range(X,2*X+1)]
        replay = [sum(m for h,m in H.items() if not bitmap[n-h]) for n in range(X,2*X+1)]
        require(direct==replay, 'prime-valuation enumeration versus powers XOR')
        if previous is not None:
            require(all(s<=t for s,t in zip(direct,previous)), 'smaller delta, stronger literal filter')
        previous = direct
        witness = next((n,h,sorted(p for p in odd[n-h] if p%4==3))
                       for n in range(X,2*X+1) for h in H if not bitmap[n-h]
                       and any(p%4==3 for p in odd[n-h]))
        sample[f'{a}/{b}'] = dict(cutoff_prime=cut[-1], inert_primes=len(cut),
            minimum=min(direct), maximum=max(direct), digest=digest(direct),
            bad_count_at_literal_threshold_4=sum(q<4 for q in direct),
            filter_survivor_with_odd_large_inert=witness,
            collision_positive=(2053,28,H[28]), collision_negative=(2050,28,H[28]))
    # Independent count of the moving-cutoff bad tail by the two exact prime intervals.
    large = [p for p in primes if p>X//2 and p%4==3]
    moving = []
    for n in range(X,2*X+1):
        for h,multiplicity in H.items():
            v = n-h
            inert_odd = {p for p in odd[v] if p%4==3}
            if inert_odd and min(inert_odd)>X//2:
                require(len(inert_odd)==1 and v//next(iter(inert_odd)) in (1,2),
                        'unique large prime times 1 or 2')
                moving.extend([v]*multiplicity)
    def window(l,r):
        return bisect_right(large,r)-bisect_left(large,l)
    from_windows = sum(m*(window(X-h,2*X-h)+window((X-h+1)//2,(2*X-h)//2))
                       for h,m in H.items())
    require(len(moving)==from_windows and {v%2 for v in moving}=={0,1}, 'moving exact incidence')
    print('1071 independent moving cutoff',json.dumps(dict(X=X,z=X//2,labels=H.total(),
          bad_incidences_odd_factor=len(moving),bad_incidences_prime_windows=from_windows)))
    print('HC-LT', json.dumps(dict(X=X, n_tested=X+1, labels=H.total(), unique_values=len(H), controls=sample)))
    # Independent integer test of the angular obstruction in the two actual fixture rows.
    V, W, Y, left = 400000, 30000, 204816885, 204417885
    k = tuple(Y-z for z in (204805393,204788211))
    phases = tuple((2*(Y-left)-2*j)%V for j in k)
    require(phases==(375016,340652) and 12*abs(k[0]-k[1])<V and 12*W<V, 'short same-sign arc')
    for root in (204742197-607180377,204742197-1156051911):
        require(0<(Y-root)%V<V//2, 'both sine factors strictly positive')
    print('1062 independent phase', k, phases, abs(phases[0]-phases[1]))

def companions():
    # Direct trial division on just the literal exposed slots. The Node replay
    # separately finds both left addresses and checks both complete hard-gated tuples.
    X = 10**12
    labels = (32, 3**11+5**9)
    c, W, D = 17, 15120, 3146351
    w = (labels[1]-labels[0])//4

    def target(p, r):
        return 4*c*p*r+labels[0]

    def accept(p, r):
        n = target(p,r)
        return (X<n<=2*X and n%216==4 and all((n-h)%16==4 and gcd(n-h,35)==1 for h in labels)
                and 8*c*p*r>2*X-labels[0] and gcd(p*r,c*w)==1
                and all(r%j for j in range(2,isqrt(r)+1)))

    def list_slot(p, e):
        modclass = ((D*e+w)//c)%W
        mx = (2*X-labels[0])//(4*c*p)
        return tuple(r for r in range(p+1,mx+1) if p*r%W==modclass and accept(p,r))

    fixtures = ((150827,144779,181499,(154823,169943,185063,200183)),
                (157189,160877,184837,(165041,180161)))
    masses = []
    for p,q,r,us in fixtures:
        require(list_slot(p,82231)==(r,) and list_slot(q,142819)==us, 'companion slot enumeration')
        for u in us:
            omega3 = sum(z%4==3 for z in (p,q,r,u))
            require(p%4==r%4 and q%4==u%4 and (-1)**(omega3//2)==1
                    and r%W!=u%W, 'fixed product sign and residue veto')
        masses.append(sum(Fraction(1,r*u) for u in us))
    mass = -sum(a*a for a in masses)
    p,q,r,us = fixtures[0]
    swaps = [(u,p*u%W,q*r%W,target(p,u),target(q,r)) for u in (us[0],us[-1])]
    require(swaps==[(154823,9421,14281,1587901226260,1786852573060),
                    (200183,9421,14281,2053124091220,1786852573060)]
            and (p*r%W,q*us[0]%W)==(8233,6397), 'literal swapped-gate controls')
    print('1066 independent slots',json.dumps(dict(original_class=(8233,6397), original_counts=[4,2],
        signed_mass=str(mass), swaps=swaps)))

def optional_join(m8_path, m8, hashes):
    block = rows(m8_path)
    require(len(block)==165 and Counter(selector(r[0]) for r in block)=={s:11 for s in m8}
            and sum(r[-2] for r in block)==25*11**13, 'verbose #1058 contract')
    require(digest(sorted(block))==hashes[0], 'complete #1058 p14 digest')
    old_m8 = [(*r[:4],11**10,11**23) for r in block]
    require(digest(sorted(old_m8))==hashes[1], 'complete #1058 p13 digest')
    result = subprocess.check_output([sys.executable, '-I', '-S', '-B',
        str(CERT/'join50.py'), str(LEDGERS/'979.out'), str(LEDGERS/'1049.out'),
        str(m8_path), str(CERT/'quartic20.out'), str(CERT/'quartic40.out')])
    require(result==(CERT/'join-output.txt').read_bytes(), 'canonical full join output')
    print('Full supplied-row join:',result.decode().strip())

def main():
    argp = ArgumentParser()
    argp.add_argument('--m8-rows', type=Path, help='existing verbose #1058 C14 receipts, concatenated')
    args = argp.parse_args()
    source_map = json.loads((ROOT/'source-map.json').read_text())
    for meta in source_map:
        data = (ROOT/meta['file']).read_bytes()
        require(sha1(b'blob '+str(len(data)).encode()+b'\x00'+data).hexdigest()==meta['blob'],
                f"source blob {meta['file']}")
    manifest = json.loads((ROOT/'manifest.json').read_text())
    for name, expected in manifest.items():
        require(sha256((ROOT/name).read_bytes()).hexdigest()==expected, f'manifest {name}')
    final, m8, hashes = partition()
    quartics(final)
    hclt()
    companions()
    if args.m8_rows:
        optional_join(args.m8_rows, m8, hashes)
    else:
        print('211-row SHA replay pending verbose #1058 C14 rows; source join result pinned.')

if __name__ == '__main__':
    main()
