# K04b-G5 · Replay

从含有本任务提交的 clean checkout 根目录运行下列代码。需要 Git、Python 3.8+、`sha256sum` 与可读的 GitHub `origin`；没有本地 object 时，从 `origin` 按 ledger 的 exact SHA 取回。源码文件只用于读回文本，引文和 registry 均使用固定 commit。检验涵盖统计、frontier、分类和引用行的边界，以及支撑摘要文字的 48 段逐字引文。

```bash
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
cd "$(git rev-parse --show-toplevel)"
source_sha=0d2986aa7aeba37d9f40a87f31aae860998838cc
task=analysis/consolidation/K04b-G5
ledger=analysis/consolidation/K03c/ledger.jsonl
seed=analysis/consolidation/_seed
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT

if ! git cat-file -e "$source_sha^{commit}"; then
  git fetch --no-tags --no-write-fetch-head origin "$source_sha"
fi
git merge-base --is-ancestor "$source_sha" HEAD
git diff --exit-code "$source_sha" -- "$ledger" "$seed"
git diff --check "$source_sha" -- "$task"
git show "$source_sha:$ledger" > "$scratch/ledger.jsonl"
printf '%s  %s\n' 33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c "$scratch/ledger.jsonl" | sha256sum -c -
test -z "$(git ls-tree "$source_sha" -- analysis/consolidation/K04/route_frontier.json)"
(cd "$task" && sha256sum -c SHA256SUMS)

python3 - "$task" "$seed" "$scratch" "$source_sha" <<'PY'
import collections
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import unquote

task, seed, scratch = map(Path, sys.argv[1:4])
source_sha = sys.argv[4]
repo_url = 'https://github.com/Samsen879/a303656'
manifest = json.loads((seed / 'manifest.json').read_text())
routes = manifest['route_groups']['G5']
ledger_lines = (scratch / 'ledger.jsonl').read_bytes().splitlines(keepends=True)
ledger = [json.loads(line) for line in ledger_lines]
rows = {row['pr']: row for row in ledger}
assert len(ledger) == len(rows) == manifest['snapshot']['n_prs']
assert manifest['integration_branch'] == 'consolidation/integration'
assert {path.name for path in task.iterdir()} == {
    'README.md', 'REPLAY.md', 'SHA256SUMS', *(f'ROUTE_SUMMARY_{route}.md' for route in routes),
}
assert {line.split(maxsplit=1)[1] for line in (task / 'SHA256SUMS').read_text().splitlines()} == {
    path.name for path in task.iterdir() if path.name != 'SHA256SUMS'
}

cited = set()
source_lines = []
quote_count = 0
frontier_count = 0
results = []
for route in routes:
    report = (task / f'ROUTE_SUMMARY_{route}.md').read_text()
    scope = sorted((row for row in ledger if row['route'] == route), key=lambda row: (row['created_at'], row['pr']))
    first, last = scope[0], scope[-1]
    assert f'共 **{len(scope)}** 个 PR。' in report, route
    for row in (first, last):
        assert f"[PR #{row['pr']}][p{row['pr']}]（`{row['created_at']}`）" in report, route
    for field in ('status', 'claim_type', 'polarity', 'verification'):
        match = re.search(rf'^\| `{field}` \| (.+) \|$', report, re.M)
        assert match, (route, field)
        counts = {value: int(count) for value, count in re.findall(r'`([A-Z_]+)` (\d+)', match[1])}
        assert counts == collections.Counter(row[field] for row in scope), (route, field, counts)

    frontier = [row['pr'] for row in scope
                if row['status'] in ('SPINE_CANDIDATE', 'SUPPORTING')
                and row['claim_type'] in ('PROVED', 'CONDITIONAL', 'FINITE')
                and not row['superseded_by']]
    listing = re.search(r'Ledger frontier 共 \*\*(\d+)\*\* 项[^\n]*\n\n```text\n(.*?)^```$', report, re.M | re.S)
    assert listing and int(listing[1]) == len(frontier), route
    assert list(map(int, re.findall(r'#(\d+)', listing[2]))) == frontier, route
    frontier_count += len(frontier)

    assert f'[ledger]: {repo_url}/blob/{source_sha}/analysis/consolidation/K03c/ledger.jsonl' in report
    refs = {}
    ref_expr = r'^\[(p\d+|h\d+)\]: ' + re.escape(repo_url) + r'/blob/([0-9a-f]{40})/(.+)#L(\d+)$'
    for label, sha, path, line in re.findall(ref_expr, report, re.M):
        pr = int(label[1:])
        assert rows[pr]['route'] == route and rows[pr]['head_sha'] == sha, (route, label, sha)
        assert label not in refs, (route, label)
        refs[label] = (pr, sha, unquote(path), int(line))
    links = set(re.findall(r'\]\[([ph]\d+)\]', report))
    assert set(refs) == links, (route, set(refs) ^ links)
    cited.update(pr for pr, _, _, _ in refs.values())

    quotes = {}
    for line in report.splitlines():
        if '原文 `' not in line:
            continue
        match = re.search(r'^- \*\*([A-Z]+) · `([A-Z_]+)`.*?原文 `([^`]+)` \[PR #(\d+)\]\[(p\d+)\]', line)
        assert match, (route, line)
        claim_type, verification, fragment, pr, label = match.groups()
        assert label in refs and int(pr) == refs[label][0], (route, label)
        assert rows[int(pr)]['claim_type'] == claim_type, (route, pr, claim_type)
        assert rows[int(pr)]['verification'] == verification, (route, pr, verification)
        assert label not in quotes and 1 <= len(fragment.split()) <= 25, (route, label)
        quotes[label] = fragment
    assert 0 < len(quotes) <= 10, route
    quote_count += len(quotes)
    source_lines.extend((ref, quotes.get(label)) for label, ref in refs.items())
    results.append((route, len(scope), len(frontier), len(links - {'h3734'}), len(quotes)))

heads = sorted({rows[n]['head_sha'] for n in cited})
missing = [head for head in heads
           if subprocess.run(['git', 'cat-file', '-e', f'{head}^{{commit}}'], capture_output=True).returncode]
if missing:
    subprocess.run(['git', 'fetch', '--no-tags', '--no-write-fetch-head', '--filter=blob:none', 'origin', *missing], check=True)
for (pr, sha, path, line), fragment in source_lines:
    blob_lines = subprocess.check_output(['git', 'show', f'{sha}:{path}']).decode().split('\n')
    assert 1 <= line <= len(blob_lines) and blob_lines[line - 1].strip(), (pr, path, line)
    if fragment is not None:
        assert fragment in blob_lines[line - 1], (pr, path, line, fragment)

assert sum(r[1] for r in results) == 638
assert frontier_count == 506 and len(cited) == 78 and len(heads) == 78 and quote_count == 48
(scratch / 'cited.jsonl').write_bytes(b''.join(line for line, row in zip(ledger_lines, ledger) if row['pr'] in cited))
for route, count, size, mentions, excerpts in results:
    print(f'{route}: rows={count} frontier={size} cited={mentions} exact_quotes={excerpts}')
print(f'G5: 638 rows, {frontier_count} frontier members, {len(heads)} historical heads, {quote_count} exact quotes')
PY

python3 "$seed/tools/validate_ledger.py" --strict \
  --seed "$seed/seed/ledger_seed.jsonl.xz" --digests "$seed/seed/digests.jsonl.xz" \
  --repo "$PWD" "$scratch/cited.jsonl"

# Reproduce and identify the digest-only baseline separately from the cited-row validator.
status=0
python3 "$seed/tools/validate_ledger.py" --strict --full \
  --seed "$seed/seed/ledger_seed.jsonl.xz" --digests "$seed/seed/digests.jsonl.xz" \
  --json "$scratch/digest-baseline.json" "$scratch/ledger.jsonl" > "$scratch/digest-baseline.log" || status=$?
test "$status" -eq 1
python3 - "$scratch/ledger.jsonl" "$scratch/digest-baseline.json" <<'PY'
import collections
import json
from pathlib import Path
import re
import sys

ledger_path, report_path = map(Path, sys.argv[1:])
report = json.loads(report_path.read_text())
assert report['summary']['rows'] == 3734
assert report['summary']['errors'] == 0 and report['summary']['warnings'] == 687
quote_warnings = [warning for warning in report['warnings'] if 'quote not found in digest' in warning]
dependency_warnings = [warning for warning in report['warnings'] if re.match(r'spine #\d+ depends on SUPPORTING #\d+', warning)]
assert len(quote_warnings) == 599 and len(dependency_warnings) == 88
routes = {row['pr']: row['route'] for row in map(json.loads, ledger_path.read_text().splitlines())}
counts = collections.Counter(routes[int(re.match(r'#(\d+)', warning)[1])] for warning in quote_warnings)
expected = {'NATIVE_MISC': 24, 'OTHER': 6, 'LEAN': 11, 'META': 28, 'TOOLING': 1}
assert {route: counts[route] for route in expected} == expected
dependency_routes = collections.Counter(
    routes[int(re.match(r'spine #(\d+)', warning)[1])] for warning in dependency_warnings
)
assert {route: dependency_routes[route] for route in expected} == {route: 9 if route == 'LEAN' else 0 for route in expected}
print('Frozen full baseline: 0 errors, 599 digest quote lookups, 88 dependency warnings (G5: 70 and 9)')
PY
```

`SHA256SUMS` 列出另外七个交付文件的 digest。固定 ledger 的 SHA-256 由上面的命令独立核对。冻结全账本的 digest-only baseline 由于 quote lookup 和 dependency warnings 返回 1；脚本核对这一预期基线后继续完成。历史程序的 `SELF_CHECK`、`INDEPENDENT_REPLAY` 和 `REFEREED` 按 ledger 和所引的文本记录。
