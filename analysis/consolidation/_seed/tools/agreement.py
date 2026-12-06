#!/usr/bin/env python3
"""Compare pass-1 ledger rows with pass-2 (blind) rows; write agreement statistics and disputes.

  python3 agreement.py ledger.jsonl 'analysis/consolidation/K02-*/rows_pass2.jsonl' --out-dir OUT
"""
import argparse, collections, glob, json
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import ledger_lib as L

FIELDS = ['route', 'status', 'claim_type', 'polarity']


def jac(a, b):
    a, b = set(a or []), set(b or [])
    return 1.0 if not a and not b else len(a & b) / len(a | b)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ledger'); ap.add_argument('pass2_glob'); ap.add_argument('--out-dir', required=True)
    a = ap.parse_args()
    p1 = {r['pr']: r for r in L.load_jsonl(a.ledger)}
    p2 = {r['pr']: r for path in sorted(glob.glob(a.pass2_glob)) for r in L.load_jsonl(path)}
    agree = collections.Counter(); per_route = collections.defaultdict(collections.Counter); disputes = []
    jd, js = [], []
    for n, r2 in sorted(p2.items()):
        r1 = p1.get(n)
        if not r1:
            continue
        diff = [f for f in FIELDS if r1.get(f) != r2.get(f)]
        spine_diff = (r1.get('status') == 'SPINE_CANDIDATE') != (r2.get('status') == 'SPINE_CANDIDATE')
        for f in FIELDS:
            agree[f] += r1.get(f) == r2.get(f)
            per_route[r1.get('route')][f] += r1.get(f) == r2.get(f)
        per_route[r1.get('route')]['n'] += 1
        jd.append(jac(r1.get('depends_on_prs'), r2.get('depends_on_prs')))
        js.append(jac(r1.get('supersedes'), r2.get('supersedes')))
        if diff or spine_diff:
            disputes.append({'pr': n, 'fields': diff, 'spine_disagreement': spine_diff,
                             'pass1': {k: r1.get(k) for k in L.SEMANTIC_FIELDS},
                             'pass2': {k: r2.get(k) for k in L.SEMANTIC_FIELDS}})
    m = len([n for n in p2 if n in p1])
    res = {'compared': m, 'agreement': {f: round(agree[f] / m, 4) if m else None for f in FIELDS},
           'mean_jaccard_depends_on': round(sum(jd) / len(jd), 4) if jd else None,
           'mean_jaccard_supersedes': round(sum(js) / len(js), 4) if js else None,
           'per_route': {k: {f: round(v[f] / v['n'], 4) for f in FIELDS} | {'n': v['n']} for k, v in sorted(per_route.items(), key=lambda kv: str(kv[0]))},
           'n_disputes': len(disputes), 'n_spine_disputes': sum(d['spine_disagreement'] for d in disputes)}
    json.dump(res, open(f'{a.out_dir}/agreement.json', 'w'), indent=1, sort_keys=True)
    L.write_jsonl(f'{a.out_dir}/disputes.jsonl', disputes)
    print(json.dumps({k: res[k] for k in ('compared', 'agreement', 'n_disputes', 'n_spine_disputes')}))


if __name__ == '__main__':
    main()
