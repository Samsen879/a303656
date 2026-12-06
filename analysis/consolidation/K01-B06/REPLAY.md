# K01-B06 复验

从以固定种子 `0edeb6280e93a646435948b27e6ac60c786fc49a` 为起点、已包含本批四个文件的 checkout 的仓库根目录运行。使用 diff 交接时，可在该种子的干净 checkout 中先执行 `git apply /path/to/K01-B06.patch`。以下命令校验种子文件、引文引用的 pinned heads、ledger 和产物文件。

```sh
set -eu
git merge-base --is-ancestor 0edeb6280e93a646435948b27e6ac60c786fc49a HEAD

seed_dir=analysis/consolidation/_seed
task_dir=analysis/consolidation/K01-B06
(cd "$seed_dir" && sha256sum -c SHA256SUMS)

git fetch --no-tags origin \
  '+refs/pull/67/head:refs/pr/67' \
  '+refs/pull/71/head:refs/pr/71' \
  '+refs/pull/77/head:refs/pr/77' \
  '+refs/pull/82/head:refs/pr/82' \
  '+refs/pull/326/head:refs/pr/326'

# The validator reads the exact seed SHAs. Fetch those objects directly if a pull ref has advanced.
for seed_sha in \
  06c2a7c4e909b280fbd1fba920e6cb2c63db77b0 \
  02e6d40811c06fec8bce4b38177f3f38a7372665 \
  bba7bb7beab63c669ad736c88c61c5d8522aa01d \
  82b586a742c9b3465335133a3078ffb18cdb4508 \
  d500629173b741501781f839e681b50d8471c9e7
do
  git cat-file -e "${seed_sha}^{commit}" || git fetch --no-tags origin "$seed_sha"
done

python3 -B "$seed_dir/tools/validate_ledger.py" \
  --seed "$seed_dir/seed/ledger_seed.jsonl.xz" \
  --digests "$seed_dir/seed/digests.jsonl.xz" \
  --batches "$seed_dir/seed/batches.json" \
  --batch B06 --repo . --strict "$task_dir/rows.jsonl"

(cd "$task_dir" && sha256sum -c SHA256SUMS)
```

如需重新查看分类输入，可运行下列命令生成 digest 和 skeleton。语义字段为人工分类。

```sh
work_dir=$(mktemp -d)
python3 -B analysis/consolidation/_seed/tools/extract_batch.py --batch B06 --out "$work_dir"
```
