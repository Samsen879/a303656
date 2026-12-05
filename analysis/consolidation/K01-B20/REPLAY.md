# B20 复验

从包含本批四件产物的干净 checkout 的仓库根目录运行。核对冻结 tag、下载用于核验摘录和命令的 PR heads、检查 B20 范围和顺序，再执行严格 validator 和 SHA-256 校验。历史 PR 文件仅作为读取证据。

```bash
set -euo pipefail

S=analysis/consolidation/_seed
D=analysis/consolidation/K01-B20
test "$(git rev-parse 'consolidation-seed^{commit}')" = 0edeb6280e93a646435948b27e6ac60c786fc49a
git diff --exit-code consolidation-seed HEAD -- "$S"

while read -r pr sha; do
    if ! git cat-file -e "$sha^{commit}" 2>/dev/null; then
        git fetch --no-tags origin "+refs/pull/$pr/head:refs/pr/$pr"
    fi
    if ! git cat-file -e "$sha^{commit}" 2>/dev/null; then
        git fetch --no-tags origin "$sha"
    fi
    git cat-file -e "$sha^{commit}"
done <<'FROZEN_HEADS'
2987 f13dbb3fd0ee416e823adf025c888ef5458fbfd1
3163 5e2227c3a34c44e166333ae0e1dc80242d0d136b
3169 c359dbba9878c3a94ab051293ade6c359d9a4052
3209 9f12072d2b28dea0e8f67b0a7529bdfee2fa3d63
3216 fc6afd7c711441507f01941d410282b109597fa0
3230 ed8eef6311fb0dd96d3756247f3ff97250f2c59c
3236 fad8d9ae2b86c030055841e1abd0b5cdedb43775
FROZEN_HEADS

W=$(mktemp -d)
trap 'rm -rf -- "$W"' EXIT
python3 -B "$S/tools/extract_batch.py" --batch B20 --out "$W"
python3 -B - "$W/B20_skeleton.jsonl" "$D/rows.jsonl" <<'PY'
import json
import sys

def order(path):
    with open(path, encoding="utf-8") as stream:
        return [json.loads(line)["pr"] for line in stream]

want, got = map(order, sys.argv[1:])
assert got == want, "B20 roster or PR order differs from the frozen skeleton"
print(f"B20 frozen roster and order: {len(got)} PRs")
PY
python3 -B "$S/tools/validate_ledger.py" \
    --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" \
    --batches "$S/seed/batches.json" --batch B20 --repo . --strict "$D/rows.jsonl"
(cd "$D" && sha256sum -c SHA256SUMS)
```

预期有 126 行、0 errors、0 warnings，三个载荷文件的 SHA-256 检查均为 `OK`。`SHA256SUMS` 的内容由 Git commit 一并固定。
