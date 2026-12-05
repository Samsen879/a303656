#!/usr/bin/env python3
"""Build the X1 reference graph from frozen Git objects and PR metadata."""
import argparse
from collections import Counter, defaultdict, deque
from functools import lru_cache
import csv
import gzip
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
REPO_NAME = 'samsen879/a303656'
BASE = '21ca85cc4eb2058ea165ceedabeb60425532a54d'
C_PATH = 'analysis/triage_wave_2026_11_14/'
SEEDS = {'A': (197, 208, 212), 'B': (166, 2056, 2091), 'C': (50,)}
SUFFIXES = {'.md', '.markdown', '.mdown', '.mdwn', '.mkd', '.mkdn', '.mdx', '.json'}
PATTERNS = {
    'mention': re.compile(r'(?<![\w./#-])(?:([\w.-]+/[\w.-]+))?#([0-9]+)(?![\w])'),
    'sha': re.compile(r'(?<![\w.-])(?:https?://)?github\.com/Samsen879/a303656/'
                      r'(?:tree|blob|commit)/([0-9a-f]{4,40})(?=$|[/\s#?\x22\x27`)<>,.;\]}])', re.I),
    'path': re.compile(r'(?<![\w.-])analysis/(?:[\w.%+@=~-]+/)*[\w.%+@=~-]+/?'),
}
REPLACED = re.compile(
    r'(?i)^[ \t]*(?:[-*>][ \t]+)?(?:this (?:PR|pull request|branch) (?:has been |is |was )?)?'
    r'(?:superseded|replaced) by[ :]+(?:\*\*)?(?:PR[ ]+)?#([0-9]+)\b'
)
INDEX = re.compile(r'\b(?:(?:theorem|priority|research|wave) index|audit|referee|registry)\b', re.I)
LEAN = re.compile(r'\bLean(?:4)?\b', re.I)


def dump(value):
    return json.dumps(value, ensure_ascii=True, separators=(',', ':'))


class Git:
    def __init__(self, repo):
        self.repo = repo
        self.batch = subprocess.Popen(
            ['git', '-C', str(repo), 'cat-file', '--batch'],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE
        )

    def call(self, *args, data=None):
        return subprocess.check_output(['git', '-C', str(self.repo), *args], input=data)

    @lru_cache(maxsize=None)
    def additions(self, base, head):
        bases = self.call('merge-base', '--all', base, head).decode().splitlines()
        if len(bases) != 1:
            raise ValueError(f'expected one merge base for {base} / {head}: {bases}')
        paths = self.call('diff-tree', '--no-commit-id', '--no-renames', '--diff-filter=A',
                          '--name-only', '-r', '-z', bases[0], head)
        return bases[0], tuple(p.decode('utf-8', 'surrogateescape') for p in paths.split(b'\0') if p)

    @lru_cache(maxsize=None)
    def directories(self, tree):
        paths = self.call('ls-tree', '-d', '-r', '--name-only', '-z', tree, '--', 'analysis/')
        return {p.decode('utf-8', 'surrogateescape') for p in paths.split(b'\0') if p}

    def read(self, head, path):
        expression = f'{head}:{path}'.encode('utf-8', 'surrogateescape')
        if b'\n' in expression:
            return self.call('show', expression)
        self.batch.stdin.write(expression + b'\n')
        self.batch.stdin.flush()
        header = self.batch.stdout.readline().split()
        if len(header) != 3 or header[1] != b'blob':
            raise ValueError(f'expected blob for {head}:{path}, got {header}')
        size = int(header[2])
        payload = self.batch.stdout.read(size)
        if len(payload) != size or self.batch.stdout.read(1) != b'\n':
            raise ValueError(f'incomplete blob for {head}:{path}')
        return payload

    def close(self):
        self.batch.stdin.close()
        if self.batch.wait():
            raise RuntimeError('git cat-file failed')


def file_selected(path):
    return PurePosixPath(path).suffix.lower() in SUFFIXES


def ancestors(git, nodes):
    # Git's topological order emits children before parents.
    contains = defaultdict(int)
    for i, row in enumerate(nodes):
        contains[row['head_sha']] |= 1 << i
    revisions = '\n'.join(sorted({row['head_sha'] for row in nodes} | {BASE})) + '\n'
    for line in git.call('rev-list', '--topo-order', '--parents', '--stdin',
                         data=revisions.encode()).decode().splitlines():
        sha, *parents = line.split()
        for parent in parents:
            contains[parent] |= contains[sha]
        contains[sha]  # Include the base even when no PR head contains it.
    prefixes = defaultdict(list)
    for sha in contains:
        for length in range(4, 41):
            prefixes[sha[:length]].append(sha)
    return contains, prefixes


def iter_targets(mask, orders):
    while mask:
        bit = mask & -mask
        yield orders[bit.bit_length() - 1]
        mask ^= bit


def file_text(payload):
    if payload.startswith((b'\xff\xfe', b'\xfe\xff')):
        return payload.decode('utf-16', 'surrogatepass')
    return payload.decode('utf-8-sig', 'surrogateescape')


def scan(source, head, paths, git, lookup, evidence, diagnostics, replacements):
    found = defaultdict(list)
    for path in sorted(paths):
        data = git.read(head, path)
        diagnostics['files'] += 1
        diagnostics['bytes'] += len(data)
        content = file_text(data)
        for line_no, line in enumerate(content.splitlines(), 1):
            if source is not None:
                replacement = REPLACED.match(line)
                if replacement:
                    replacements[source].append((int(replacement[1]), path, line_no, replacement[0]))
            for kind, pattern in PATTERNS.items():
                for match in pattern.finditer(line):
                    token = match[0]
                    if kind == 'mention' and match[1] and match[1].lower() != REPO_NAME:
                        diagnostics['foreign_mentions'] += 1
                        continue
                    key = match[2] if kind == 'mention' else match[1] if kind == 'sha' else token
                    targets, issue = lookup(kind, key)
                    diagnostics[f'{kind}_matches'] += 1
                    if issue:
                        diagnostics['unresolved'][kind, key, issue] += 1
                    eligible = tuple(n for n in targets if n != source)
                    if not eligible:
                        continue
                    ident = len(evidence)
                    evidence.append([kind, path, line_no, match.start() + 1, token])
                    for n in eligible:
                        found[n].append(ident)
    return found


def reach(start, links):
    visited = {n: None for n in start}
    queue = deque(start)
    while queue:
        source = queue.popleft()
        for target in sorted(links.get(source, ())):
            if target not in visited:
                visited[target] = source
                queue.append(target)
    return visited


def graph_write(file, graph_fields, outgoing, evidence):
    # Write one edge per ordered pair, with IDs for all its evidence strings.
    with file.open('w', encoding='utf-8', newline='\n') as output:
        output.write(dump(graph_fields)[:-1] + ',\n"edges":[\n')
        separator = ''
        for source, references in sorted(outgoing.items()):
            for target, ids in sorted(references.items()):
                output.write(separator + dump([source, target, ids]))
                separator = ',\n'
        output.write('\n],\n"evidence":[')
        output.write(',\n'.join(map(dump, evidence)))
        output.write(']\n}\n')
    if file.stat().st_size > 50_000_000:
        compressed = file.with_suffix('.json.gz')
        with file.open('rb') as raw, compressed.open('wb') as dest:
            with gzip.GzipFile(filename='', fileobj=dest, mode='wb', compresslevel=6, mtime=0) as stream:
                shutil.copyfileobj(raw, stream)
        if compressed.stat().st_size >= 100_000_000:
            raise RuntimeError('compressed graph exceeds delivery size cap')
        file.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=HERE / '.work/repo.git')
    parser.add_argument('--inputs', type=Path, default=HERE / 'inputs.json.gz')
    parser.add_argument('--output', type=Path, default=HERE)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    with gzip.open(args.inputs, 'rt', encoding='utf-8') as stream:
        inputs = json.load(stream)
    if inputs['integration'] != BASE:
        raise ValueError('integration input did not match the pin')
    nodes = sorted(inputs['pull_requests'], key=lambda row: row['number'])
    by_number = {row['number']: row for row in nodes}
    if len(by_number) != len(nodes):
        raise ValueError('duplicate PR number in frozen metadata')
    orders = tuple(by_number)
    git = Git(args.repo)
    try:
        contains, prefixes = ancestors(git, nodes)
        owners = defaultdict(set)
        changes = {}
        unanalyzed = {}
        for row in nodes:
            n, head, base = row['number'], row['head_sha'], row['base_sha']
            try:
                merge_base, changes[n] = git.additions(base, head)
            except (ValueError, subprocess.CalledProcessError) as error:
                unanalyzed[n] = str(error)
                continue
            baseline_dirs = git.directories(merge_base)
            for path in changes[n]:
                if path.startswith('analysis/'):
                    for folder in PurePosixPath(path).parents:
                        name = folder.as_posix()
                        if name.startswith('analysis/') and name not in baseline_dirs:
                            owners[name].add(n)

        @lru_cache(maxsize=None)
        def lookup(kind, token):
            if kind == 'mention':
                number = int(token)
                if number in by_number:
                    return (number,), None
                return (), 'number-absent-from-pr-inventory'
            if kind == 'sha':
                candidates = prefixes.get(token.lower(), ())
                if not candidates:
                    return (), 'no-commit-with-prefix-in-frozen-history'
                if len(candidates) != 1:
                    return (), 'ambiguous-commit-prefix'
                return tuple(iter_targets(contains[candidates[0]], orders)), None
            path = unquote(token).rstrip('/').rstrip('.')
            owners_found = set()
            for part in (PurePosixPath(path), *PurePosixPath(path).parents):
                owners_found.update(owners.get(part.as_posix(), ()))
            return tuple(sorted(owners_found)), None

        evidence = []
        replacements = defaultdict(list)
        diagnostics = Counter()
        diagnostics['unresolved'] = Counter()
        packet = git.call('ls-tree', '-r', '--name-only', '-z', BASE, '--', C_PATH)
        packet_paths = [p.decode('utf-8', 'surrogateescape') for p in packet.split(b'\0') if p]
        if not packet_paths:
            raise ValueError(f'frozen C packet is absent at {BASE}:{C_PATH}')
        packet_sources = [p for p in packet_paths if file_selected(p)]
        c_edges = scan(None, BASE, packet_sources, git, lookup, evidence, diagnostics, replacements)
        packet_diagnostics = {k: v for k, v in diagnostics.items() if k != 'unresolved'}
        outgoing = {}
        for row in nodes:
            n = row['number']
            for line_no, line in enumerate((row['body'] or '').splitlines(), 1):
                match = REPLACED.match(line)
                if match:
                    replacements[n].append((int(match[1]), 'PR description', line_no, match[0]))
            paths = [p for p in changes.get(n, ()) if file_selected(p)]
            outgoing[n] = scan(n, row['head_sha'], paths, git, lookup,
                               evidence, diagnostics, replacements)

        seed_sets = dict(SEEDS)
        seed_sets['C'] = tuple(sorted(set(SEEDS['C']) | c_edges.keys()))
        closures = {letter: reach(start, outgoing) for letter, start in seed_sets.items()}
        reverse = defaultdict(set)
        for source, refs in outgoing.items():
            for target in refs:
                reverse[target].add(source)
        reaches_anchors = reach(tuple(sorted(set().union(*seed_sets.values()))), reverse)
        indegree = sorted(((n, len(reverse[n])) for n in orders), key=lambda pair: (-pair[1], pair[0]))
        labels = Counter()
        with (args.output / 'labels_proposed.csv').open('w', encoding='utf-8', newline='') as table:
            writer = csv.writer(table, lineterminator='\n')
            writer.writerow(('pr', 'labels', 'reason'))
            for n, row in by_number.items():
                categories = [f'needed-{letter}' for letter in SEEDS if n in closures[letter]]
                if categories:
                    parts = []
                    for letter in SEEDS:
                        if n in closures[letter]:
                            parent = closures[letter][n]
                            why = f'edge from #{parent}' if parent is not None else 'listed anchor' if n in SEEDS[letter] else 'cited by frozen C packet'
                            parts.append(f'{letter} {why}')
                    reason = ' | '.join(parts)
                else:
                    replaced_by = next((entry for entry in replacements[n]
                                        if entry[0] in by_number and entry[0] > n
                                        and by_number[entry[0]]['created_at'] >= row['created_at']), None)
                    lean_files = [p for p in changes.get(n, ()) if p.lower().endswith('.lean')]
                    if not unanalyzed and replaced_by and n not in c_edges and not reverse[n]:
                        categories = ['superseded']
                        target, path, line_no, statement = replaced_by
                        reason = f'#{target} explicitly replaces this PR at {path}:{line_no}: {statement}; no incoming edge'
                    elif lean_files or LEAN.search(row['title']):
                        categories = ['lean']
                        reason = f'added {lean_files[0]}' if lean_files else f'Lean in title: {row["title"]}'
                    elif INDEX.search(row['title']):
                        categories = ['index-or-audit']
                        reason = f'index/audit pattern in title: {row["title"]}'
                    elif n in reaches_anchors or unanalyzed:
                        reason = 'UNKNOWN: reaches an anchor but is outside forward closures and has no other qualifying label' if n in reaches_anchors else 'UNKNOWN: at least one PR could not be parsed'
                    else:
                        categories = ['auxiliary']
                        reason = 'outside all forward closures and no outgoing path to an anchor'
                writer.writerow((n, '|'.join(categories), reason))
                labels.update(categories or ['UNKNOWN'])

        for letter, closure in closures.items():
            (args.output / f'closure_{letter}.txt').write_text(
                ''.join(f'{n}\n' for n in sorted(closure)), encoding='utf-8'
            )
        graph_write(args.output / 'graph.json', {
            'format': 'x1-pr-reference-graph-v1',
            'inputs_sha256': hashlib.sha256(args.inputs.read_bytes()).hexdigest(),
            'nodes': [{k: r[k] for k in ('number', 'title', 'head_sha', 'created_at')} for r in nodes],
            'pr_anchors': {k: list(v) for k, v in SEEDS.items()},
            'c_tree': {'commit': BASE, 'path': C_PATH, 'edges': [[n, ids] for n, ids in sorted(c_edges.items())]},
        }, outgoing, evidence)
        stats = {
            'input_nodes': len(nodes),
            'pr_text_scope': {k: v - packet_diagnostics.get(k, 0) for k, v in diagnostics.items() if k != 'unresolved'},
            'c_packet_scope': packet_diagnostics,
            'c_packet_paths': packet_sources,
            'unique_edges': sum(map(len, outgoing.values())),
            'unique_evidence_locations': len(evidence),
            'analysis_directories_with_owners': len(owners),
            'base_shas': len({r['base_sha'] for r in nodes}),
            'closure_sizes': {k: len(v) for k, v in closures.items()},
            'c_packet_direct_targets': len(c_edges),
            'c_packet_targets_by_evidence_kind': {
                kind: sum(any(evidence[i][0] == kind for i in ids) for ids in c_edges.values())
                for kind in PATTERNS
            },
            'top_indegree': indegree[:10],
            'labels': dict(labels),
            'analyzed_prs': len(changes),
            'unanalyzed': unanalyzed,
            'unresolved_tokens': [[kind, token, issue, count]
                                  for (kind, token, issue), count in sorted(diagnostics['unresolved'].items())],
        }
        (args.output / 'summary.json').write_text(
            json.dumps(stats, indent=2, sort_keys=True, ensure_ascii=True) + '\n', encoding='utf-8'
        )
        print(json.dumps({k: v for k, v in stats.items() if k not in ('unresolved_tokens','c_packet_paths')}))
    finally:
        git.close()


if __name__ == '__main__':
    main()
