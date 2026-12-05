"""Check the frozen K03b outputs and generate the supplemental Markdown."""

import argparse
from collections import Counter, defaultdict
from decimal import Decimal
from fractions import Fraction
import json
from pathlib import Path
import re
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '_seed/tools'))
from agreement import FIELDS
from ledger_lib import SEMANTIC_FIELDS, load_jsonl


PACKET_SIZE = 25
PARTS = ('P1', 'P2', 'P3', 'P4')


def load_inputs(root):
    k03a = root / 'K03a'
    assignment = json.loads((k03a / 'crosscheck_parts.json').read_text(encoding='utf-8'))
    pass1 = {row['pr']: row for row in load_jsonl(str(k03a / 'ledger.jsonl'))}
    paths = [root / f'K02-{part}/rows_pass2.jsonl' for part in PARTS]
    assert sorted(root.glob('K02-*/rows_pass2.jsonl')) == paths
    pass2 = {}
    for part, path in zip(PARTS, paths):
        rows = load_jsonl(str(path))
        ids = [row['pr'] for row in rows]
        assert sorted(ids) == sorted(assignment[part]), part
        assert len(ids) == len(set(ids)) == 108, part
        assert not pass2.keys() & set(ids), part
        assert all(row['pass'] == 2 and row['classified_by'].startswith(f'K02-{part}/')
                   for row in rows), part
        pass2.update((row['pr'], row) for row in rows)
    assert len(pass2) == assignment['n_total'] == 432
    assert pass2.keys() <= pass1.keys()
    mandatory_status = {'SPINE_CANDIDATE', 'SUPERSEDED', 'DUPLICATE', 'DRIFT'}
    mandatory = {pr for pr, row in pass1.items() if row['status'] in mandatory_status}
    assert mandatory <= pass2.keys() and len(mandatory) == assignment['n_must'] == 142
    return pass1, pass2


def check_agreement(out, pass1, pass2, disputes):
    report = json.loads((out / 'agreement.json').read_text(encoding='utf-8'), parse_float=Decimal)
    counted = Counter()
    routes = defaultdict(Counter)
    relations = ('depends_on_prs', 'supersedes')
    jaccard = dict.fromkeys(relations, Fraction(0))
    expected_disputes = []
    for pr, second in sorted(pass2.items()):
        first = pass1[pr]
        route = routes[first['route']]
        route['n'] += 1
        different = []
        for field in FIELDS:
            equal = first[field] == second[field]
            counted[field] += equal
            route[field] += equal
            if not equal:
                different.append(field)
        spine = (first['status'] == 'SPINE_CANDIDATE') != (second['status'] == 'SPINE_CANDIDATE')
        if different:
            expected_disputes.append({
                'pr': pr, 'fields': different, 'spine_disagreement': spine,
                'pass1': {field: first[field] for field in SEMANTIC_FIELDS},
                'pass2': {field: second[field] for field in SEMANTIC_FIELDS},
            })
        for field in relations:
            left, right = set(first[field]), set(second[field])
            union = left | right
            jaccard[field] += Fraction(len(left & right), len(union)) if union else 1

    n = len(pass2)
    assert disputes == expected_disputes
    assert report['compared'] == n
    assert report['n_disputes'] == len(disputes)
    assert report['n_spine_disputes'] == sum(row['spine_disagreement'] for row in disputes)
    assert set(report['per_route']) == set(routes)
    for name, row in [('总体', counted), *sorted(routes.items())]:
        frozen = report['agreement'] if name == '总体' else report['per_route'][name]
        denominator = row.get('n', n)
        if name != '总体':
            assert frozen['n'] == denominator, name
        for field in FIELDS:
            assert Fraction(frozen[field]) == round(Fraction(row[field], denominator), 4), (name, field)

    print('| pass-1 route | 比较行数 | `route` | `status` | `claim_type` | `polarity` |')
    print('| --- | ---: | ---: | ---: | ---: | ---: |')
    for name, row in [('总体', counted), *sorted(routes.items())]:
        denominator = row.get('n', n)
        rates = ' | '.join(f'{row[field]}/{denominator}' for field in FIELDS)
        print(f'| {name} | {denominator} | {rates} |')
    print()
    for field, frozen_key in zip(relations, ('mean_jaccard_depends_on', 'mean_jaccard_supersedes')):
        mean = jaccard[field] / n
        rounded = round(mean, 4)
        assert Fraction(report[frozen_key]) == rounded
        print(f'- `{field}` mean Jaccard 为 `{mean}`（冻结脚本显示 `{report[frozen_key]:.4f}`）。')

    print('\n### re-run candidates\n')
    assert Fraction(counted['status'], n) < Fraction(4, 5)
    print(f'- 总体触发 `< 0.80` 阈值，`status` 一致数为 **{counted["status"]}/{n}**。')
    for name, row in sorted(routes.items()):
        if row['n'] >= 10 and Fraction(row['status'], row['n']) < Fraction(7, 10):
            print(f'- `{name}` 的 `status` 一致数为 **{row["status"]}/{row["n"]}**。')


def packet_membership(out, disputes):
    ordered = sorted(disputes, key=lambda row: (not row['spine_disagreement'], row['pr']))
    packets = sorted((out / 'packets').glob('W1_packet_*.md'))
    assert len(packets) == (len(ordered) + PACKET_SIZE - 1) // PACKET_SIZE
    membership = {}
    for index, packet in enumerate(packets, start=1):
        assert packet.name == f'W1_packet_{index:02d}.md'
        text = packet.read_text(encoding='utf-8')
        prs = [int(pr) for pr in re.findall(r'^## PR #(\d+): ', text, re.M)]
        assert prs == [row['pr'] for row in ordered[(index - 1) * PACKET_SIZE:index * PACKET_SIZE]]
        membership.update(dict.fromkeys(prs, packet.name))
    return membership


def write_supporting_audit(root, out, pass1, disputes, packets):
    report = json.loads((root / 'K03a/validation.json').read_text(encoding='utf-8'))
    warning_format = 'spine #{} depends on SUPPORTING #{} (promote or justify in notes)'
    edges = [(row['pr'], target) for row in pass1.values() if row['status'] == 'SPINE_CANDIDATE'
             for target in row['depends_on_prs'] if pass1[target]['status'] == 'SUPPORTING']
    assert report['errors'] == []
    assert report['warnings'] == [warning_format.format(*edge) for edge in edges]
    assert len(edges) == len(set(edges)) == 142

    by_pr = {row['pr']: row for row in disputes}
    for source, target in edges:
        if source in packets:
            assert target in by_pr[source]['pass1']['depends_on_prs'], (source, target)
    remaining = [(source, target) for source, target in edges if source not in packets]
    n_sources = len({source for source, _ in edges})
    n_covered = len(edges) - len(remaining)
    lines = [
        '# SUPPORTING 依赖警告机械审计',
        '',
        '警告来自 [K03a validation.json](../K03a/validation.json)，方向为 `SPINE_CANDIDATE` → `SUPPORTING`。',
        '当普通 dispute packet 收录来源 PR，并在其 `pass1.depends_on_prs` 中列出目标 PR 时，该边记为已收录。仅出现目标 PR 的条目时，该边仍列入剩余清单。',
        '此表记录 packet 覆盖情况。W1 负责判定依赖与状态。',
        '',
        f'共 **{len(edges)}** 条警告，来源涉及 **{n_sources}** 个 PR。普通 packet 收录 **{n_covered}** 条，剩余 **{len(remaining)}** 条。',
        '',
        '## 逐条核对',
        '',
        '| 来源 PR | SUPPORTING 目标 PR | 警告边已收录 | 来源 PR 条目 | 目标 PR 条目 |',
        '| ---: | ---: | --- | --- | --- |',
    ]

    def packet_link(pr):
        name = packets.get(pr)
        return f'[{name}](packets/{name})' if name else '—'

    for source, target in edges:
        included = '是' if source in packets else '否'
        lines.append(f'| #{source} | #{target} | {included} | {packet_link(source)} | {packet_link(target)} |')
    lines += ['', '## 普通 packet 未收录的警告边', '',
              '| 来源 PR | SUPPORTING 目标 PR |', '| ---: | ---: |']
    lines.extend(f'| #{source} | #{target} |' for source, target in remaining)
    (out / 'SUPPORTING_AUDIT.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')


def split_supersession_candidates(root, out):
    source = (root / 'K03a/xsup_candidates.md').read_text(encoding='utf-8')
    intro, *pairs = re.split(r'(?=^## #\d+ may supersede #\d+$)', source, flags=re.M)
    assert len(pairs) == 46
    intro = intro.split('\n', 1)[1]
    for start in range(0, len(pairs), PACKET_SIZE):
        chunk = pairs[start:start + PACKET_SIZE]
        index = start // PACKET_SIZE + 1
        text = re.sub(r'(?<=\]\()\.\./(K01-B\d+/README\.md#L\d+)\)', r'../../\1)', ''.join(chunk))
        path = out / 'packets' / f'W1_xsup_{index:02d}.md'
        heading = f'# W1 跨批 supersession 候选 {index:02d}（{len(chunk)} 对）\n'
        path.write_text(heading + intro + text.rstrip('\n') + '\n', encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out', type=Path, help='directory containing frozen agreement and packet outputs')
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    pass1, pass2 = load_inputs(root)
    disputes = load_jsonl(str(args.out / 'disputes.jsonl'))
    check_agreement(args.out, pass1, pass2, disputes)
    packets = packet_membership(args.out, disputes)
    write_supporting_audit(root, args.out, pass1, disputes, packets)
    split_supersession_candidates(root, args.out)


if __name__ == '__main__':
    main()
