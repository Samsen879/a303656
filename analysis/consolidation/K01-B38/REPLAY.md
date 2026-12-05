# B38 复验

在包含本批四个文件的 clean checkout 根目录执行。先读取冻结 seed 与三条需要完整文件取证的 PR head，再逐一核对 SHA。

```sh
set -eu
S=analysis/consolidation/_seed
B=analysis/consolidation/K01-B38
FROZEN=0edeb6280e93a646435948b27e6ac60c786fc49a

git fetch --no-tags origin refs/tags/consolidation-seed \
  '+refs/pull/49/head:refs/pr/49' \
  '+refs/pull/62/head:refs/pr/62' \
  '+refs/pull/84/head:refs/pr/84'

test "$(git rev-parse refs/pr/49)" = 59ac2911af5c8d0c1e0b2a1ad570fa96c2b63d82
test "$(git rev-parse refs/pr/62)" = 7859f686acde51133b2bc018b7a0c0c3afc35c21
test "$(git rev-parse refs/pr/84)" = c8c3b838612eb31c22dc376fec31671bbc3d059a
git diff --exit-code "$FROZEN" HEAD -- "$S"

PYTHONDONTWRITEBYTECODE=1 python3 "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B38 --repo . --strict \
  "$B/rows.jsonl"

(cd "$B" && sha256sum -c SHA256SUMS)
```

预期 strict validator 报告 130 rows、0 errors、0 warnings，三个文件的 SHA-256 均通过。三条历史 head 用于复核 digest 外的 5 条引文。
