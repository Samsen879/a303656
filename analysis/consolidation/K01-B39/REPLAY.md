# K01-B39 复核

在包含本任务提交的干净 checkout 中，从仓库根目录运行。GitHub 读取只用于补齐冻结 tag 与须读 Git blob 的引文。`SHA256SUMS` 覆盖三件可哈希的产物，校验清单自身随 Git 提交固定。

```bash
set -euo pipefail
S=analysis/consolidation/_seed
B39_DIR=analysis/consolidation/K01-B39
if ! git cat-file -e 'refs/tags/consolidation-seed^{commit}' 2>/dev/null; then
  git fetch --no-tags --no-write-fetch-head origin refs/tags/consolidation-seed:refs/tags/consolidation-seed
fi
test "$(git rev-parse 'refs/tags/consolidation-seed^{commit}')" = 0edeb6280e93a646435948b27e6ac60c786fc49a
git diff --exit-code refs/tags/consolidation-seed HEAD -- "$S"
(
  cd "$B39_DIR"
  sha256sum -c SHA256SUMS
)
python3 -B - "$B39_DIR/rows.jsonl" <<'PY'
import json
import subprocess
import sys

pr_numbers = (1367, 1390, 2227, 2767, 2775, 2825, 2829, 2834, 2836, 2854)
with open(sys.argv[1], encoding="utf-8") as rows_file:
    heads = {row["pr"]: row["head_sha"] for row in map(json.loads, rows_file)}


def has_commit(sha):
    return subprocess.run(
        ["git", "cat-file", "-e", f"{sha}^{{commit}}"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    ).returncode == 0


for pr in pr_numbers:
    sha = heads[pr]
    if has_commit(sha):
        continue
    subprocess.run([
        "git", "fetch", "--no-tags", "--no-write-fetch-head", "origin",
        f"+refs/pull/{pr}/head:refs/pr/{pr}",
    ], check=False)
    if not has_commit(sha):
        subprocess.run([
            "git", "fetch", "--no-tags", "--no-write-fetch-head", "origin", sha,
        ], check=True)
    if not has_commit(sha):
        raise SystemExit(f"Missing frozen PR head #{pr} at {sha}")
PY
python3 -B "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" \
  --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B39 --repo . --strict \
  "$B39_DIR/rows.jsonl"
```

预期为 130 行、0 errors、0 warnings。历史 checker 命令和输出属于 ledger 证据，本复核执行冻结的 ledger validator。
