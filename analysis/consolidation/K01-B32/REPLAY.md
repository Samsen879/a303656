# 复验 K01-B32

从包含本批四个文件的干净 checkout 开始。以下命令在仓库根目录用 Bash 执行。冻结种子为 `0edeb6280e93a646435948b27e6ac60c786fc49a`。批次提取把临时文件写到仓库外，ledger 复验使用本批提交的 `rows.jsonl`。

```bash
set -eu
export PYTHONDONTWRITEBYTECODE=1
seed=analysis/consolidation/_seed
batch=analysis/consolidation/K01-B32

git cat-file -e '0edeb6280e93a646435948b27e6ac60c786fc49a^{commit}'
git diff --exit-code 0edeb6280e93a646435948b27e6ac60c786fc49a HEAD -- "$seed"

scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
python3 "$seed/tools/extract_batch.py" --batch B32 --out "$scratch"

while read -r pr sha; do
  if ! git cat-file -e "${sha}^{commit}" 2>/dev/null; then
    git fetch --no-tags origin "+refs/pull/$pr/head:refs/pr/$pr"
  fi
  if ! git cat-file -e "${sha}^{commit}" 2>/dev/null; then
    git fetch --no-tags origin "$sha"
  fi
  git cat-file -e "${sha}^{commit}"
done <<'HEADS'
80 90371ef1ee9448bbb8236c39eff530856edd4612
239 c89bbda84d9a7e1b7b16e2dff4fc7e80ec05e21a
246 41285f8f0b1d94a2275d6179abc6776b793102c9
259 e1576c1d54447def5b690eac1b14c93a57dfa976
261 be0a396e28290507a0fb71ba51a0f3c677f604d8
HEADS

python3 "$seed/tools/validate_ledger.py" \
  --seed "$seed/seed/ledger_seed.jsonl.xz" \
  --digests "$seed/seed/digests.jsonl.xz" \
  --batches "$seed/seed/batches.json" --batch B32 --repo . --strict \
  "$batch/rows.jsonl"

(cd "$batch" && sha256sum -c SHA256SUMS)
```

预期 validator 返回 111 行、0 错误、0 警告。五个冻结 head 用于核对 digest 未收录的引文。`SHA256SUMS` 对另外三个交付文件使用相对路径，三项均应通过。
