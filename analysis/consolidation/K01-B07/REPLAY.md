# K01-B07 replay

在包含本任务提交的干净 checkout 仓库根目录运行。以下命令用精确 commit 检查冻结 seed，并取得 validator 核对 digest 之外引文所需的原始 PR head。

```bash
set -e
S=analysis/consolidation/_seed
B=analysis/consolidation/K01-B07
git diff --exit-code 0edeb6280e93a646435948b27e6ac60c786fc49a -- "$S"
(cd "$S" && sha256sum -c SHA256SUMS)
git fetch --no-tags --stdin origin <<'REFS'
+refs/pull/625/head:refs/pr/625
+refs/pull/687/head:refs/pr/687
+refs/pull/707/head:refs/pr/707
+refs/pull/1170/head:refs/pr/1170
+refs/pull/1228/head:refs/pr/1228
+refs/pull/1302/head:refs/pr/1302
+refs/pull/1415/head:refs/pr/1415
+refs/pull/1534/head:refs/pr/1534
+refs/pull/1548/head:refs/pr/1548
REFS
(cd "$B" && sha256sum -c SHA256SUMS)
```

同一 shell 中运行严格 validator。预期返回 59 行、0 errors、0 warnings。

```bash
PYTHONDONTWRITEBYTECODE=1 python3 "$S/tools/validate_ledger.py" \
  --seed "$S/seed/ledger_seed.jsonl.xz" --digests "$S/seed/digests.jsonl.xz" \
  --batches "$S/seed/batches.json" --batch B07 --repo . --strict "$B/rows.jsonl"
```

如需重新生成分类输入，在仓库根目录运行下列命令。Seed digest 和 skeleton 会写入新建的临时目录。

```bash
b07_replay_dir=$(mktemp -d)
PYTHONDONTWRITEBYTECODE=1 python3 "$S/tools/extract_batch.py" --batch B07 --out "$b07_replay_dir"
```
