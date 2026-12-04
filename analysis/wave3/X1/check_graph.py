#!/usr/bin/env python3
"""Independently verify X1 graph edges from pinned Git objects and metadata."""
import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import json
from pathlib import Path, PurePosixPath
import random
import re
import subprocess
import sys
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
SEED = 20261204
GROUPS = {'A': [197, 208, 212], 'B': [166, 2056, 2091], 'C': [50]}
PACKET = 'analysis/triage_wave_2026_11_14/'
PIN = '21ca85cc4eb2058ea165ceedabeb60425532a54d'
B_BASELINE_CHAIN = (2056, 1592, 787, 57, 24, 16)
B_WITNESS_FILES = {
    1592: 'analysis/multiplicative-order-double-exponential-threshold/README.md',
    787: 'analysis/research-index/README.md',
    57: 'analysis/ajt5_overnight_2026_11_26/EVEN_TARGET_EIGHT_EXCEPTION_CERTIFICATE_BOUND.md',
    24: 'analysis/c1_order_dag_phase_c/SOURCES.md',
    16: 'analysis/c1_kraft_hall_phase_a/SOURCE_READING.md',
}
BASELINE_WITNESSES = {
    16: ('0200beede923c56e0284d9555c1dabaf91fa1755', 3705),
    None: ('ba7f028bb7bad69885e34549969059c00487380b', 3670),
}


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def selected(path):
    suffix = path.rsplit('.', 1)[-1].lower()
    return '.' in Path(path).name and suffix in ('md', 'markdown', 'mdown', 'mdwn', 'mkd', 'mkdn', 'mdx', 'json')


def read_cites(git, sha, paths):
    number_pattern = re.compile(r'(?<![\w./#-])(?:(?P<repo>[\w.-]+/[\w.-]+))?#(?P<n>[0-9]+)(?!\w)')
    git_link = re.compile(
        r'(?<![\w.-])(?:https?://)?github[.]com/samsen879/a303656/(?:tree|blob|commit)/'
        r'(?P<oid>[A-Fa-f0-9]{4,40})(?=$|[/\s#?\x22\x27`)<>,.;\]}])', re.IGNORECASE
    )
    analysis_path = re.compile(r'(?<![\w.-])analysis/(?:[\w.%+@=~-]+/)*[\w.%+@=~-]+/?')
    for path in paths:
        if not selected(path):
            continue
        blob = git('show', f'{sha}:{path}')
        if blob[:2] in (bytes.fromhex('fffe'), bytes.fromhex('feff')):
            content = blob.decode('utf-16', errors='surrogatepass')
        else:
            content = blob.decode('utf-8-sig', errors='surrogateescape')
        for line_number, line in enumerate(content.splitlines(), start=1):
            for m in number_pattern.finditer(line):
                if m['repo'] is None or m['repo'].lower() == 'samsen879/a303656':
                    yield int(m['n']), ('mention', path, line_number, m.start() + 1, m[0])
            for m in git_link.finditer(line):
                yield m['oid'].lower(), ('sha', path, line_number, m.start() + 1, m[0])
            for m in analysis_path.finditer(line):
                yield unquote(m[0]).rstrip('/').rstrip('.'), ('path', path, line_number, m.start() + 1, m[0])


def paths_from(output):
    return [value.decode('utf-8', errors='surrogateescape') for value in output.split(b'\0') if value]


def directories(path):
    value = PurePosixPath(path)
    return {entry.as_posix() for entry in (value, *value.parents) if entry.as_posix().startswith('analysis/')}


def closure(starts, adjacency):
    found = set(starts)
    todo = list(starts)
    while todo:
        for target in adjacency.get(todo.pop(), ()):
            if target not in found:
                todo.append(target)
                found.add(target)
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, default=HERE / '.work/repo.git')
    parser.add_argument('--output', type=Path, default=HERE)
    args = parser.parse_args()
    if not (args.repo / 'HEAD').is_file() and not (args.repo / '.git').exists():
        subprocess.run([sys.executable, str(HERE / 'prepare_repo.py'), '--repo', str(args.repo)], check=True)

    def git(*command, data=None):
        return subprocess.check_output(['git', '-C', str(args.repo), *command], input=data)

    input_file = HERE / 'inputs.json.gz'
    with gzip.open(input_file, 'rt', encoding='utf-8') as stream:
        inputs = json.load(stream)
    require(inputs['integration'] == PIN, 'wrong frozen integration pin')
    require(hashlib.sha256((HERE / 'refs_snapshot.tsv').read_bytes()).hexdigest()
            == inputs['advertised_refs_sha256'], 'Git advertisement hash mismatch')
    snapshot = inputs['pull_requests']
    cursor = 0
    for page in inputs['rest_pages']:
        rows = [{k: v for k, v in item.items() if k != 'advertised_head_sha'}
                for item in snapshot[cursor:cursor + page['rows']]]
        raw = (json.dumps(rows, ensure_ascii=False, sort_keys=True) + '\n').encode()
        require(hashlib.sha256(raw).hexdigest() == page['normalized_page_sha256'],
                f'normalized REST page {page["page"]} mismatch')
        cursor += page['rows']
    require(cursor == len(snapshot), 'REST page partition mismatch')
    rows = {entry['number']: entry for entry in snapshot}
    require(len(rows) == len(snapshot), 'duplicate input PR')
    input_nodes = [{k: r[k] for k in ('number', 'title', 'head_sha', 'created_at')} for r in snapshot]
    reference_file = args.output / 'graph.json'
    if reference_file.exists():
        with reference_file.open(encoding='utf-8') as stream:
            graph = json.load(stream)
    else:
        with gzip.open(args.output / 'graph.json.gz', 'rt', encoding='utf-8') as stream:
            graph = json.load(stream)
    require(graph['inputs_sha256'] == hashlib.sha256(input_file.read_bytes()).hexdigest(), 'input byte hash mismatch')
    require(graph['nodes'] == input_nodes and graph['pr_anchors'] == GROUPS, 'node or anchor mismatch')
    require(graph['c_tree']['commit'] == PIN and graph['c_tree']['path'] == PACKET, 'C packet pin mismatch')

    random_prs = random.Random(SEED).sample(sorted(rows), 5)
    anchors = sorted({pr for group in GROUPS.values() for pr in group})
    checked = set(random_prs) | set(anchors)

    def additions(item, *limiting_path):
        comparison = f'{item["base_sha"]}...{item["head_sha"]}'
        return paths_from(git('diff', '--no-renames', '--diff-filter=A', '--name-only',
                              '-z', comparison, '--', *limiting_path))

    packet_files = paths_from(git('ls-tree', '-r', '--name-only', '-z', PIN, '--', PACKET))
    require(packet_files, 'frozen C packet missing')
    citations = {None: list(read_cites(git, PIN, packet_files))}
    for pr in sorted(checked | B_WITNESS_FILES.keys()):
        paths = additions(rows[pr])
        if pr not in checked:
            witness = B_WITNESS_FILES[pr]
            require(witness in paths, f'B witness file for #{pr} is absent from the added paths')
            paths = [witness]
        citations[pr] = list(read_cites(git, rows[pr]['head_sha'], paths))

    wanted = {part for cites in citations.values() for key, evidence in cites
              if evidence[0] == 'path' for part in directories(key)}
    directory_prs = defaultdict(set)
    baseline_contents = {}
    for pr, item in rows.items():
        new_dirs = set()
        for path in additions(item, 'analysis/'):
            new_dirs.update(directories(str(PurePosixPath(path).parent)) & wanted)
        if new_dirs:
            merge_base = git('merge-base', item['base_sha'], item['head_sha']).decode().strip()
            if merge_base not in baseline_contents:
                baseline_contents[merge_base] = set(paths_from(
                    git('ls-tree', '-dr', '--name-only', '-z', merge_base, '--', 'analysis/')
                ))
            for folder in new_dirs - baseline_contents[merge_base]:
                directory_prs[folder].add(pr)

    heads = defaultdict(set)
    children = defaultdict(set)
    for pr, item in rows.items():
        heads[item['head_sha']].add(pr)
    revisions = ('\n'.join(sorted(set(heads) | {PIN})) + '\n').encode()
    known = set()
    for line in git('rev-list', '--parents', '--stdin', data=revisions).decode().splitlines():
        commit, *parents = line.split()
        known.add(commit)
        for parent in parents:
            children[parent].add(commit)
    sha_matches = {}
    for key in {key for cites in citations.values() for key, ev in cites if ev[0] == 'sha'}:
        choices = [commit for commit in known if commit.startswith(key)]
        sha_matches[key] = (set().union(*(heads[c] for c in closure(choices, children) if c in heads))
                            if len(choices) == 1 else set())

    independent = {}
    for source, cites in citations.items():
        targets = defaultdict(Counter)
        for key, entry in cites:
            kind = entry[0]
            if kind == 'mention':
                destinations = {key} & rows.keys()
            elif kind == 'sha':
                destinations = sha_matches[key]
            else:
                destinations = set().union(*(directory_prs[part] for part in directories(key)))
            for destination in destinations - {source}:
                targets[destination][entry] += 1
        independent[source] = dict(targets)

    observed = {source: {} for source in citations}
    all_evidence = graph['evidence']
    adjacency = defaultdict(set)
    reverse = defaultdict(set)
    for source, target, entries in graph['edges']:
        require(source in rows and target in rows and source != target and entries, 'malformed PR edge')
        require(target not in adjacency[source], f'duplicate edge #{source} to #{target}')
        adjacency[source].add(target)
        reverse[target].add(source)
        if source in observed:
            observed[source][target] = Counter(tuple(all_evidence[i]) for i in entries)
    for target, entries in graph['c_tree']['edges']:
        require(target in rows and target not in observed[None] and entries, 'malformed C packet edge')
        observed[None][target] = Counter(tuple(all_evidence[i]) for i in entries)
    for source in (*sorted(checked), None):
        computed, stored = independent[source], observed[source]
        different = sorted(target for target in stored.keys() | computed.keys()
                           if stored.get(target) != computed.get(target))
        require(not different, f'edge or citation mismatch for source {source}, targets {different[:20]}')

    for source, target in zip(B_BASELINE_CHAIN, B_BASELINE_CHAIN[1:]):
        witness = independent[source].get(target)
        stored = observed[source].get(target, Counter())
        require(witness and not witness - stored, f'missing B baseline witness edge #{source} to #{target}')
    for source, (sha, count) in BASELINE_WITNESSES.items():
        require(any(key == sha and evidence[0] == 'sha' for key, evidence in citations[source]),
                f'missing baseline citation {sha}')
        matches = sha_matches[sha]
        require(len(matches) == count, f'ancestry count mismatch for {sha}')
        cited_targets = {target for target, items in independent[source].items()
                         if any(item[0] == 'sha' and item[-1].lower().endswith(sha) for item in items)}
        require(cited_targets == matches - {source}, f'baseline edge expansion mismatch for {sha}')
        for target in cited_targets:
            require(not independent[source][target] - observed[source].get(target, Counter()),
                    f'baseline evidence missing for {sha} to #{target}')

    starts = {key: set(anchors) for key, anchors in GROUPS.items()}
    starts['C'].update(observed[None])
    reached = {}
    for letter, seed_nodes in starts.items():
        reached[letter] = closure(seed_nodes, adjacency)
        file = (args.output / f'closure_{letter}.txt').read_text().splitlines()
        require(list(map(int, file)) == sorted(reached[letter]), f'closure {letter} mismatch')
    back = closure(set().union(*starts.values()), reverse)
    with (args.output / 'labels_proposed.csv').open(encoding='utf-8', newline='') as stream:
        proposals = list(csv.DictReader(stream))
    require([int(row['pr']) for row in proposals] == sorted(rows), 'label rows are missing or out of order')
    for proposal in proposals:
        pr = int(proposal['pr'])
        labels = set(proposal['labels'].split('|')) - {''}
        needed = {f'needed-{letter}' for letter in reached if pr in reached[letter]}
        require(labels & {'needed-A', 'needed-B', 'needed-C'} == needed, f'needed label mismatch for #{pr}')
        require('auxiliary' not in labels or pr not in back, f'#{pr} has an auxiliary label and reaches an anchor')
        require('superseded' not in labels or not reverse[pr], f'#{pr} has a superseded label and incoming edges')
    summary = json.loads((args.output / 'summary.json').read_text())
    top = sorted(([pr, len(reverse[pr])] for pr in rows), key=lambda pair: (-pair[1], pair[0]))[:10]
    require(summary['top_indegree'] == top, 'indegree top ten mismatch')
    require(summary['closure_sizes'] == {letter: len(found) for letter, found in reached.items()}, 'closure size summary mismatch')
    require(summary['unique_edges'] == len(graph['edges']), 'graph size summary mismatch')
    print(f'PASS random PRs (seed {SEED}): {", ".join(f"#{pr} ({len(independent[pr])} edges)" for pr in random_prs)}')
    print(f'PASS seven listed PR anchors and frozen C packet ({len(independent[None])} edges)')
    print('PASS B baseline witness path and the two shared-baseline ancestry counts')
    print(f'PASS {len(rows)} metadata nodes and proposal rows, three closures and the indegree top ten')


if __name__ == '__main__':
    main()
