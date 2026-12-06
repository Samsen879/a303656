#!/usr/bin/env python3
"""Draw the deterministic cross-check sample from the pass-1 ledger.

  python3 sample_crosscheck.py ledger.jsonl --parts 3 --rate 0.08 --seed 20261205 --out crosscheck_parts.json

Always included: every row with status SPINE_CANDIDATE, SUPERSEDED, DUPLICATE or DRIFT.
Plus a random `rate` fraction (at least 3) of the remaining rows of each route. Parts are balanced by route;
--parts 0 chooses ceil(sample / 120) parts.
"""
import argparse, collections, json, random
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import ledger_lib as L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ledger'); ap.add_argument('--parts', type=int, default=3); ap.add_argument('--rate', type=float, default=0.08)
    ap.add_argument('--seed', type=int, default=20261205); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    rows = L.load_jsonl(a.ledger)
    must = [r['pr'] for r in rows if r['status'] in ('SPINE_CANDIDATE', 'SUPERSEDED', 'DUPLICATE', 'DRIFT')]
    rest = collections.defaultdict(list)
    for r in rows:
        if r['pr'] not in set(must):
            rest[r['route']].append(r['pr'])
    rng = random.Random(a.seed); pick = list(must)
    for route in sorted(rest):
        prs = sorted(rest[route]); k = min(len(prs), max(3, round(a.rate * len(prs))))
        pick += rng.sample(prs, k)
    route_of = {r['pr']: r['route'] for r in rows}
    pick = sorted(set(pick), key=lambda n: (route_of[n], n))
    k = a.parts if a.parts > 0 else max(1, -(-len(pick) // 120))
    parts = {f'P{i + 1}': [] for i in range(k)}
    for i, n in enumerate(pick):
        parts[f'P{i % k + 1}'].append(n)
    json.dump({'seed': a.seed, 'rate': a.rate, 'n_must': len(set(must)), 'n_total': len(pick),
               **{k: sorted(v) for k, v in parts.items()}}, open(a.out, 'w'), indent=1)
    print('sample', len(pick), 'must', len(set(must)), {k: len(v) for k, v in parts.items()})


if __name__ == '__main__':
    main()
