#!/usr/bin/env python3
"""Synthetic rows for the tool self-test (NOT real classifications). Quotes are copied from the digests."""
import json, random, re, sys
sys.path.insert(0, __file__.rsplit('/tests/', 1)[0])
import ledger_lib as L
seed_p, dig_p, batches_p, out, which, pass_no, perturb = sys.argv[1:8]
seed = {r['pr']: r for r in L.load_jsonl(seed_p)}; dig = {d['pr']: d for d in L.load_jsonl(dig_p)}
b = json.load(open(batches_p)); prs = next(x['prs'] for x in b['batches'] if x['id'] == which)
rng = random.Random(int(pass_no) * 1000 + int(which[1:])); rows = []
for i, n in enumerate(prs):
    s, d = seed[n], dig[n]
    ev = []
    for cl in d['claim_lines'][:2]:
        m = re.match(r'^(.*?):(\d+): (.*)$', cl, re.S)
        if m:
            ev.append({'path': m.group(1), 'line': int(m.group(2)), 'quote': ' '.join(m.group(3).split()[:12])})
    if not ev and d['body_head']:
        ev.append({'path': 'PR_BODY', 'line': 0, 'quote': ' '.join(d['body_head'].split()[:10])})
    spine = i % 9 == 0 and len(ev) >= 2
    status = 'SPINE_CANDIDATE' if spine else ('INFRA' if not ev else 'SUPPORTING')
    claim = 'NONE' if status == 'INFRA' else ('PROVED' if spine else rng.choice(['FINITE', 'PROVED', 'CONDITIONAL', 'HEURISTIC']))
    if pass_no == '2' and perturb == 'yes' and rng.random() < 0.2 and status == 'SUPPORTING':
        claim = 'UNKNOWN'
    r = {k: s[k] for k in L.SEED_FIELDS}
    r.update({'route': s['seed_route'] if s['seed_route'] != 'WAVE3' else 'LOCAL_POSITIVITY', 'route_proposal': None,
              'subroute': 'synthetic', 'headline': ('SYNTHETIC TEST ROW: ' + s['title'])[:240], 'claim_type': claim,
              'conditions': ['(H1)'] if claim == 'CONDITIONAL' else [], 'polarity': 'NEUTRAL' if claim == 'NONE' else 'POSITIVE',
              'status': status, 'depends_on_prs': [prs[0]] if (i and spine) else [], 'depends_on_external': [],
              'supersedes': [], 'superseded_by': [], 'duplicate_of': None, 'drift_ref': None, 'key_numbers': [],
              'verification': 'NONE', 'verification_refs': [], 'verify_cmd': None, 'defects': [], 'evidence': ev,
              'confidence': 'MEDIUM', 'notes': '', 'classified_by': f'selftest-{which}', 'pass': int(pass_no)})
    if r['route'] == 'OTHER':
        r['route_proposal'] = 'synthetic proposal'
    rows.append(r)
if which == 'B05' and pass_no == '1':   # one supersession link to exercise the inverse fill
    rows[2]['supersedes'] = [rows[1]['pr']]; rows[1]['status'] = 'SUPERSEDED' if rows[1]['status'] != 'INFRA' else 'INFRA'
    if rows[1]['status'] == 'SUPERSEDED':
        rows[1]['superseded_by'] = [rows[2]['pr']]
L.write_jsonl(out, rows)
print(which, 'pass', pass_no, len(rows), 'rows')
