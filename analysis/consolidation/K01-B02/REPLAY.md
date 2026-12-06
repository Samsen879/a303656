# Replay K01-B02

在包含本任务文件的 clean checkout 的仓库根目录，使用 Bash、Git、Python 3 和 `sha256sum`。以下命令先核对冻结 seed 和引文所需的 PR commits，再检查整批行与文件校验和。

```bash
set -euo pipefail

seed_dir=analysis/consolidation/_seed
task_dir=analysis/consolidation/K01-B02

git fetch --no-tags origin refs/tags/consolidation-seed:refs/tags/consolidation-seed
test "$(git rev-parse 'refs/tags/consolidation-seed^{commit}')" = 0edeb6280e93a646435948b27e6ac60c786fc49a
git diff --exit-code refs/tags/consolidation-seed -- "$seed_dir"

while read -r pr sha; do
    if ! git cat-file -e "$sha^{commit}" 2>/dev/null; then
        git fetch --no-tags origin "+refs/pull/$pr/head:refs/pr/$pr" || git fetch --no-tags origin "$sha"
    fi
    if ! git cat-file -e "$sha^{commit}" 2>/dev/null; then
        git fetch --no-tags origin "$sha"
    fi
    git cat-file -e "$sha^{commit}"
done <<'FROZEN_REFS'
3 9ae583fcaa7b0a46ed638d7ab25423b55e1a8f8d
9 83adfb227c99db45d09fb79e1f251865cd99fb1f
39 4f21427ea91af3faa21090b434695fdca5701dff
40 8fae2ac4c50176402470733e9b32bc37cb31d9c0
41 6408dd8a162614f3c9f63e12326da6c83075a2b5
42 d01498ecef9fa9641280cdd287e4c1d19714c70e
3308 5c2ebcb3439ab31a7bb0cdc3bc3a73e5d66a7bb3
3322 d2ba113de94a93e47612f6c76a67b1ae489bb4d2
3331 0277a767175d64f580d264c9d89fb90c4bd3d74d
FROZEN_REFS

PYTHONDONTWRITEBYTECODE=1 python3 "$seed_dir/tools/validate_ledger.py" \
    --seed "$seed_dir/seed/ledger_seed.jsonl.xz" \
    --digests "$seed_dir/seed/digests.jsonl.xz" \
    --batches "$seed_dir/seed/batches.json" \
    --batch B02 --repo . --strict "$task_dir/rows.jsonl"

(cd "$task_dir" && sha256sum -c SHA256SUMS)
```

Validator 预期输出 `rows=132`、`errors=0`、`warnings=0`。`SHA256SUMS` 覆盖三个交付文件，manifest 本身除外。
