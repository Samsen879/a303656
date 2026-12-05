#!/usr/bin/env python3
"""Merge pass-1 batch outputs into one ledger and fill derived inverse relations.

  python3 merge_batches.py --seed SEED --out-dir OUT 'analysis/consolidation/K01-*/rows.jsonl' [adjudicated.jsonl]

Later files win for a PR only if listed after the batch glob (use this for adjudicated rows); within the batch glob
two rows for one PR are a conflict and are reported. Writes OUT/ledger.jsonl, OUT/ledger.csv, OUT/stats.json, OUT/STATS.md.
"""
import argparse, collections, csv, glob, json, sys
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import ledger_lib as L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('inputs', nargs='+'); ap.add_argument('--seed', required=True); ap.add_argument('--out-dir', required=True)
    a = ap.parse_args()
    seed = {r['pr']: r for r in L.load_jsonl(a.seed)}
    rows, conflicts, override = {}, [], 0
    first = sorted(glob.glob(a.inputs[0]))
    for path in first:
        for r in L.load_jsonl(path):
            if r['pr'] in rows and rows[r['pr']] != r:
                conflicts.append((r['pr'], path))
            rows[r['pr']] = r
    for pat in a.inputs[1:]:
        for path in sorted(glob.glob(pat)):
            for r in L.load_jsonl(path):
                rows[r['pr']] = r; override += 1
    # derived inverse relations
    derived = 0
    for n, r in rows.items():
        for b in r.get('supersedes', []):
            if b in rows and n not in rows[b].setdefault('superseded_by', []):
                rows[b]['superseded_by'] = sorted(rows[b]['superseded_by'] + [n]); derived += 1
        for b in r.get('superseded_by', []):
            if b in rows and n not in rows[b].setdefault('supersedes', []):
                rows[b]['supersedes'] = sorted(rows[b]['supersedes'] + [n]); derived += 1
    out = [rows[n] for n in sorted(rows)]
    L.write_jsonl(f'{a.out_dir}/ledger.jsonl', out)
    cols = L.ALL_FIELDS
    with open(f'{a.out_dir}/ledger.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f); w.writerow(cols)
        for r in out:
            w.writerow([json.dumps(r.get(c), ensure_ascii=False) if isinstance(r.get(c), (list, dict)) else r.get(c) for c in cols])
    by = collections.defaultdict(collections.Counter)
    for r in out:
        by[r.get('route')][r.get('status')] += 1
    stats = {'rows': len(out), 'seed': len(seed), 'missing': sorted(set(seed) - set(rows))[:200],
             'n_missing': len(set(seed) - set(rows)), 'conflicts': conflicts, 'overrides': override,
             'derived_inverse_links': derived,
             'by_route_status': {k: dict(v) for k, v in sorted(by.items(), key=lambda kv: str(kv[0]))},
             'claim_type': dict(collections.Counter(r.get('claim_type') for r in out)),
             'polarity': dict(collections.Counter(r.get('polarity') for r in out))}
    json.dump(stats, open(f'{a.out_dir}/stats.json', 'w'), indent=1, sort_keys=True)
    st = list(L.STATUS)
    with open(f'{a.out_dir}/STATS.md', 'w', encoding='utf-8') as f:
        f.write(f'# Ledger statistics\n\nrows {len(out)} / seed {len(seed)}; missing {stats["n_missing"]}; '
                f'conflicts {len(conflicts)}; derived inverse links {derived}\n\n')
        f.write('| route | ' + ' | '.join(st) + ' | total |\n|' + '---|' * (len(st) + 2) + '\n')
        for k, v in sorted(by.items(), key=lambda kv: -sum(kv[1].values())):
            f.write(f'| {k} | ' + ' | '.join(str(v.get(s, 0)) for s in st) + f' | {sum(v.values())} |\n')
    print(json.dumps({k: stats[k] for k in ('rows', 'n_missing', 'overrides', 'derived_inverse_links')}), 'conflicts', len(conflicts))
    sys.exit(1 if conflicts else 0)


if __name__ == '__main__':
    main()
