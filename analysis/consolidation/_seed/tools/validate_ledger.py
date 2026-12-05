#!/usr/bin/env python3
"""Validate ledger rows (one batch, a cross-check part, or the full ledger).

  python3 validate_ledger.py --seed SEED --digests DIGESTS rows.jsonl [more.jsonl ...]
         [--batch B07] [--prs-file part.json --part P1] [--full] [--repo CLONE] [--strict] [--json out.json]

Exit code 1 if any error (with --strict also on warnings). Standard library only.
"""
import argparse, collections, json, sys
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import ledger_lib as L


def cycles(edges):
    color, stack, found = {}, [], []

    def dfs(u):
        color[u] = 1; stack.append(u)
        for v in edges.get(u, ()):
            if color.get(v) == 1:
                found.append(stack[stack.index(v):] + [v])
            elif color.get(v) is None:
                dfs(v)
        stack.pop(); color[u] = 2
    sys.setrecursionlimit(20000)
    for u in list(edges):
        if color.get(u) is None:
            dfs(u)
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('rows', nargs='+'); ap.add_argument('--seed', required=True); ap.add_argument('--digests', required=True)
    ap.add_argument('--batches'); ap.add_argument('--batch'); ap.add_argument('--prs-file'); ap.add_argument('--part')
    ap.add_argument('--full', action='store_true'); ap.add_argument('--repo'); ap.add_argument('--strict', action='store_true')
    ap.add_argument('--taxonomy'); ap.add_argument('--json')
    a = ap.parse_args()
    seed = {r['pr']: r for r in L.load_jsonl(a.seed)}
    digests = {d['pr']: d for d in L.load_jsonl(a.digests)}
    routes = L.route_ids(a.taxonomy)
    git_show = L.make_git_show(a.repo) if a.repo else None
    rows = [r for p in a.rows for r in L.load_jsonl(p)]
    E, W = [], []
    count = collections.Counter(r.get('pr') for r in rows)
    E += [f'#{n}: {c} rows' for n, c in count.items() if c > 1]
    for r in rows:
        e, w = L.validate_row(r, seed.get(r.get('pr')), digests.get(r.get('pr'), {}), routes, set(seed), git_show)
        E += e; W += w
    expected = None
    if a.batch:
        b = json.load(open(a.batches or L.here('..', 'seed', 'batches.json')))
        expected = set(next(x['prs'] for x in b['batches'] if x['id'] == a.batch))
    if a.prs_file:
        expected = set(json.load(open(a.prs_file))[a.part])
    if a.full:
        expected = set(seed)
    if expected is not None:
        got = set(count)
        miss, extra = sorted(expected - got), sorted(got - expected)
        if miss:
            (E if a.full else W).append(f'missing {len(miss)} PRs: {miss[:30]}{" ..." if len(miss) > 30 else ""}')
        if extra:
            E.append(f'{len(extra)} PRs outside the assigned set: {extra[:30]}')
    if a.full:
        byn = {r['pr']: r for r in rows}
        for r in rows:
            for b in r.get('supersedes', []):
                if b in byn and r['pr'] not in byn[b].get('superseded_by', []):
                    E.append(f'#{r["pr"]} supersedes #{b} but #{b}.superseded_by lacks it (run merge_batches.py)')
        cyc = cycles({r['pr']: r.get('depends_on_prs', []) for r in rows})
        E += [f'dependency cycle: {" -> ".join("#%d" % x for x in c)}' for c in cyc[:20]]
        for r in rows:
            if r.get('status') == 'SPINE_CANDIDATE':
                for d in r.get('depends_on_prs', []):
                    st = byn.get(d, {}).get('status')
                    if st in ('SUPERSEDED', 'DUPLICATE', 'DRIFT', 'ABANDONED', 'INFRA'):
                        E.append(f'spine #{r["pr"]} depends on #{d} with status {st}')
                    elif st == 'SUPPORTING':
                        W.append(f'spine #{r["pr"]} depends on SUPPORTING #{d} (promote or justify in notes)')
    summ = {'rows': len(rows), 'errors': len(E), 'warnings': len(W),
            'status': dict(collections.Counter(r.get('status') for r in rows)),
            'claim_type': dict(collections.Counter(r.get('claim_type') for r in rows))}
    for x in E[:200]:
        print('ERROR', x)
    for x in W[:200]:
        print('WARN ', x)
    print(json.dumps(summ, sort_keys=True))
    if a.json:
        json.dump({'summary': summ, 'errors': E, 'warnings': W}, open(a.json, 'w'), indent=1)
    sys.exit(1 if E or (a.strict and W) else 0)


if __name__ == '__main__':
    main()
