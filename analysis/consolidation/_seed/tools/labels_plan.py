#!/usr/bin/env python3
"""Propose (and, only with explicit owner approval, apply) GitHub labels from the final ledger.

  python3 labels_plan.py ledger.jsonl --out labels_plan.json                    # plan only (default)
  python3 labels_plan.py ledger.jsonl --out labels_plan.json --apply --repo Samsen879/a303656 --i-have-owner-approval
Apply mode uses `gh api` (REST), creates missing labels, adds labels to PRs, sleeps between calls and resumes from
labels_progress.json. It never closes, merges or edits PRs.
"""
import argparse, json, os, subprocess, sys, time
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import ledger_lib as L

STATUS_LABEL = {'SPINE_CANDIDATE': ('ledger/spine', '0e8a16'), 'SUPPORTING': ('ledger/supporting', 'c2e0c6'),
                'SUPERSEDED': ('ledger/superseded', 'bfdadc'), 'DUPLICATE': ('ledger/duplicate', 'cfd3d7'),
                'DRIFT': ('ledger/drift', 'fbca04'), 'ABANDONED': ('ledger/abandoned', 'e4e669'), 'INFRA': ('ledger/infra', 'd4c5f9')}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ledger'); ap.add_argument('--out', required=True); ap.add_argument('--apply', action='store_true')
    ap.add_argument('--repo'); ap.add_argument('--i-have-owner-approval', action='store_true'); ap.add_argument('--sleep', type=float, default=0.3)
    a = ap.parse_args()
    rows = L.load_jsonl(a.ledger)
    labels = {name: {'name': name, 'color': c, 'description': f'consolidation ledger status {s}'} for s, (name, c) in STATUS_LABEL.items()}
    labels['polarity/negative'] = {'name': 'polarity/negative', 'color': 'b60205', 'description': 'ledger: negative result (barrier, no-go, counterexample)'}
    assign = {}
    for r in rows:
        ls = [STATUS_LABEL[r['status']][0]] + (['polarity/negative'] if r['polarity'] == 'NEGATIVE' else []) + [f'route/{r["route"].lower()}']
        assign[r['pr']] = ls
        rl = f'route/{r["route"].lower()}'
        labels.setdefault(rl, {'name': rl, 'color': 'ededed', 'description': f'ledger route {r["route"]}'})
    plan = {'labels': sorted(labels.values(), key=lambda x: x['name']), 'assignments': {str(k): v for k, v in sorted(assign.items())}}
    json.dump(plan, open(a.out, 'w'), indent=1)
    print('labels', len(labels), 'PRs', len(assign))
    if not a.apply:
        for n in sorted(assign)[:15]:
            print(f'DRY-RUN POST /repos/{{repo}}/issues/{n}/labels {json.dumps(assign[n])}')
        return
    if not (a.repo and a.i_have_owner_approval):
        sys.exit('refusing to apply: needs --repo and --i-have-owner-approval (owner approval at gate G3)')
    prog_path = 'labels_progress.json'
    done = set(json.load(open(prog_path))) if os.path.exists(prog_path) else set()
    out = subprocess.run(['gh', 'api', f'repos/{a.repo}/labels?per_page=100', '--paginate', '--jq', '[.[].name]'],
                         capture_output=True, text=True, check=True).stdout
    existing = {name for line in out.splitlines() if line.strip() for name in json.loads(line)}
    for lab in plan['labels']:
        if lab['name'] not in existing:
            subprocess.run(['gh', 'api', f'repos/{a.repo}/labels', '-f', f'name={lab["name"]}', '-f', f'color={lab["color"]}',
                            '-f', f'description={lab["description"]}'], check=True, capture_output=True)
            time.sleep(a.sleep)
    for n in sorted(assign):
        if n in done:
            continue
        args = ['gh', 'api', f'repos/{a.repo}/issues/{n}/labels', '-X', 'POST']
        for l in assign[n]:
            args += ['-f', f'labels[]={l}']
        subprocess.run(args, check=True, capture_output=True)
        done.add(n); json.dump(sorted(done), open(prog_path, 'w'))
        time.sleep(a.sleep)
    print('applied to', len(done), 'PRs')


if __name__ == '__main__':
    main()
