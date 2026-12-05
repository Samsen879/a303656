#!/usr/bin/env python3
"""Normalize the recorded REST pages and Git advertisement into a portable snapshot."""
import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
INTEGRATION = '21ca85cc4eb2058ea165ceedabeb60425532a54d'
REMOTE = 'https://github.com/Samsen879/a303656.git'


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('receipts', type=Path)
    p.add_argument('--output', type=Path, default=HERE / 'inputs.json.gz')
    cfg = p.parse_args()
    advertisement = (cfg.receipts / 'refs.tsv').read_bytes()
    refs = dict((ref, sha) for sha, ref in (line.split() for line in advertisement.decode().splitlines()))
    if refs['refs/heads/wave3/integration'] != INTEGRATION:
        sys.exit('integration mismatch')
    advertised = {int(ref.split('/')[2]): sha for ref, sha in refs.items() if ref.startswith('refs/pull/')}
    pages = sorted(cfg.receipts.glob('page-*.json'))
    counts = []
    rows = []
    for page in pages:
        loaded = json.loads(page.read_bytes())
        counts.append(len(loaded))
        rows.extend(loaded)
    if not pages or any(count != 100 for count in counts[:-1]) or not 0 < counts[-1] <= 100:
        sys.exit('incomplete REST pagination')
    end_headers = pages[-1].with_suffix('.headers').read_text().splitlines()
    links = ' '.join(line for line in end_headers if line.lower().startswith('link:'))
    if 'rel="next"' in links:
        sys.exit('terminal REST page advertises a next page')
    duplicates = [n for n, count in Counter(row['number'] for row in rows).items() if count != 1]
    numbers = {row['number'] for row in rows}
    if duplicates or advertised.keys() - numbers:
        sys.exit(f'PR identity mismatch: duplicates={duplicates}; missing REST={sorted(advertised.keys() - numbers)}')
    endpoint = 'https://api.github.com/repos/Samsen879/a303656/pulls'
    snapshot = {
        'remote': REMOTE,
        'integration': INTEGRATION,
        'default_branch_sha_at_capture': refs['refs/heads/main'],
        'advertised_refs_sha256': hashlib.sha256(advertisement).hexdigest(),
        'advertised_pr_ref_count': len(advertised),
        'rest_endpoint': endpoint,
        'rest_query': {'state': 'all', 'sort': 'created', 'direction': 'asc', 'per_page': 100},
        'rest_pages': [
            {'page': int(page.stem.split('-')[-1]), 'rows': count,
             'date': next(line[6:] for line in page.with_suffix('.headers').read_text().splitlines()
                          if line.startswith('date:')),
             'normalized_page_sha256': hashlib.sha256(page.read_bytes()).hexdigest()}
            for page, count in zip(pages, counts)
        ],
        'pull_requests': sorted((row | {'advertised_head_sha': advertised.get(row['number'])}
                                 for row in rows), key=lambda row: row['number']),
    }
    payload = (json.dumps(snapshot, ensure_ascii=True, sort_keys=True, separators=(',', ':')) + '\n').encode()
    with cfg.output.open('wb') as stream:
        with gzip.GzipFile(filename='', fileobj=stream, mode='wb', mtime=0) as output:
            output.write(payload)


if __name__ == '__main__':
    main()
