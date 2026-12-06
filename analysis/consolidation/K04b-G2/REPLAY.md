# K04b-G2 · 复核

在包含本任务提交的干净 checkout 的仓库根目录运行。需要 Git、Python 3、`sha256sum`。缺少历史提交时使用 `origin` 获取冻结账本列出的完整 SHA。命令读取 Git objects，并复核全部引用和文件校验和。

```bash
set -euo pipefail
base=0d2986aa7aeba37d9f40a87f31aae860998838cc
task=analysis/consolidation/K04b-G2

if ! git cat-file -e "$base^{commit}" 2>/dev/null; then
  git fetch --no-tags --depth=1 origin "$base"
fi

python3 - "$base" "$task" <<'PY'
import csv
import hashlib
import json
import lzma
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

base, task_path = sys.argv[1:]
task = Path(task_path)
ledger_path = 'analysis/consolidation/K03c/ledger.jsonl'
digest_path = 'analysis/consolidation/_seed/seed/digests.jsonl.xz'
expected_sha = '33280214373a7a0e988c30490a9c6b68dfdf78ad0173ea2ec725169ee716f28c'

def git(*args):
    return subprocess.check_output(['git', *args])

def load_rows(raw):
    rows = [json.loads(line) for line in raw.splitlines()]
    by_pr = {row['pr']: row for row in rows}
    assert len(by_pr) == len(rows) == 3734
    return by_pr

ledger_bytes = git('show', f'{base}:{ledger_path}')
assert hashlib.sha256(ledger_bytes).hexdigest() == expected_sha
ledger = load_rows(ledger_bytes)
digests = load_rows(lzma.decompress(git('show', f'{base}:{digest_path}')))
with (task / 'SOURCE_RECEIPTS.tsv').open(newline='', encoding='utf-8') as file:
    receipts = {int(row['pr']): row for row in csv.DictReader(file, delimiter='\t')}
assert len(receipts) == 72

missing = set()
for pr, receipt in receipts.items():
    frozen = ledger[pr]
    sha, path = frozen['head_sha'], frozen['main_doc']
    assert sha == receipt['head_sha'] == digests[pr]['head_sha'], pr
    assert path == receipt['path'] == digests[pr]['main_doc'], pr
    present = subprocess.run(['git', 'cat-file', '-e', f'{sha}^{{commit}}'],
                             stderr=subprocess.DEVNULL)
    if present.returncode:
        missing.add(sha)
if missing:
    subprocess.run(['git', 'fetch', '--no-tags', '--depth=1', '--stdin', 'origin'],
                   input='\n'.join(sorted(missing)) + '\n', text=True, check=True)

routes = {'PELL_JR': (178, 177, 4), 'H91': (561, 558, 3), 'N_SERIES': (40, 39, 4)}
statuses = {'SPINE_CANDIDATE', 'SUPPORTING'}
types = {'PROVED', 'CONDITIONAL', 'FINITE'}
cite_url = 'https://github.com/Samsen879/a303656/blob'
citations, quotes = set(), {}
for route, (count, frontier_count, show_latest) in routes.items():
    summary = (task / f'ROUTE_SUMMARY_{route}.md').read_text(encoding='utf-8')
    body, references = summary.split('\n[#', 1)
    reference_lines = ('[#' + references).splitlines()
    rows = sorted((r for r in ledger.values() if r['route'] == route),
                  key=lambda r: (r['created_at'], r['pr']))
    assert len(rows) == count and f'共 **{count}** 条' in body, route
    assert all((r['state'], r['draft'], r['merged']) == ('open', True, False) for r in rows)
    for edge in (rows[0], rows[-1]):
        assert f"[#{edge['pr']}]（{edge['created_at']}）" in body, route
    for field in ('status', 'claim_type', 'polarity'):
        tick = chr(96)
        table_row = next(line for line in body.splitlines() if line.startswith(f'| {tick}{field}{tick} |'))
        terms = re.findall(fr'{tick}([A-Z_]+){tick} (\d+)', table_row)
        assert {name: int(n) for name, n in terms} == Counter(r[field] for r in rows), (route, field)

    frontier = [r['pr'] for r in rows if r['status'] in statuses
                and not r['superseded_by'] and r['claim_type'] in types]
    assert len(frontier) == frontier_count and f'共 **{frontier_count}** 条' in body
    section = body.split('## 5. 前沿\n')[1].split('## 6.')[0]
    shown = [int(n) for n in re.findall(r'^\| \[#(\d+)\]', section, re.M)]
    assert shown == frontier[-show_latest:], (route, shown)

    referenced = {int(n) for n in re.findall(r'\[#(\d+)\]', body)}
    for pr in referenced:
        source = receipts[pr]
        url = f"{cite_url}/{source['head_sha']}/{source['path']}"
        assert f'[#{pr}]: {url}' in reference_lines, pr
    citations.update(referenced)
    results = re.findall(r'^\- \*\*\[#(\d+)\] · \x60([A-Z_]+)\x60\*\*。(.+?)'
                         r'\[源文\]\[q(\d+)\]\n\n  > (.+)$', body, re.M)
    strongest = body.split('## 3. 最强结果\n')[1].split('## 4.')[0]
    assert 1 <= len(results) <= 10 and len(results) == strongest.count('\n- **[#'), route
    for number, claim_type, description, label, quote in results:
        pr = int(number)
        source = receipts[pr]
        assert pr not in quotes and number == label and 0 < len(quote.split()) <= 25, pr
        assert ledger[pr]['claim_type'] == claim_type, pr
        assert f"\x60{ledger[pr]['verification']}\x60" in description, pr
        url = f"{cite_url}/{source['head_sha']}/{source['path']}#L{source['quote_line']}"
        assert f'[q{pr}]: {url}' in reference_lines, pr
        quotes[pr] = quote
    print(f'{route}: {count} rows, {frontier_count} frontier, latest {shown}')

assert citations == set(receipts)
assert len(quotes) == 29
assert sum(ledger[pr]['route'] not in routes for pr in citations) == 6
for pr, source in receipts.items():
    obj = f"{source['head_sha']}:{source['path']}"
    assert git('rev-parse', obj).decode().strip() == source['blob_sha'], pr
    lines = git('show', obj).decode('utf-8').splitlines()
    assert lines, pr
    assert (source['quote_line'] != '-') == (pr in quotes), pr
    if pr in quotes:
        number = int(source['quote_line'])
        assert 1 <= number <= len(lines) and quotes[pr] in lines[number - 1], pr
print(f'{len(receipts)} pinned documents and {len(quotes)} verbatim quotes verified')
PY

(cd "$task" && sha256sum -c SHA256SUMS)
```

`SHA256SUMS` 记录本目录另外六个交付文件的校验和。`SOURCE_RECEIPTS.tsv` 的 `quote_line` 为 `-` 时表示仅引用正文，`quote_line` 为正整数时指向对应逐字引文所在行。跨路线的 6 个 PR 提供对照、复验来源或依赖语境，其行不计入 G2 统计。历史 PR 中的代码与命令作为资料保存，本复核只执行上述统计及 provenance 核验。
