#!/usr/bin/env python3
"""Build the frozen consolidation seed from a full clone with refs/pr/* and a REST snapshot of all PRs.

Outputs (in --out):
  digests.jsonl     one compact digest per PR (metadata, main document head, claim-marker lines, PR references)
  ledger_seed.jsonl one row per PR with the deterministic ledger fields, seed_route and batch_id
  batches.json      the batch partition
Usage:
  python3 build_seed.py --repo <clone> --pulls 'pulls_p*.json' --paths pr_paths.json --taxonomy route_taxonomy.json --out seed/
Read-only on the clone; uses only the Python standard library and git.
"""
import argparse, collections, glob, json, re, subprocess
from concurrent.futures import ThreadPoolExecutor

CLAIM_RE = re.compile(r'\b(PROVED|CONDITIONAL|FINITE COMPUTATION|FINITE|NEGATIVE|UNKNOWN|OPEN|HEURISTIC|OBSERVATIONAL|'
                      r'SUPERSEDED|UNRESOLVED|GAP|Theorem|Lemma|Proposition|Corollary|supersede[sd]?|replaces?|improves?|'
                      r'ppm|per million|counterexample|no-go|obstruction|RESULT CARD|TASK CARD|REFEREE CARD|ACCEPT|REJECT)\b')
PRREF_RE = re.compile(r'(?<![\w/])#(\d{1,4})\b')

def git(repo, *a):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    return r.stdout.decode('utf-8', 'replace') if r.returncode == 0 else None

def primary_dir(top_dirs):
    ad = [d for d in top_dirs if d.startswith('analysis/')]
    return max(ad, key=lambda d: (top_dirs[d], d)) if ad else None

def choose_main_doc(added_md, prim):
    if prim:
        inside = [p for p in added_md if p.startswith(prim + '/')]
        readmes = [p for p in inside if p.rsplit('/', 1)[-1].lower() == 'readme.md']
        for cand in (readmes, inside):
            if cand:
                return sorted(cand, key=lambda p: (p.count('/'), p))[0]
    return sorted(added_md, key=lambda p: (p.count('/'), p))[0] if added_md else None

def seed_route(tax, fields):
    """fields: dict with dir, ref, title, doc. Patterns may carry a dir:/ref:/title:/doc: prefix."""
    joined = ' || '.join(fields[k] for k in ('dir', 'ref', 'title', 'doc'))
    for r in tax['routes']:
        for pat in r.get('seed_patterns', []):
            head = pat.split(':', 1)[0]
            fld, rx = (head, pat.split(':', 1)[1]) if head in fields else ('all', pat)
            if re.search(rx, joined if fld == 'all' else fields[fld], re.I):
                return r['id']
    return 'OTHER'

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True); ap.add_argument('--pulls', required=True)
    ap.add_argument('--paths', required=True); ap.add_argument('--taxonomy', required=True)
    ap.add_argument('--out', required=True); ap.add_argument('--batch-target', type=int, default=120)
    ap.add_argument('--focus-batch-target', type=int, default=60)
    a = ap.parse_args()
    pulls = {x['number']: x for f in sorted(glob.glob(a.pulls)) for x in json.load(open(f))}
    paths = {int(k): v for k, v in json.load(open(a.paths)).items()}
    tax = json.load(open(a.taxonomy))
    focus_routes = set(tax.get('focus_routes', []))

    def digest(n):
        p, v = pulls[n], paths[n]
        head = p['head']['sha']; prim = primary_dir(v['top_dirs'])
        # all added Markdown files (the stored list is capped at 12, re-list them here)
        allmd = v['added_md']
        if v.get('n_added_md', 0) > len(allmd):
            out = git(a.repo, 'diff', '--no-renames', '--name-status', '--diff-filter=A', v['merge_base'], head)
            allmd = [l.split('\t', 1)[1] for l in (out or '').splitlines() if l.lower().endswith('.md')]
        main = choose_main_doc(allmd, prim)
        main_head, claims, refs = '', [], set()
        body = p.get('body') or ''
        refs.update(int(m) for m in PRREF_RE.findall(body))
        scan = ([main] if main else []) + [m for m in sorted(allmd, key=lambda x: (x.count('/'), x)) if m != main][:7]
        for path in scan:
            txt = git(a.repo, 'show', f'{head}:{path}')
            if txt is None:
                continue
            lines = txt.splitlines()
            if path == main:
                main_head = '\n'.join(lines[:60])[:4000]
                refs.update(int(m) for m in PRREF_RE.findall(txt))
            for i, line in enumerate(lines, 1):
                if len(claims) >= 30:
                    break
                if CLAIM_RE.search(line):
                    claims.append(f'{path}:{i}: {line.strip()[:240]}')
        refs.discard(n)
        fields = {'dir': prim or '', 'ref': p['head']['ref'], 'title': p['title'], 'doc': main_head[:600]}
        return {
            'pr': n, 'title': p['title'], 'url': p['html_url'], 'state': p['state'], 'draft': p['draft'],
            'merged': bool(p['merged_at']), 'created_at': p['created_at'], 'updated_at': p['updated_at'],
            'base_ref': p['base']['ref'], 'base_sha': p['base']['sha'], 'head_ref': p['head']['ref'], 'head_sha': head,
            'merge_base': v['merge_base'], 'n_files': v['n_files'], 'status_counts': v['status_counts'],
            'top_dirs': v['top_dirs'], 'primary_dir': prim, 'added_md': allmd[:40], 'n_added_md': len(allmd),
            'main_doc': main, 'body_head': body[:600], 'main_doc_head': main_head, 'claim_lines': claims,
            'pr_refs': sorted(r for r in refs if r in pulls)[:60], 'seed_route': seed_route(tax, fields),
        }

    with ThreadPoolExecutor(4) as ex:
        digests = list(ex.map(digest, sorted(pulls)))

    # propagate a route to OTHER rows from the PRs they reference directly (#NNN in body or main document)
    weak = {'OTHER', 'NATIVE_MISC', 'META', 'TOOLING', 'WAVE3', 'LEAN'}
    route = {d['pr']: d['seed_route'] for d in digests}
    for d in digests:
        d['seed_method'] = 'none' if d['seed_route'] == 'OTHER' else 'pattern'
    for _ in range(2):
        changed = 0
        for d in digests:
            if route[d['pr']] != 'OTHER':
                continue
            votes = collections.Counter(route[r] for r in d['pr_refs'] if route.get(r) not in weak and r in route)
            if votes:
                rid, c = votes.most_common(1)[0]
                if c >= 2 and c * 2 >= sum(votes.values()):
                    route[d['pr']] = rid; d['seed_route'] = rid; d['seed_method'] = 'refs'; changed += 1
        if not changed:
            break

    # batches: route-coherent, PR order inside a route, smaller batches for focus routes
    by_route = collections.defaultdict(list)
    for d in digests:
        by_route[d['seed_route']].append(d['pr'])
    order = [r['id'] for r in tax['routes']] + ['OTHER']
    batches, small = [], []
    for rid in order:
        prs = sorted(by_route.get(rid, []))
        if not prs:
            continue
        tgt = a.focus_batch_target if rid in focus_routes else a.batch_target
        if len(prs) < tgt // 2 and rid not in focus_routes:
            small.extend(prs); continue
        k = max(1, -(-len(prs) // int(tgt * 1.1))); size = -(-len(prs) // k)
        for i in range(0, len(prs), size):
            batches.append({'routes': [rid], 'prs': prs[i:i + size]})
    if small:
        k = max(1, round(len(small) / a.batch_target)); size = -(-len(small) // k)
        for i in range(0, len(small), size):
            chunk = small[i:i + size]
            batches.append({'routes': sorted({d['seed_route'] for d in digests if d['pr'] in set(chunk)}), 'prs': chunk})
    for i, b in enumerate(batches, 1):
        b['id'] = f'B{i:02d}'; b['n'] = len(b['prs'])
    bid = {n: b['id'] for b in batches for n in b['prs']}

    with open(f'{a.out}/digests.jsonl', 'w') as f:
        for d in digests:
            f.write(json.dumps(d, ensure_ascii=False, sort_keys=True) + '\n')
    keys = ['pr', 'title', 'url', 'state', 'draft', 'merged', 'created_at', 'updated_at', 'base_ref', 'head_ref',
            'head_sha', 'merge_base', 'n_files', 'primary_dir', 'main_doc', 'seed_route', 'seed_method']
    with open(f'{a.out}/ledger_seed.jsonl', 'w') as f:
        for d in digests:
            row = {k: d[k] for k in keys}; row['batch_id'] = bid[d['pr']]
            f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + '\n')
    json.dump({'batch_target': a.batch_target, 'focus_batch_target': a.focus_batch_target,
               'n_prs': len(digests), 'batches': batches}, open(f'{a.out}/batches.json', 'w'), indent=1)
    print(len(digests), 'digests;', len(batches), 'batches;',
          dict(collections.Counter(d['seed_route'] for d in digests).most_common()))

if __name__ == '__main__':
    main()
