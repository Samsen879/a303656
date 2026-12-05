#!/usr/bin/env python3
"""Turn disputes into adjudication packets for web Pro (at most --size disputes per packet).

  python3 make_packets.py disputes.jsonl --digests DIGESTS --size 25 --out-dir packets/
"""
import argparse, json
import os as _os, sys as _sys
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
import ledger_lib as L

SHOW = ['route', 'route_proposal', 'subroute', 'headline', 'claim_type', 'conditions', 'polarity', 'status',
        'depends_on_prs', 'supersedes', 'superseded_by', 'duplicate_of', 'drift_ref', 'key_numbers', 'verification',
        'verification_refs', 'confidence', 'notes', 'evidence']


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('disputes'); ap.add_argument('--digests', required=True); ap.add_argument('--size', type=int, default=25)
    ap.add_argument('--out-dir', required=True)
    a = ap.parse_args()
    dig = {d['pr']: d for d in L.load_jsonl(a.digests)}
    ds = L.load_jsonl(a.disputes)
    ds.sort(key=lambda d: (not d['spine_disagreement'], d['pr']))
    for k in range(0, len(ds), a.size):
        chunk = ds[k:k + a.size]; idx = k // a.size + 1
        with open(f'{a.out_dir}/W1_packet_{idx:02d}.md', 'w', encoding='utf-8') as f:
            f.write(f'# Adjudication packet {idx:02d} ({len(chunk)} disputes)\n\n')
            for d in chunk:
                g = dig[d['pr']]
                f.write(f'## PR #{d["pr"]}: {g["title"]}\n{g["url"]} | head {g["head_sha"][:12]} | created {g["created_at"][:10]}'
                        f' | disputed fields: {", ".join(d["fields"]) or "-"}{" | SPINE DISAGREEMENT" if d["spine_disagreement"] else ""}\n\n')
                f.write(f'Main document: `{g["main_doc"]}`\n\n```text\n{(g["main_doc_head"] or "")[:1500]}\n```\n\n')
                if g['claim_lines']:
                    f.write('Claim-marker lines:\n```text\n' + '\n'.join(g['claim_lines'][:10]) + '\n```\n\n')
                for p in ('pass1', 'pass2'):
                    f.write(f'**{p}**\n```json\n' + json.dumps({k: d[p].get(k) for k in SHOW}, ensure_ascii=False, indent=1) + '\n```\n\n')
    print('packets', -(-len(ds) // a.size) if ds else 0)


if __name__ == '__main__':
    main()
