#!/usr/bin/env python3
"""Apply web Pro adjudication decisions (W1) to pass-1 rows.

  python3 apply_decisions.py ledger_pass1.jsonl decisions.jsonl --out adjudicated.jsonl
decisions.jsonl lines: {"pr": N, "decision": {"status": "...", ...}, "reason": "...", "evidence": [{path,line,quote}], "session": "W1-S1"}
Only semantic fields may be set. The note "adjudicated by <session>: <reason>" is appended to notes (truncated to 400).
"""
import argparse, json
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import ledger_lib as L


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('ledger'); ap.add_argument('decisions'); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    rows = {r['pr']: r for r in L.load_jsonl(a.ledger)}
    out, bad = [], []
    for d in L.load_jsonl(a.decisions):
        r = json.loads(json.dumps(rows[d['pr']]))
        for k, v in d['decision'].items():
            if k not in L.SEMANTIC_FIELDS or k in ('pass', 'classified_by'):
                bad.append((d['pr'], k)); continue
            r[k] = v
        if d.get('evidence'):
            seen = {(e['path'], e['line'], e['quote']) for e in r['evidence']}
            r['evidence'] += [e for e in d['evidence'] if (e['path'], e['line'], e['quote']) not in seen]
        r['notes'] = (f'adjudicated by {d.get("session", "W1")}: {d.get("reason", "")} | ' + r['notes'])[:400]
        out.append(r)
    L.write_jsonl(a.out, out)
    print('applied', len(out), 'decisions; rejected fields', bad)


if __name__ == '__main__':
    main()
