#!/usr/bin/env python3
"""Generate the K03a provenance and independent checks alongside the frozen outputs."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import json
import re
import subprocess
import sys
from urllib.parse import quote

C = Path(__file__).resolve().parent.parent
S = C / '_seed'
REPO = C.parent.parent
sys.path.insert(0, str(S / 'tools'))

import ledger_lib as ledger
from validate_ledger import cycles


def save_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def check_inputs(rows, seed, out):
    batches = json.loads((S / 'seed/batches.json').read_text(encoding='utf-8'))['batches']
    source = {}
    files = sorted(C.glob('K01-*/rows.jsonl'))
    expected_files = sorted(C / f'K01-{batch["id"]}/rows.jsonl' for batch in batches)
    if files != expected_files:
        raise ValueError('K01 files differ from the frozen batch list')
    for batch in batches:
        batch_id = batch['id']
        path = C / f'K01-{batch_id}/rows.jsonl'
        entries = ledger.load_jsonl(str(path))
        numbers = Counter(row['pr'] for row in entries)
        if numbers != Counter(batch['prs']):
            raise ValueError(f'{batch_id}: row multiset differs from its frozen assignment')
        if any(row['batch_id'] != batch_id or row['pass'] != 1 for row in entries):
            raise ValueError(f'{batch_id}: unexpected batch_id or pass')
        for row in entries:
            if row['pr'] in source:
                raise ValueError(f'#{row["pr"]}: appears in more than one batch')
            source[row['pr']] = row

    if list(rows) != sorted(source):
        raise ValueError('Merged PR numbers differ from source numbers or order')
    added = []
    for n, row in rows.items():
        original = source[n]
        if {k: v for k, v in row.items() if k not in ('supersedes', 'superseded_by')} != {
            k: v for k, v in original.items() if k not in ('supersedes', 'superseded_by')
        }:
            raise ValueError(f'#{n}: non-relation field changed during merge')
        for field, inverse in (('supersedes', 'superseded_by'), ('superseded_by', 'supersedes')):
            expected = set(original[field]) | {target for target in row[field] if n in source[target][inverse]}
            if Counter(row[field]) != Counter(expected):
                raise ValueError(f'#{n}: unexpected changes to {field}')
            added.extend([n, field, target] for target in sorted(expected - set(original[field])))

    missing = sorted(seed.keys() - rows.keys())
    save_json(out / 'remainders.json', {
        f'R{i // 60 + 1:02}': missing[i:i + 60] for i in range(0, len(missing), 60)
    })
    return {'batches': len(files), 'rows': len(rows), 'missing': len(missing),
            'added_inverse_links': added}


def check_relations(rows):
    relations = ('depends_on_prs', 'supersedes', 'superseded_by')
    for n, row in rows.items():
        for field in relations:
            links = row[field]
            if len(set(links)) != len(links) or n in links or set(links) - rows.keys():
                raise ValueError(f'#{n}: invalid {field} links')
        for target in row['supersedes']:
            if n not in rows[target]['superseded_by']:
                raise ValueError(f'#{n} supersedes #{target}: missing inverse')
        for target in row['superseded_by']:
            if n not in rows[target]['supersedes']:
                raise ValueError(f'#{n} superseded by #{target}: missing inverse')
    for field in ('depends_on_prs', 'supersedes'):
        if cycles({n: row[field] for n, row in rows.items()}):
            raise ValueError(f'Cycle in {field}')

    supporting = [[n, target] for n, row in rows.items() if row['status'] == 'SPINE_CANDIDATE'
                  for target in row['depends_on_prs'] if rows[target]['status'] == 'SUPPORTING']
    return {
        **{field: sum(len(row[field]) for row in rows.values()) for field in relations},
        'spine_to_supporting_edges': len(supporting),
        'spines_with_supporting_dependencies': len({n for n, _ in supporting}),
        'depends_on_and_supersedes': [[n, target] for n, row in rows.items()
                                      for target in sorted(set(row['supersedes']) & set(row['depends_on_prs']))],
        'supersession_targets_with_other_status': [[n, target, rows[target]['status']]
                                                   for n, row in rows.items() for target in row['supersedes']
                                                   if rows[target]['status'] != 'SUPERSEDED'],
    }


def git(*args):
    return subprocess.check_output(['git', '-C', str(REPO), *args])


def check_evidence(rows, digests, out):
    counts = Counter(literal_digest=0, literal_head=0, whitespace_only=0, unresolved=0)
    blobs = {}
    whitespace = []
    unresolved = []
    for n, row in rows.items():
        digest = digests[n]
        head = row['head_sha']
        if digest['head_sha'] != head:
            raise ValueError(f'#{n}: digest head differs from ledger head')
        excerpts = ledger.quote_sources(digest)
        for ev in row['evidence']:
            path, line, fragment = ev['path'], ev['line'], ev['quote']
            excerpt = excerpts.get((path, line), '')
            if fragment and fragment in excerpt:
                counts['literal_digest'] += 1
                continue

            source_line = ''
            key = (n, path)
            if path != 'PR_BODY' and path:
                if key not in blobs:
                    spec = f'{head}:{path}'
                    try:
                        oid = git('rev-parse', '--verify', spec).decode('ascii').strip()
                        raw = git('cat-file', 'blob', oid)
                    except subprocess.CalledProcessError:
                        blobs[key] = ({'pr': n, 'head_sha': head, 'path': path, 'missing': True}, [])
                    else:
                        blobs[key] = (
                            {'pr': n, 'head_sha': head, 'path': path, 'blob_oid': oid,
                             'sha256': sha256(raw).hexdigest(), 'evidence_lines': []},
                            raw.decode('utf-8', errors='replace').split('\n'),
                        )
                record, lines = blobs[key]
                if lines and 1 <= line <= len(lines):
                    source_line = lines[line - 1]
                    record['evidence_lines'].append(line)
            if fragment and fragment in source_line:
                counts['literal_head'] += 1
            elif fragment and ledger.norm(fragment) in ledger.norm(source_line):
                counts['whitespace_only'] += 1
                whitespace.append({'pr': n, **ev, 'source_line': source_line})
            else:
                counts['unresolved'] += 1
                unresolved.append({'pr': n, **ev})

    manifest = []
    for key in sorted(blobs):
        record, _ = blobs[key]
        if 'evidence_lines' in record:
            record['evidence_lines'] = sorted(set(record['evidence_lines']))
        manifest.append(record)
    save_json(out / 'off_digest_sources.json', manifest)
    return {
        'total': sum(counts.values()),
        **dict(counts),
        'head_prs': len({n for n, _ in blobs}),
        'head_commits': len({item['head_sha'] for item in manifest}),
        'head_paths': len(blobs),
        'missing_blobs': sum(bool(item.get('missing')) for item in manifest),
        'whitespace_only_details': whitespace,
        'unresolved_details': unresolved,
    }


def markdown_label(value):
    return value.replace('\\', '\\\\').replace('[', '\\[').replace(']', '\\]')


def collect_candidates(rows, out):
    candidates = defaultdict(list)
    pattern = re.compile(r'#(\d+) may supersede #(\d+)')
    for path in sorted(C.glob('K01-*/README.md')):
        for line_no, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            for a, b in pattern.findall(line):
                candidates[int(a), int(b)].append((path.parent.name, line_no, line))

    text = ['# K03a 跨批 supersession 候选', '',
            '按有向 PR pair 去重，保留 K01 README 的每处原文和行号。主文档链接固定到 seed 的 head。候选交 W1 裁决。', '']
    for (a, b), mentions in sorted(candidates.items()):
        text.extend([f'## #{a} may supersede #{b}', ''])
        for pr in (a, b):
            row = rows[pr]
            path = row['main_doc']
            doc_url = f'https://github.com/Samsen879/a303656/blob/{row["head_sha"]}/{quote(path)}'
            text.append(f'- [#{pr} {markdown_label(row["title"])}]({row["url"]}) · [`{path}`]({doc_url})')
        for batch, line_no, line in mentions:
            text.extend(['', f'[{batch}/README.md 第 {line_no} 行](../{batch}/README.md#L{line_no})', '',
                         f'> {line}'])
        text.append('')
    (out / 'xsup_candidates.md').write_text('\n'.join(text), encoding='utf-8')
    return {
        'pairs': len(candidates), 'mentions': sum(map(len, candidates.values())),
        'batches': len({batch for mentions in candidates.values() for batch, _, _ in mentions}),
        'present_in_merged_ledger': [[a, b] for a, b in sorted(candidates) if b in rows[a]['supersedes']],
    }


def check_sample(rows, out):
    sample = json.loads((out / 'crosscheck_parts.json').read_text(encoding='utf-8'), parse_float=Fraction)
    if sample['seed'] != 20261205 or sample['rate'] != Fraction(2, 25):
        raise ValueError('Unexpected sample settings')
    parts = {key: part for key, part in sample.items() if re.fullmatch(r'P\d+', key)}
    picked = [pr for part in parts.values() for pr in part]
    if len(set(picked)) != len(picked) or set(picked) - rows.keys():
        raise ValueError('Sample includes duplicate or unknown PRs')
    if len(parts) != max(1, -(-len(picked) // 120)) or any(
        len(part) > 120 or part != sorted(part) for part in parts.values()
    ):
        raise ValueError('Sample part size or order is invalid')

    mandatory = {pr for pr, row in rows.items()
                 if row['status'] in ('SPINE_CANDIDATE', 'SUPERSEDED', 'DUPLICATE', 'DRIFT')}
    if not mandatory.issubset(picked) or len(mandatory) != sample['n_must'] or len(picked) != sample['n_total']:
        raise ValueError('Sample is missing mandatory rows or reports incorrect counts')
    rest = Counter(row['route'] for pr, row in rows.items() if pr not in mandatory)
    picked_rest = Counter(rows[pr]['route'] for pr in picked if pr not in mandatory)
    expected = {route: min(n, max(3, round(n * Fraction(2, 25)))) for route, n in rest.items()}
    if picked_rest != expected:
        raise ValueError('Stratified sample counts differ from the exact rational rule')
    return {'total': len(picked), 'mandatory': len(mandatory), 'random': len(picked) - len(mandatory),
            'parts': {key: len(part) for key, part in parts.items()}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path)
    out = parser.parse_args().out
    merged = ledger.load_jsonl(str(out / 'ledger.jsonl'))
    rows = {row['pr']: row for row in merged}
    seed = {row['pr']: row for row in ledger.load_jsonl(str(S / 'seed/ledger_seed.jsonl.xz'))}
    digests = {row['pr']: row for row in ledger.load_jsonl(str(S / 'seed/digests.jsonl.xz'))}
    if len(rows) != len(merged) or set(rows) - seed.keys() or seed.keys() != digests.keys():
        raise ValueError('Duplicate merged IDs, unknown merged IDs or mismatched seed/digest coverage')
    results = {
        'integrity': check_inputs(rows, seed, out),
        'relations': check_relations(rows),
        'evidence': check_evidence(rows, digests, out),
        'supersession_candidates': collect_candidates(rows, out),
        'sample': check_sample(rows, out),
    }
    save_json(out / 'audit.json', results)
    if results['integrity']['missing'] or results['evidence']['unresolved']:
        sys.exit('K03a audit has missing rows or unresolved evidence; see audit.json')


if __name__ == '__main__':
    main()
