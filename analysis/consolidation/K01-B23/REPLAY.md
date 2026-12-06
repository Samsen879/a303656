# 复核 K01-B23

在含本批四个文件的干净 checkout 中，从仓库根目录用 Bash 执行。命令只获取冻结 tag 和 B23 的 PR heads。验证器会在需要时直接从已核实的 PR head 读取引文。

~~~bash
set -euo pipefail
S=analysis/consolidation/_seed
T=analysis/consolidation/K01-B23
git fetch --no-tags origin refs/tags/consolidation-seed:refs/tags/consolidation-seed
test "$(git rev-parse 'consolidation-seed^{commit}')" = 0edeb6280e93a646435948b27e6ac60c786fc49a
git diff --exit-code consolidation-seed HEAD -- "$S"

b23_work=$(mktemp -d)
python3 -B "$S/tools/extract_batch.py" --batch B23 --out "$b23_work"
mapfile -t b23_refs < <(python3 - "$b23_work/B23_skeleton.jsonl" <<'PY'
import json
import sys

with open(sys.argv[1], encoding='utf-8') as source:
    for line in source:
        pr = json.loads(line)['pr']
        print(f'+refs/pull/{pr}/head:refs/pr/{pr}')
PY
)
git fetch --no-tags origin "${b23_refs[@]}"
python3 - "$b23_work/B23_skeleton.jsonl" "$T/rows.jsonl" <<'PY'
import json
import subprocess
import sys

with open(sys.argv[1], encoding='utf-8') as source:
    skeleton = [json.loads(line) for line in source]
with open(sys.argv[2], encoding='utf-8') as source:
    rows = [json.loads(line) for line in source]
assert [r['pr'] for r in rows] == [r['pr'] for r in skeleton]
for row in skeleton:
    pr = row['pr']
    actual = subprocess.check_output(['git', 'rev-parse', f'refs/pr/{pr}'], text=True).strip()
    assert actual == row['head_sha'], (pr, row['head_sha'], actual)
PY
python3 -B "$S/tools/validate_ledger.py" --strict \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B23 --repo . "$T/rows.jsonl"
(cd "$T" && sha256sum -c SHA256SUMS)
~~~

预期 69 条、0 errors、0 warnings。SHA256SUMS 覆盖 README.md、REPLAY.md 和 rows.jsonl。
